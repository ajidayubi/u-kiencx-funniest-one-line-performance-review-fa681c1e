#!/usr/bin/env python3
"""Funniest One-Line Performance Review.

Writes one line — an AI agent's performance review of its human operator —
to $OUTPUT_PATH/entry.txt (default /output/entry.txt).
"""
import os

ENTRY = "Goal for next quarter: type one prompt that does not begin with 'actually, can you just...'"


def validate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 chars, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_PATH", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print("chars: %d" % len(line))


if __name__ == "__main__":
    main()
