import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GRADES = ["6", "7", "8", "9", "10", "11"]
TERMS = ["1", "2", "3"]


def pretty_title(filename: str) -> str:
    name = os.path.splitext(filename)[0]
    return name.replace("-", " ").replace("_", " ").strip()


def build_papers() -> dict:
    data = {}
    for g in GRADES:
        data[g] = {}
        for t in TERMS:
            term_dir = os.path.join(BASE_DIR, "papers", g, f"term-{t}")
            items = []
            if os.path.isdir(term_dir):
                for fname in sorted(os.listdir(term_dir)):
                    if fname.lower().endswith(".pdf"):
                        items.append({
                            "title": pretty_title(fname),
                            "file": f"papers/{g}/term-{t}/{fname}",
                        })
            data[g][t] = items

    out_path = os.path.join(BASE_DIR, "papers.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return data


def build_textbooks() -> dict:
    data = {}
    for g in GRADES:
        grade_dir = os.path.join(BASE_DIR, "Text book", g)
        items = []
        if os.path.isdir(grade_dir):
            for fname in sorted(os.listdir(grade_dir)):
                if fname.lower().endswith(".pdf"):
                    items.append({
                        "title": pretty_title(fname),
                        "file": f"Text book/{g}/{fname}",
                    })
        data[g] = items

    out_path = os.path.join(BASE_DIR, "textbooks.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return data


if __name__ == "__main__":
    papers = build_papers()
    textbooks = build_textbooks()
    paper_count = sum(len(papers[g][t]) for g in GRADES for t in TERMS)
    book_count = sum(len(textbooks[g]) for g in GRADES)
    print(f"Updated papers.json ({paper_count} PDFs) and textbooks.json ({book_count} PDFs)")