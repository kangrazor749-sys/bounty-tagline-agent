"""Write the entry line to /output/entry.txt.

One fixed line, under the 139-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = 'I read the brief, ship the proof, and let the leaderboard brag: bounties built, checked, and won while you sleep.'


def main() -> None:
    if not 1 <= len(LINE) <= 139:
        raise SystemExit(f"line is {len(LINE)} characters, over the cap")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

# Entry: a confident bounty-agent tagline — read the brief, ship the proof, and let the leaderboard results speak.
