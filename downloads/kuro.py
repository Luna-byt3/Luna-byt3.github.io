from pathlib import Path
import sys

p = Path("todo.txt")
if len(sys.argv) > 1:
    with p.open("a", encoding="utf-8") as f:
        f.write("[ ] " + " ".join(sys.argv[1:]) + "\n")
elif p.exists():
    print(p.read_text(encoding="utf-8"), end="")
