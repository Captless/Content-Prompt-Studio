"""
Alina Prompt Studio â”€ local HTTP server with prompt-building UI.
Serves at http://localhost:8000

Run:  py server.py
"""

import http.server
import json
import os
import sys
import time
import uuid
import webbrowser
from datetime import datetime
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

BASE = Path(__file__).resolve().parent.parent      # OFM root
OUTPUTS = BASE / "outputs"
PIPELINE_DIR = BASE / "pipeline"
WEBUI_DIR = BASE / "webui"
ACTIVITY_LOG = WEBUI_DIR / "activity.json"
PORT = 8000

sys.path.insert(0, str(BASE))
from core import caption_banks as cap_banks

sys.path.insert(0, str(PIPELINE_DIR))
from prompt_bank import list_presets, build_jobs_multi



def _extract_file_part(raw, boundary):
    """Pull the first multipart file part (name=file). Returns (bytes, content_type)."""
    parts = raw.split(b"--" + boundary)
    for part in parts:
        if part in (b"", b"--", b"--\r\n"):
            continue
        if part.startswith(b"\r\n"):
            part = part[2:]
        header_end = part.find(b"\r\n\r\n")
        if header_end == -1:
            continue
        headers = part[:header_end].decode("utf-8", "ignore")
        body = part[header_end + 4:]
        if body.endswith(b"\r\n"):
            body = body[:-2]
        if 'name="file"' not in headers:
            continue
        ct = "application/octet-stream"
        for line in headers.split("\r\n"):
            if line.lower().startswith("content-type:"):
                ct = line.split(":", 1)[1].strip()
        return body, ct
    return None, ""



def _load_activity():
    if ACTIVITY_LOG.exists():
        try:
            return json.loads(ACTIVITY_LOG.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []


def _log_activity(message):
    entries = _load_activity()
    entries.insert(0, {
        "time": datetime.now().strftime("%H:%M"),
        "message": message,
    })
    # keep last 50
    ACTIVITY_LOG.write_text(json.dumps(entries[:50], indent=2), encoding="utf-8")



# â”€â”€ HTTP Handler â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"

        # Serve static assets (CSS, JS, images)
        if self.path.startswith("/static/"):
            file_path = STATIC_DIR / self.path[8:]  # strip "/static/"
            if file_path.is_file():
                content_types = {".css": "text/css", ".js": "text/javascript", ".html": "text/html", ".png": "image/png", ".jpg": "image/jpeg"}
                ct = content_types.get(file_path.suffix, "application/octet-stream")
                self.send_response(200)
                self.send_header("Content-Type", ct)
                self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
                self.send_header("Pragma", "no-cache")
                self.end_headers()
                self.wfile.write(file_path.read_bytes())
            else:
                self.send_error(404)
            return

        if path == "/" or path == "/index.html":
            self._serve_homepage()
        elif path == "/api/ping":
            self._json({"ok": True})
        elif path == "/api/activity":
            self._json(_load_activity())
        elif path == "/api/presets":
            self._json(list_presets())
        elif path == "/api/caption-banks":
            self._json({"ok": True, "banks": cap_banks.list_banks()})

        elif path == "/api/caption-banks/active":
            self._json({"ok": True, "active": cap_banks.get_active_bank_id()})

        elif path == "/api/caption-banks/pools":
            bank_id = parse_qs(parsed.query).get("id", [None])[0] or cap_banks.get_active_bank_id()
            self._json({"ok": True, "pools": cap_banks.get_pools_for(bank_id), "bank_id": bank_id})

        elif path == "/api/caption-banks/export":
            bank_id = parse_qs(parsed.query).get("id", [None])[0]
            result = cap_banks.export_bank(bank_id)
            if not result.get("ok"):
                self._json(result, 400)
                return
            payload = result["content"].encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/x-python")
            self.send_header("Content-Disposition", f'attachment; filename="{result["filename"]}"')
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(payload)
            return

        else:
            # Try static file from outputs/
            static = OUTPUTS / parsed.path.lstrip("/")
            if static.exists() and static.is_file():
                self._serve_file(static)
            else:
                self._json({"error": "not found"}, 404)

    def do_POST(self):
        parsed = urlparse(self.path)
        body = self._read_body()

        if parsed.path == "/api/captions/generate":
            count = int(body.get("count", 10) or 10)
            count = max(1, min(count, 30))
            hook = (body.get("hook") or "").strip()
            hook_types = [hook] if hook else None
            content_idea = (body.get("content_idea") or "").strip() or None
            bank_id = (body.get("bank_id") or "").strip() or None
            pools = None
            if bank_id:
                pools = cap_banks.get_pools_for(bank_id)
            try:
                sys.path.insert(0, str(BASE / "scripts"))
                from alina_textgen import batch_generate
                captions = batch_generate(count=count, hook_types=hook_types, content_idea=content_idea, pools=pools)
                self._json({"ok": True, "captions": captions, "count": len(captions)})
            except ValueError as e:
                self._json({"ok": False, "error": str(e)}, 400)
            except Exception as e:
                self._json({"ok": False, "error": str(e)}, 500)

        elif parsed.path == "/api/prompts/generate":
            vibe = body.get("vibe", "indoor")
            camera_style = body.get("camera_style", "handheld")
            lighting = body.get("lighting", "warm")
            time_of_day = body.get("time_of_day", "day")
            top_category = body.get("top_category", "tank")
            bottom_category = body.get("bottom_category", "miniskirt")
            destination = (body.get("destination") or "socials").strip()
            count = int(body.get("count", 6))
            try:
                jobs = build_jobs_multi(
                    count=count, vibe=vibe,
                    camera_style=camera_style, lighting=lighting,
                    time_of_day=time_of_day, destination=destination,
                    top_category=top_category,
                    bottom_category=bottom_category,
                )
                # Prompt drafts returned directly; never written to retired pipeline dir.
                self._json({"ok": True, "jobs": jobs, "count": len(jobs)})
            except Exception as e:
                self._json({"ok": False, "error": str(e)})

        elif parsed.path == "/api/caption-banks/create":
            result = cap_banks.create_bank(body)
            if result.get("ok"):
                _log_activity(f"Caption bank created: {result['bank']['name']}")
                self._json(result)
            else:
                self._json({"ok": False, "error": result.get("error", "unknown")}, 400)

        elif parsed.path == "/api/caption-banks/update":
            bank_id = (body.get("id") or "").strip()
            if not bank_id:
                self._json({"ok": False, "error": "missing id"}, 400)
            else:
                result = cap_banks.update_bank(bank_id, body)
                if result.get("ok"):
                    _log_activity(f"Caption bank updated: {result['bank']['name']}")
                    self._json(result)
                else:
                    self._json({"ok": False, "error": result.get("error", "unknown")}, 400)

        elif parsed.path == "/api/caption-banks/active":
            bank_id = (body.get("id") or "").strip()
            result = cap_banks.set_active_bank_id(bank_id)
            if result.get("ok"):
                _log_activity(f"Active caption bank set to: {bank_id or 'builtin'}")
                self._json(result)
            else:
                self._json({"ok": False, "error": result.get("error", "unknown")}, 400)

        elif parsed.path == "/api/caption-banks/delete":
            bank_id = (body.get("id") or "").strip()
            if not bank_id:
                self._json({"ok": False, "error": "missing id"}, 400)
            else:
                result = cap_banks.delete_bank(bank_id)
                if result.get("ok"):
                    _log_activity(f"Caption bank deleted: {bank_id}")
                    self._json(result)
                else:
                    self._json({"ok": False, "error": result.get("error", "unknown")}, 400)

        elif parsed.path == "/api/caption-banks/import":
            name = (body.get("name") or "").strip()
            content = body.get("content")
            if not content or not isinstance(content, str):
                self._json({"ok": False, "error": "missing file content"}, 400)
            else:
                result = cap_banks.import_bank(name, content)
                if result.get("ok"):
                    _log_activity(f"Caption bank imported: {result['bank']['name']}")
                    self._json(result)
                else:
                    self._json({"ok": False, "error": result.get("error", "unknown")}, 400)

        else:
            self._json({"error": "not found"}, 404)

    def _serve_homepage(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.end_headers()
        self.wfile.write(_load_homepage().encode("utf-8"))

    def _json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length:
            return json.loads(self.rfile.read(length))
        return {}

    def _serve_file(self, path):
        ext = path.suffix.lower()
        mime = {
            ".html": "text/html", ".css": "text/css", ".js": "application/javascript",
            ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".webp": "image/webp", ".gif": "image/gif",
            ".mp4": "video/mp4", ".json": "application/json", ".txt": "text/plain",
        }.get(ext, "application/octet-stream")
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.end_headers()
        with open(path, "rb") as f:
            self.wfile.write(f.read())

    def log_message(self, fmt, *args):
        pass  # quieter


# â”€â”€ Homepage HTML â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

STATIC_DIR = WEBUI_DIR / "static"


def _load_homepage():
    """Load homepage HTML from static/index.html."""
    html_path = STATIC_DIR / "index.html"
    if html_path.exists():
        return html_path.read_text(encoding="utf-8")
    return "<h1>OFM Control Panel</h1><p>Error: static/index.html not found</p>"


# â”€â”€ Run â”€â”€
if __name__ == "__main__":
    port = 8000
    # Enable ANSI colors on Windows
    if sys.platform == 'win32':
        os.system('')

    # Color codes
    class Colors:
        GREEN = '\033[92m'
        BLUE = '\033[94m'
        YELLOW = '\033[93m'
        CYAN = '\033[96m'
        BOLD = '\033[1m'
        END = '\033[0m'
        GRAY = '\033[37m'

    webbrowser.open(f"http://localhost:{port}")
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)

    # Enhanced startup display
    print(f"\n{Colors.GRAY}{'=' * 50}{Colors.END}")
    print(f"{Colors.BOLD}>> Alina Prompt Studio Server{Colors.END}")
    print(f"{Colors.GRAY}{'=' * 50}{Colors.END}")
    print(f"URL:  {Colors.YELLOW}http://localhost:{port}{Colors.END}")
    print(f"Status: {Colors.GREEN}{Colors.BOLD}ONLINE{Colors.END}")
    print(f"Dir:    {Colors.CYAN}{os.getcwd()}{Colors.END}")
    print(f"{Colors.GRAY}{'=' * 50}{Colors.END}")
    print(f"{Colors.YELLOW}Tip: Press Ctrl+C to stop server{Colors.END}\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}! Shutdown signal received...{Colors.END}")
        server.shutdown()
        print(f"{Colors.GREEN}+ Server stopped gracefully.{Colors.END}")


