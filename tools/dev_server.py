"""Server lokal yang meniru aturan vercel.json (redirect 301, rewrite, trailingSlash, 404.html) untuk pengembangan & pengujian.
   python tools/dev_server.py [port]   -> http://localhost:5500  (default port 5500)
Mendukung kecocokan path persis (sesuai yang dihasilkan tools/vercel_config.py)."""
import http.server, json, mimetypes, os, sys, urllib.parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CFG = json.load(open(os.path.join(ROOT, 'vercel.json'), encoding='utf8'))
REDIR = {r['source']: r for r in CFG.get('redirects', [])}
REWR = {r['source']: r['destination'] for r in CFG.get('rewrites', [])}
mimetypes.add_type('image/webp', '.webp'); mimetypes.add_type('font/woff2', '.woff2')


class H(http.server.BaseHTTPRequestHandler):
    server_version = 'UTDev'

    def log_message(self, *a): pass

    def _send(self, code, body=b'', ctype='text/html; charset=utf-8', extra=None, head=False):
        self.send_response(code)
        self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(body)))
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers()
        if not head: self.wfile.write(body)

    def _file(self, rel):
        p = os.path.normpath(os.path.join(ROOT, rel.lstrip('/')))
        if not p.startswith(ROOT) or not os.path.isfile(p): return None
        return p

    def handle_any(self, head=False):
        u = urllib.parse.urlsplit(self.path); path = urllib.parse.unquote(u.path); qs = ('?' + u.query) if u.query else ''
        if len(path) > 1 and path.endswith('/') and CFG.get('trailingSlash') is False:
            return self._send(308, extra={'Location': path.rstrip('/') + qs}, head=head)
        if path in REDIR:
            r = REDIR[path]
            return self._send(r.get('statusCode', 308), extra={'Location': r['destination'] + qs}, head=head)
        target = None
        if path == '/': target = '/index.html'
        elif self._file(path): target = path
        elif path in REWR: target = REWR[path]
        f = self._file(target) if target else None
        if not f:
            nf = self._file('404.html'); body = open(nf, 'rb').read() if nf else b'404'
            return self._send(404, body, head=head)
        ctype = mimetypes.guess_type(f)[0] or 'application/octet-stream'
        if ctype.startswith('text/') or ctype in ('application/javascript', 'application/json'): ctype += '; charset=utf-8'
        self._send(200, open(f, 'rb').read(), ctype, head=head)

    def do_GET(self): self.handle_any()
    def do_HEAD(self): self.handle_any(True)


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5500
    http.server.ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
