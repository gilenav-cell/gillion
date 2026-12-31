# Minimal stand-in for the public relay (POST /topic, GET /topic/sse?since=...) used only for automated tests.
import json, queue, sys, threading, time, uuid
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
TOPICS, SUBS, LOCK = {}, {}, threading.Lock()
class H(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *a): pass
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS'); self.send_header('Access-Control-Allow-Headers', '*')
    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.send_header('Content-Length', '0'); self.end_headers()
    def do_POST(self):
        topic = self.path.strip('/').split('?')[0]
        body = self.rfile.read(int(self.headers.get('Content-Length', 0))).decode()
        msg = {'id': uuid.uuid4().hex[:12], 'time': int(time.time()), 'event': 'message', 'topic': topic, 'message': body}
        with LOCK:
            TOPICS.setdefault(topic, []).append(msg)
            for q in SUBS.get(topic, []): q.put(msg)
        out = json.dumps(msg).encode()
        self.send_response(200); self._cors(); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(out))); self.end_headers(); self.wfile.write(out)
    def do_GET(self):
        path = self.path.split('?')[0].strip('/')
        if not path.endswith('/sse'):
            self.send_response(404); self._cors(); self.send_header('Content-Length', '0'); self.end_headers(); return
        topic = path[:-4]; q = queue.Queue()
        with LOCK:
            old = list(TOPICS.get(topic, [])); SUBS.setdefault(topic, []).append(q)
        self.send_response(200); self._cors(); self.send_header('Content-Type', 'text/event-stream'); self.send_header('Cache-Control', 'no-cache'); self.send_header('Connection', 'keep-alive'); self.end_headers()
        try:
            self.wfile.write(('event: open\ndata: ' + json.dumps({'id': 'o', 'event': 'open', 'topic': topic}) + '\n\n').encode())
            for m in old: self.wfile.write(('data: ' + json.dumps(m) + '\n\n').encode())
            self.wfile.flush()
            while True:
                try: m = q.get(timeout=5); self.wfile.write(('data: ' + json.dumps(m) + '\n\n').encode())
                except queue.Empty: self.wfile.write(('event: keepalive\ndata: {"event":"keepalive"}\n\n').encode())
                self.wfile.flush()
        except Exception: pass
        finally:
            with LOCK:
                if q in SUBS.get(topic, []): SUBS[topic].remove(q)
ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1])), H).serve_forever()
