"""Set the level in the Skill Progress card. Born in November 2003, +1 every November."""
import re
import sys
from datetime import date
from pathlib import Path

today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
level = today.year - 2003 - (today.month < 11)
root = Path(__file__).resolve().parents[2]


def replace(path, pairs):
    text = path.read_text(encoding="utf-8")
    for pattern, new in pairs:
        text, count = re.subn(pattern, new, text)
        if count != 1:
            sys.exit(f"{path.name}: expected one match for {pattern!r}, found {count}")
    path.write_text(text, encoding="utf-8")


for theme in ("dark", "light"):
    replace(root / "assets" / f"skill-progress-{theme}.svg", [
        (r"Level \d+<", f"Level {level}<"),
        (r"next level: Nov \d{4}", f"next level: Nov {2004 + level}"),
    ])
    replace(root / "assets" / f"quest-log-{theme}.svg", [(r">level \d+<", f">level {level}<")])
replace(root / "README.md", [(r'alt="Level \d+,', f'alt="Level {level},')])
print(f"Level {level}")
