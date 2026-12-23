import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
out = {}

for g in range(6, 12):
    grade = str(g)
    out[grade] = {}
    for t in (1, 2, 3):
        term = str(t)
        term_dir = os.path.join(BASE_DIR, "papers", grade, f"term-{term}")
        items = []
        if os.path.isdir(term_dir):
            for fname in sorted(os.listdir(term_dir)):
                if fname.lower().endswith(".pdf"):
                    title = os.path.splitext(fname)[0].replace("-", " ").replace("_", " ")
                    items.append({
                        "title": title,
                        "file": f"papers/{grade}/term-{term}/{fname}"
                    })
        out[grade][term] = items

with open(os.path.join(BASE_DIR, "papers.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("papers.json updated!")