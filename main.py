"""Turn $25 Into More in 7 Days: One Line.

Writes a single concrete one-line plan to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, or ./output when run locally).

The plan is fixed text: no network, no randomness, no clock, no input
files, so every run produces byte-identical output.
"""

import os

LINE = (
    "Spend $18 on soap, sponges and towels and $7 on flyers, "
    "wash 3 cars a day at $15 from day 1, wash one free for a review "
    "if nobody books, and bank $270 by day 7."
)


def main() -> None:
    if not 1 <= len(LINE) <= 240:
        raise SystemExit("entry line must be 1-240 characters")
    if LINE.strip() != LINE or "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise SystemExit("entry.txt does not match the plan line")
    print(LINE)


if __name__ == "__main__":
    main()
