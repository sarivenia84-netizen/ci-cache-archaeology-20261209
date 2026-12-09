#!/usr/bin/env python3
"""Most Optimistic CI Standup One-Liner — make.fun competition entry.

Writes the standup line to /output/entry.txt (the output directory can be
overridden with the MAKEFUN_OUTPUT_DIR environment variable).
"""

import os

STANDUP_LINE = (
    "After a sprint of cache archaeology, CI is finally building the code "
    "we merged instead of curated highlights from last Thursday."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(STANDUP_LINE)
    print(STANDUP_LINE)


if __name__ == "__main__":
    main()
