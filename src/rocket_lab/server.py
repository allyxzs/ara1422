"""Local-only HTTP server (127.0.0.1:14220)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo
from .web import PAGE

PORT = 14220

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _send(self, code, body, ctype="application/json"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._send(200, PAGE, "text/html")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1422", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo()))
        else:
            self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/lab":
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            self._send(200, json.dumps({"input": body, "result": analyze(body)}))
        except Exception as exc:
            self._send(400, json.dumps({"error": str(exc)}))

def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

def serve(port=PORT):
    print(f"ARA 1422 Rocket Equation Lab at http://127.0.0.1:{port}")
    make_server(port).serve_forever()
