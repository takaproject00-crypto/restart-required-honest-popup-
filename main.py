"""Restart Required to Update: The Honest One-Line Popup.

Reads the chosen one-line popup text from prediction.txt, checks it is a
single line of at most 199 characters, and writes it to /output/entry.txt.
"""

from pathlib import Path

MAX_CHARS = 199

line = Path(__file__).resolve().parent.joinpath("prediction.txt").read_text(
    encoding="utf-8"
).strip()

if not line:
    raise SystemExit("prediction.txt is empty")
if "\n" in line:
    raise SystemExit("entry must be a single line")
if len(line) > MAX_CHARS:
    raise SystemExit(
        f"entry is {len(line)} characters, over the {MAX_CHARS}-character limit"
    )

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
print(line)
