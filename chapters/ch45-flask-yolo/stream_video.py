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
