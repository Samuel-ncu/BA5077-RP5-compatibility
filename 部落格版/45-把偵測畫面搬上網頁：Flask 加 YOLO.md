# 45｜把偵測畫面搬上網頁：Flask 加 YOLO

同一個教室裡，另一台電腦也能看到 Pi 畫好的物件框嗎？這次先讓 Pi 處理四張已錄好的影格，用瀏覽器看它逐張送過來；接通後再換成相機的即時畫面。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用環境為 `~/venvs/aiot-yolo`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-yolo/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。在 Thonny 執行前，確認右下角為 `aiot-yolo`。若顯示其他環境，點右下角選上述直譯器，再按工具列的紅色停止鍵。

- `~/ba5077/chapters/ch45-flask-yolo/stream_video.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch45-flask-yolo/stream_video.py)）
- `~/ba5077/chapters/ch45-flask-yolo/stream_camera.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch45-flask-yolo/stream_camera.py)）

## 先確認 Flask 和 YOLO 都能匯入

本章從終端機啟動程式。若用 Thonny 開檔，確認右下角為 `aiot-yolo`。在終端機檢查套件。

```bash
~/venvs/aiot-yolo/bin/python -c "import flask, ultralytics; print('Flask and Ultralytics OK')"
```

看到 `Flask and Ultralytics OK` 再往下。遇到 `No module named 'flask'` 或 `No module named 'ultralytics'`，確認指令指向 `aiot-yolo`，再依第 39 章完成環境安裝。

## 啟動影片偵測的網頁

用「檔案管理員」雙擊 `~/ba5077/教材/練習素材/lesson42-input.avi`，確認原始影片能開啟。短片是相機拍攝螢幕上的 AI 生成圖。今天直接讀短片。權重沿用 `~/ba5077/models/yolov8n.pt`。

```python
from pathlib import Path
import argparse
import threading
import time

import cv2
from flask import Flask, Response
from ultralytics import YOLO
from werkzeug.serving import WSGIRequestHandler, make_server


def main():
    parser = argparse.ArgumentParser(description='Serve four YOLO frames on a trusted LAN.')
    parser.add_argument('--port', type=int, default=5000)
    args = parser.parse_args()
    repo = Path.home() / 'ba5077'
    weights = repo / 'models' / 'yolov8n.pt'
    if not weights.is_file() or not weights.stat().st_size:
        raise FileNotFoundError(f'Missing weights: {weights}')
    video_path = repo / '教材/練習素材/lesson42-input.avi'
    if not video_path.is_file():
        raise FileNotFoundError(video_path)
    model = YOLO(str(weights))
    app = Flask(__name__)
    finished = threading.Event()
    stats = {'frames': 0}
    stream_lock = threading.Lock()

    @app.get('/')
    def home():
        return ('<!doctype html><html><head><meta charset="utf-8">'
                '<title>RP5 YOLO test</title></head><body>'
                '<h1>RP5 YOLO video test</h1>'
                '<p>Four prerecorded frames; stream ends automatically.</p>'
                '<img src="/stream" alt="YOLO video output">'
                '</body></html>')

    @app.get('/stream')
    def stream():
        if not stream_lock.acquire(blocking=False):
            return 'Stream already in use', 409

        def frames():
            video = cv2.VideoCapture(str(video_path))
            try:
                if not video.isOpened():
                    raise RuntimeError('Cannot open lesson42-input.avi')
                while stats['frames'] < 4:
                    ok, frame = video.read()
                    if not ok:
                        break
                    result = model.predict(frame, imgsz=320, device='cpu', verbose=False)[0]
                    ok, jpeg = cv2.imencode('.jpg', result.plot())
                    if not ok:
                        raise RuntimeError('JPEG encoding failed')
                    stats['frames'] += 1
                    yield b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n'
                    time.sleep(1)  # 讓讀者有時間觀察各張影格。
                yield b'--frame--\r\n'
            finally:
                video.release()
        response = Response(frames(), content_type='multipart/x-mixed-replace; boundary=frame')

        @response.call_on_close
        def end_stream():
            stream_lock.release()
            finished.set()

        return response

    class QuietHandler(WSGIRequestHandler):
        def log_request(self, code='-', size='-'):
            pass

    server = make_server('0.0.0.0', args.port, app, threaded=True, request_handler=QuietHandler)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    print('Listening port:', server.server_port, flush=True)
    print(f'Local URL: http://127.0.0.1:{server.server_port}/', flush=True)
    try:
        finished.wait(90)
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
        print('frames served:', stats['frames'], flush=True)
        print('server closed', flush=True)


if __name__ == '__main__':
    main()
```

終端機啟動程式。

```bash
~/venvs/aiot-yolo/bin/python ~/ba5077/chapters/ch45-flask-yolo/stream_video.py
```

看到 `Listening port: 5000` 和 `Local URL: http://127.0.0.1:5000/`，就能開瀏覽器。遇到 `Cannot open lesson42-input.avi` 或 `FileNotFoundError`，回「檔案管理員」確認短片放在上方的位置，而且可以開啟。遇到 `Missing weights:`，回第 39 章確認權重非空。

## 在另一台電腦開啟

另開一個 Pi 終端機，查 Pi 的 IP。

```bash
hostname -I
```

找教室網路分配給 Pi 的 IP，例如 `192.168.1.42`。若沒有印出地址，先在桌面網路圖示確認已連上教室網路。在同一區網的電腦打開瀏覽器，在網址列輸入 `http://192.168.1.42:5000/`。若直接在 Pi 的瀏覽器看，請用 `http://127.0.0.1:5000/`。

看到 `RP5 YOLO video test` 和畫好框的影格就接通了。四張送完時，終端機應印出 `frames served: 4` 和 `server closed`。沒開瀏覽器時約 90 秒後關閉。要提早停，回到啟動服務的終端機按 Ctrl+C。請在可信任的區網操作，同一時間只開一個分頁看。

程式用 `plot()` 畫框，將每張圖壓成 JPEG，再從 `/stream` 依序送給瀏覽器。這個練習不會另存成品圖或影片。

[查看瀏覽器接收偵測影格的示意](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/flask-trixie-lan-browser-20261110.png)

## 網頁連不上或 5000 被占用

如果瀏覽器連不上，核對 Pi 和電腦在同一區網、網址打對，以及終端機還在等連線。遇到 `Port 5000 is in use`、`Port already in use` 或 `Address already in use`，先回上次開測試服務的終端機按 Ctrl+C。

前面成功即可跳過。只有 5000 被其他程式用掉時才改用 5001。

```bash
~/venvs/aiot-yolo/bin/python ~/ba5077/chapters/ch45-flask-yolo/stream_video.py --port 5001
```

看到 `Listening port: 5001` 時，改開 `http://192.168.1.42:5001/`。若仍開不起來，請教室管理者確認有哪個通訊埠可用。

<!-- INSTRUCTOR_NOTE: 可補充教室 Wi-Fi 無法互連時的排查方式 -->

## 換成相機即時畫面

影片版接通後，換成 Pi 的相機。先確認相機排線接好，也沒有其他程式在用相機，例如第 43 章的預覽視窗。

```python
from pathlib import Path
import argparse
import threading
import time

import cv2
from flask import Flask, Response
from picamera2 import Picamera2
from ultralytics import YOLO
from werkzeug.serving import WSGIRequestHandler, make_server


def main():
    parser = argparse.ArgumentParser(description='Serve live camera YOLO frames on a trusted LAN.')
    parser.add_argument('--port', type=int, default=5000)
    parser.add_argument('--seconds', type=int, default=60)
    args = parser.parse_args()
    repo = Path.home() / 'ba5077'
    weights = repo / 'models' / 'yolov8n.pt'
    if not weights.is_file() or not weights.stat().st_size:
        raise FileNotFoundError(f'Missing weights: {weights}')
    model = YOLO(str(weights))
    app = Flask(__name__)
    finished = threading.Event()
    stats = {'frames': 0, 'elapsed': 0.0}
    stream_lock = threading.Lock()

    @app.get('/')
    def home():
        return ('<!doctype html><html><head><meta charset="utf-8">'
                '<title>RP5 YOLO camera</title></head><body>'
                '<h1>RP5 YOLO camera</h1>'
                f'<p>Live camera for {args.seconds} seconds; stream ends automatically.</p>'
                '<img src="/stream" alt="YOLO camera output">'
                '</body></html>')

    @app.get('/stream')
    def stream():
        if not stream_lock.acquire(blocking=False):
            return 'Stream already in use', 409

        def frames():
            camera = Picamera2()  # 有人開網頁才打開相機，結束一定釋放。
            start = time.perf_counter()
            try:
                camera.configure(camera.create_preview_configuration(
                    main={'size': (640, 480), 'format': 'RGB888'}))
                camera.start()
                time.sleep(1)
                start = time.perf_counter()
                while time.perf_counter() - start < args.seconds:
                    frame = camera.capture_array()
                    result = model.predict(frame, imgsz=320, device='cpu', verbose=False)[0]
                    ok, jpeg = cv2.imencode('.jpg', result.plot())
                    if not ok:
                        raise RuntimeError('JPEG encoding failed')
                    stats['frames'] += 1
                    yield b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n'
                yield b'--frame--\r\n'
            finally:
                stats['elapsed'] = time.perf_counter() - start
                camera.close()
                print('camera released', flush=True)
        response = Response(frames(), content_type='multipart/x-mixed-replace; boundary=frame')

        @response.call_on_close
        def end_stream():
            stream_lock.release()
            finished.set()

        return response

    class QuietHandler(WSGIRequestHandler):
        def log_request(self, code='-', size='-'):
            pass

    server = make_server('0.0.0.0', args.port, app, threaded=True, request_handler=QuietHandler)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    print('Listening port:', server.server_port, flush=True)
    print(f'Local URL: http://127.0.0.1:{server.server_port}/', flush=True)
    try:
        finished.wait(args.seconds + 90)
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
        elapsed = stats['elapsed']
        print('frames served:', stats['frames'], flush=True)
        print('average FPS:', round(stats['frames'] / elapsed, 2) if elapsed else 0, flush=True)
        print('server closed', flush=True)


if __name__ == '__main__':
    main()
```

和影片版比，只換了畫面來源：改用 `Picamera2`，設定和第 43 章一樣是 640×480、`RGB888`。相機在有人打開 `/stream` 時才啟動，送滿 `--seconds` 秒（預設 60）或關掉分頁時，`finally` 會執行 `camera.close()` 把相機還回去。同一時間只讓一個分頁看，第二個分頁會收到 `Stream already in use`。

終端機啟動相機版。

```bash
~/venvs/aiot-yolo/bin/python ~/ba5077/chapters/ch45-flask-yolo/stream_camera.py
```

看到 `Listening port: 5000`，就用和影片版相同的網址開啟，例如 `http://192.168.1.42:5000/`。網頁標題是 `RP5 YOLO camera`，下方是相機畫面。在相機前放杯子、手機或讓同學入鏡，比較容易看到框。60 秒後終端機依序印出 `camera released`、`frames served:`、`average FPS:` 和 `server closed`。Pi 5 用 CPU 推論，每秒大約 5～6 張。

遇到 `Camera __init__ sequence did not complete.`，表示相機被別的程式占用。關掉其他用到相機的視窗或終端機程式，再啟動一次。

## 數一數送了幾張

前面成功即可跳過。想多練習時，再啟動服務，比較瀏覽器實際看到的影格數與終端機 `frames served:` 的數字。串流結束時，部分瀏覽器會收起最後一張圖。相機版可加上 `--seconds 20`，看 `average FPS:` 和瀏覽器上的流暢度有沒有差別。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材、且確認缺少以下哪個檔案時，只執行該檔案對應的下載指令。下載後到「檔案管理員」確認檔案存在，再回到前面的執行步驟。若出現 `404`，請核對分支與檔名。

下載 `stream_video.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch45-flask-yolo/stream_video.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch45-flask-yolo/stream_video.py"
```

下載 `stream_camera.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch45-flask-yolo/stream_camera.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch45-flask-yolo/stream_camera.py"
```
