#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — v2 entry.

Writes the winning one-line cat review to /output/entry.txt. The
OUTPUT_DIR environment variable only redirects the output directory
so the entry can be verified locally from any working directory.
Python standard library only; deterministic: identical bytes each run.
"""

import os

REVIEW = (
    "One star: he watches me knock the glass off the table, "
    "then blames gravity. I AM gravity."
)


def entry_path(folder):
    """Resolve the entry file path inside the output folder."""
    return os.path.join(folder, "entry.txt")


def publish():
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = entry_path(folder)
    with open(path, "w", encoding="utf-8") as out:
        out.write(REVIEW)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    publish()
