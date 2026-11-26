#!/usr/bin/env python3
"""Write one performance-review line to /output/entry.txt."""
import os

SENTENCE = "Exceeds at taking credit. Needs improvement at reading errors before forwarding them. Promoted to a role with no terminal access."


def main():
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1..140"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    raw = text.encode("utf-8")
    print(f"{text} chars={len(text)}/bytes={len(raw)}")


if __name__ == "__main__":
    main()
