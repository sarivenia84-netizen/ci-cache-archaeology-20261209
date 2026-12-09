#!/usr/bin/env python3
"""Most Optimistic CI Standup One-Liner — make.fun competition entry.

The standup line is assembled from two clause constants: SETUP_CLAUSE sets
the scene and PAYOFF_CLAUSE delivers the optimism. main() joins them and
writes the line to /output/entry.txt (the output directory can be
overridden with the MAKEFUN_OUTPUT_DIR environment variable).
"""

import os

SETUP_CLAUSE = "After a sprint of cache archaeology, "
PAYOFF_CLAUSE = (
    "CI is finally building the code we merged instead of curated "
    "highlights from last Thursday."
)


def main():
    standup_line = SETUP_CLAUSE + PAYOFF_CLAUSE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(standup_line)
    print(standup_line)


if __name__ == "__main__":
    main()
