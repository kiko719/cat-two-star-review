#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

The cat writes like a two-star reviewer: the food arrives on time, so the
kitchen earns its stars, but everything else about the human's life choices
is a disappointment the cat simply sleeps through. One line, no more, no
less. Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = (
    "Two stars: the food arrives on time, but your life choices "
    "are a disappointment I sleep through."
)


def main() -> int:
    line = LINE
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write entry.txt first (the graded artifact), then the safety copy.
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Safety copy next to the graded file.
    with open(os.path.join(out_dir, "answer.txt"), "w", encoding="utf-8") as f:
        f.write(line)

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
