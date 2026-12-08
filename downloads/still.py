from pathlib import Path
from html import escape

src = Path("index.txt")
if not src.exists():
    raise SystemExit("create index.txt first")
body = "\n".join("<p>" + escape(p.strip()) + "</p>"
                 for p in src.read_text(encoding="utf-8").split("\n\n")
                 if p.strip())
Path("index.generated.html").write_text(
    '<!doctype html>\n<html lang="en">\n<head><meta charset="utf-8">'
    '<title>notes</title></head>\n<body>\n' + body + '\n</body>\n</html>\n',
    encoding="utf-8",
)
