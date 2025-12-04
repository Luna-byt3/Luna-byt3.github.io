from pathlib import Path

text = Path("index.txt").read_text()
Path("index.generated.html").write_text("<p>" + text + "</p>")
