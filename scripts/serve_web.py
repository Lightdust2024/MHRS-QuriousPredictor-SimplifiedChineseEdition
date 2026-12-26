"""Run the desktop UI in a normal browser (Edge/Chrome) for development.

The page calls the Python API through ``window.pywebview.api``. This server serves the same
``web/index.html``, injects a small fetch-based shim for that bridge and maps every API method to
``POST /api/<method>`` so the page runs in a real browser with its developer tools.
Native file dialogs (choose game folder, save as) are disabled in this mode.

Usage:  .venv\\Scripts\\python.exe scripts\\serve_web.py [--port 8765] [--open]
"""

from __future__ import annotations

import argparse
import json
import sys
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from qurious_predictor.app import Api  # noqa: E402

PAGE = ROOT / "qurious_predictor" / "web" / "index.html"

SHIM = """<script>
(() => {
  const call = name => (...args) => fetch("/api/" + encodeURIComponent(name), {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(args),
  }).then(async r => {
    const text = await r.text();
    if (!r.ok) throw new Error(text || r.statusText);
    return JSON.parse(text);
  });
  window.pywebview = { api: new Proxy({}, { get: (_, name) => call(String(name)) }) };
  window.addEventListener("load", () => window.dispatchEvent(new Event("pywebviewready")));
})();
</script>
"""

API = Api()
NOOP_METHODS = {"choose_game_dir", "save_text", "set_title"}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, code: int, body: str, ctype: str):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.split("?", 1)[0] in ("/", "/index.html"):
            html = PAGE.read_text(encoding="utf-8").replace("</body>", SHIM + "</body>", 1)
            self._send(200, html, "text/html; charset=utf-8")
        else:
            self._send(404, "not found", "text/plain; charset=utf-8")

    def do_POST(self):
        if not self.path.startswith("/api/"):
            self._send(404, "not found", "text/plain; charset=utf-8")
            return
        name = self.path[len("/api/"):].split("?", 1)[0]
        try:
            length = int(self.headers.get("Content-Length") or 0)
            args = json.loads(self.rfile.read(length).decode("utf-8") or "[]")
            if name in NOOP_METHODS:
                result = {"saved": None} if name == "save_text" else None
            else:
                method = getattr(API, name, None)
                if not callable(method):
                    self._send(404, json.dumps({"error": f"unknown API method: {name}"}), "application/json; charset=utf-8")
                    return
                result = method(*args)
        except Exception as e:
            traceback.print_exc()
            self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
            return
        self._send(200, json.dumps(result, ensure_ascii=False), "application/json; charset=utf-8")


def main():
    parser = argparse.ArgumentParser(description="Serve the Qurious Predictor UI in a normal browser.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--open", action="store_true", help="open the served URL in the default browser")
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    url = f"http://{args.host}:{args.port}/"
    print(f"Serving {url}  (open it in Edge; Ctrl+C to stop)")
    print("Native file dialogs (game folder, save as) are disabled in browser mode.")
    if args.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
