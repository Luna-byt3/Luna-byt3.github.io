from pathlib import Path
from html import escape

src = Path("index.txt")
if not src.exists():
    raise SystemExit("create index.txt first")
body = "\n".join("<p>" + escape(p) + "</p>" for p in src.read_text(encoding="utf-8").split("\n\n") if p.strip())
Path("index.generated.html").write_text("<!doctype html><html lang=\"en\"><meta charset=\"utf-8\"><title>notes</title>" + body + "</html>", encoding="utf-8")
