import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class ICTHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/papers":
            qs = parse_qs(parsed.query)
            grade = (qs.get("grade", [""])[0]).strip()
            term = (qs.get("term", [""])[0]).strip()

            term_dir = os.path.join(BASE_DIR, "papers", grade, f"term-{term}")
            items = []
            if grade in {"6","7","8","9","10","11"} and term in {"1","2","3"} and os.path.isdir(term_dir):
                for fname in sorted(os.listdir(term_dir)):
                    if fname.lower().endswith(".pdf"):
                        title = os.path.splitext(fname)[0].replace("-", " ").replace("_", " ")
                        items.append({
                            "title": title,
                            "file": f"papers/{grade}/term-{term}/{fname}"
                        })

            body = json.dumps(items, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), ICTHandler)
    print("Serving at http://localhost:8000")
    server.serve_forever()