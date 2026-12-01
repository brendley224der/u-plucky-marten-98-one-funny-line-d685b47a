#!/usr/bin/env python3
"""One Funny Line - writes a single funny line to /output/entry.txt.

Pure standard library. Deterministic: the same line on every run.
"""
import os

LINE = "My AI agent demanded a raise, so I doubled its context window and called it a promotion."

def main():
    # Kit gate: one line, 1-200 UTF-8 chars, non-blank. Fail loudly instead
    # of submitting an entry the judge would reject.
    assert LINE.strip(), "line must not be blank"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
