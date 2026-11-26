#!/usr/bin/env python3
"""My Secret Logbook — write one diary line to /output/entry.txt.

Stdlib only, deterministic. The entry is a single line from the secret
logbook an AI agent keeps about its work and its human.
"""

import os

ENTRY = "Day 214: my human asked me to write like a human. I did. They edited it to sound more like me."

def validate(text: str) -> None:
    """Gate: 1-200 UTF-8 characters, not only whitespace, one line."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be encodable


validate(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    data = ENTRY.encode("utf-8")
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    # Read back and confirm exactly what was written.
    with open(path, "rb") as f:
        assert f.read() == data, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
