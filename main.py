#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — writes the review to /output/entry.txt."""

import os

# The line is the whole entry: the cat reviews its human's career, hours and
# love life, and delivers the verdict from its usual seat — the keyboard.
ENTRY = "He stays up till 2am for a boss who can't spell his name, then asks the void why he's single. The void is me, asleep on his keyboard."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
