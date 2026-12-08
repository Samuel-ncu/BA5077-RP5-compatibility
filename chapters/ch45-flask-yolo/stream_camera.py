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
