"""Serve the release directory under the real Pages prefix, with HTTP compression."""
from contextlib import contextmanager
from gzip import compress
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from mimetypes import guess_type
from pathlib import Path
from threading import Thread
from urllib.parse import unquote, urlsplit

OUT = Path(__file__).resolve().parents[2] / '_site'
PREFIX = '/chameleon_library/'


@contextmanager
def serve():
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            path = unquote(urlsplit(self.path).path)
            file = (OUT / path.removeprefix(PREFIX)).resolve()
            if not path.startswith(PREFIX) or not file.is_relative_to(OUT):
                self.send_error(404)
                return
            if file.is_dir():
                file = file / 'index.html'
            if not file.is_file():
                self.send_error(404)
                return
            content = file.read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', guess_type(file)[0] or 'application/octet-stream')
            if file.suffix in ('.html','.css','.js','.json') and 'gzip' in self.headers.get('Accept-Encoding',''):
                content = compress(content, mtime=0)
                self.send_header('Content-Encoding','gzip')
            self.send_header('Content-Length',str(len(content)))
            self.end_headers()
            try:
                self.wfile.write(content)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def log_message(self,*_args):
            pass

    with ThreadingHTTPServer(('127.0.0.1',0), Handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f'http://127.0.0.1:{server.server_port}{PREFIX}'
        finally:
            server.shutdown()
