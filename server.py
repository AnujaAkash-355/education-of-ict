import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VALID_GRADES = {"6", "7", "8", "9", "10", "11"}
VALID_TERMS = {"1", "2", "3"}


def pretty_title(filename: str) -> str:
    name = os.path.splitext(filename)[0]
    return name.replace("-", " ").replace("_", " ").strip()


def scan_pdfs(folder_path: str, web_prefix: str) -> list:
    items = []
    if os.path.isdir(folder_path):
        for fname in sorted(os.listdir(folder_path)):
            if fname.lower().endswith(".pdf"):
                items.append({
                    "title": pretty_title(fname),
                    "file": f"{web_prefix}/{fname}",
                })
    return items


class ICTHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def send_json(self, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/papers":
            qs = parse_qs(parsed.query)
            grade = (qs.get("grade", [""])[0]).strip()
            term = (qs.get("term", [""])[0]).strip()
            items = []
            if grade in VALID_GRADES and term in VALID_TERMS:
                term_dir = os.path.join(BASE_DIR, "papers", grade, f"term-{term}")
                items = scan_pdfs(term_dir, f"papers/{grade}/term-{term}")
            self.send_json(items)
            return

        if parsed.path == "/api/textbooks":
            qs = parse_qs(parsed.query)
            grade = (qs.get("grade", [""])[0]).strip()
            items = []
            if grade in VALID_GRADES:
                grade_dir = os.path.join(BASE_DIR, "Text book", grade)
                items = scan_pdfs(grade_dir, f"Text book/{grade}")
            self.send_json(items)
            return

        super().do_GET()


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), ICTHandler)
    print("Serving at http://127.0.0.1:8000")
    server.serve_forever()