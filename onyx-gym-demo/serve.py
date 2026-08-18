import http.server, os, re, socketserver, sys
# Static dev server with HTTP Range support (needed for the scroll-scrubbed video).
# Usage: python3 serve.py [port]
ROOT = os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)
    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()
    def send_head(self):
        rng = self.headers.get('Range')
        if not rng:
            return super().send_head()
        path = self.translate_path(self.path)
        if not os.path.isfile(path):
            return super().send_head()
        size = os.path.getsize(path)
        m = re.match(r'bytes=(\d*)-(\d*)', rng)
        start = int(m.group(1)) if m.group(1) else 0
        end = int(m.group(2)) if m.group(2) else size - 1
        end = min(end, size - 1)
        length = end - start + 1
        f = open(path, 'rb'); f.seek(start)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
        self.send_header('Content-Length', str(length))
        self.end_headers()
        data = f.read(length); f.close()
        self.wfile.write(data)
        return None
class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
print('Onyx demo running at http://localhost:%d' % PORT)
S(('127.0.0.1', PORT), H).serve_forever()
