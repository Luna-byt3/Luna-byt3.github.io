from datetime import datetime
from pathlib import Path
import sys

if len(sys.argv) < 2:
    raise SystemExit("usage: murmur TEXT")
with Path("murmur.txt").open("a", encoding="utf-8") as f:
    f.write(datetime.now().isoformat(timespec="minutes") + " " + " ".join(sys.argv[1:]) + "\n")
