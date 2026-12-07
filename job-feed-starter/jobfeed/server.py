"""Tiny stdlib HTTP server exposing the fresher feed.

Run: python -m jobfeed.server   (serves on http://localhost:8000)
Endpoint: GET /jobs?city=Pune&q=analyst  -> JSON, newest first.
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from jobfeed.feed import load, search

JOBS = load()  # loaded once at startup


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/jobs":
            self.send_error(404, "use GET /jobs")
            return
        qs = parse_qs(parsed.query)
        results = search(
            JOBS,
            city=qs.get("city", [None])[0],
            role_contains=qs.get("q", [None])[0],
        )
        body = json.dumps(results).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")  # ponytail: open CORS, this is a read-only public feed
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass  # quiet


if __name__ == "__main__":
    ThreadingHTTPServer(("", 8000), Handler).serve_forever()
