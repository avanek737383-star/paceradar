#!/usr/bin/env python3
"""PaceRadar: Persistent Tailscale HTTPS Target Car Speed Estimator."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 8106
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0ea5e9"/>
      <stop offset="100%" stop-color="#22c55e"/>
    </linearGradient>
  </defs>
  <rect width="128" height="128" rx="28" fill="#090d16"/>
  <circle cx="64" cy="64" r="44" fill="none" stroke="url(#g)" stroke-width="6" stroke-dasharray="10 6"/>
  <circle cx="64" cy="64" r="24" fill="none" stroke="#38bdf8" stroke-width="3" opacity="0.7"/>
  <path d="M64 64 L92 36" stroke="#22c55e" stroke-width="5" stroke-linecap="round"/>
  <circle cx="64" cy="64" r="6" fill="#f8fafc"/>
</svg>"""

MANIFEST = {
    "name": "PaceRadar - Car Speed Tracker",
    "short_name": "PaceRadar",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#070b12",
    "theme_color": "#070b12",
    "icons": [
        {"src": "/icon.svg", "sizes": "any", "type": "image/svg+xml"}
    ],
}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def _send(self, status, content_type, data):
        if isinstance(data, str):
            data = data.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            with open(os.path.join(BASE_DIR, "index.html"), "rb") as f:
                self._send(200, "text/html; charset=utf-8", f.read())
        elif path == "/healthz":
            self._send(200, "application/json", json.dumps({"ok": True, "service": "pace-radar", "port": PORT}))
        elif path == "/icon.svg":
            self._send(200, "image/svg+xml", ICON_SVG)
        elif path == "/manifest.webmanifest":
            self._send(200, "application/manifest+json", json.dumps(MANIFEST))
        else:
            self._send(404, "text/plain; charset=utf-8", "Not Found")


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"PaceRadar listening on http://{HOST}:{PORT}")
    server.serve_forever()
