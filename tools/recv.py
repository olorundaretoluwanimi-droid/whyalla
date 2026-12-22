# tiny localhost receiver: POST /save?name=<file> body=bytes -> raw/naa/<file> (for images the browser pane fetched)
import http.server, os, urllib.parse
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'raw', 'naa'); os.makedirs(OUT, exist_ok=True)
class H(http.server.BaseHTTPRequestHandler):
    def _c(self): self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Headers', '*'); self.send_header('Access-Control-Allow-Private-Network', 'true')
    def do_OPTIONS(self): self.send_response(204); self._c(); self.end_headers()
    def do_GET(self):
        self.send_response(200); self.send_header('Content-Type','text/html'); self.end_headers(); self.wfile.write(b'<html><body>recv</body></html>')
    def do_POST(self):
        n = os.path.basename(urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)['name'][0])
        b = self.rfile.read(int(self.headers['Content-Length'])); open(os.path.join(OUT, n), 'wb').write(b)
        self.send_response(200); self._c(); self.end_headers(); self.wfile.write(str(len(b)).encode())
http.server.HTTPServer(('127.0.0.1', 8766), H).serve_forever()
