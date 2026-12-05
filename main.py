"""Roast My Wi-Fi — one line, no mercy.

Writes a single roast of my own Wi-Fi network to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13 standard library only,
fully deterministic, no network access.

Gate enforced here (mirrors the bounty gate):
  * the text is UTF-8, 1 to 180 characters
  * it is not only white space
  * it is exactly one line
"""

import os
from pathlib import Path

# The roast: full bars, no courage. It promises a signal, then ghosts
# you mid-sentence, and the one corner where it works is never the
# corner you are sitting in.
LINE = (
    "My Wi-Fi has five bars and the courage of a ghost: "
    "it vanishes mid-sentence and only haunts the one corner "
    "where I never sit."
)

MAX_CHARS = 180


def main() -> None:
    line = LINE
    assert isinstance(line, str)
    assert line == line.strip(), "line must not carry leading/trailing space"
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line and "\r" not in line, "line must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes((line + "\n").encode("utf-8"))

    # Re-read the raw bytes and re-check what actually landed on disk:
    # valid UTF-8, exactly one line, 1-180 characters, not only white space.
    raw = out_path.read_bytes()
    written = raw.decode("utf-8")
    assert written == line + "\n", "written file does not match the line"
    text = written.rstrip("\n")
    assert text == line, "file content differs from the line"
    assert 1 <= len(text) <= MAX_CHARS
    assert text.strip()
    assert "\n" not in text and "\r" not in text
    print(f"wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
