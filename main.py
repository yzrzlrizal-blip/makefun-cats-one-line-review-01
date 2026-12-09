#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single short line to /output/entry.txt: the review a cat
would write about its human's life choices, in the cat's own voice.
Pure standard library and deterministic: the same line on every run,
no network, no clock, no randomness, no files read.
"""

import os

REVIEW = "Stays up past midnight for a job that pays for my salmon, then wonders why he's still single. Two stars: the lap is warm and dinner is never late."


def output_dir() -> str:
    """Directory the grader mounts for the entry artifact."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    line = REVIEW.strip()
    if not line or len(line) > 199:
        raise SystemExit("review line must be 1-199 characters")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
