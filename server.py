from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
import os

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")
    def log_message(self, *args):
        pass  # silence logs

def start_health_server():
    port = int(os.environ.get("PORT", 10801))
    server = HTTPServer(("0.0.0.0", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()   