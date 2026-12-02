from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from urllib.request import urlopen


class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello, AIoT!")


with HTTPServer(("127.0.0.1", 0), DemoHandler) as server:
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        with urlopen(f"http://127.0.0.1:{server.server_port}/", timeout=5) as response:
            print("HTTP", response.status)
            print(response.read().decode())
    finally:
        server.shutdown()
        thread.join()
