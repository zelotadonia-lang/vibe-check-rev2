"""Vibe Check — one line naming the vibe this codebase gives off.

A blind tournament recorded in the build log chose the entry line itself;
this module only carries it to the output file, byte for byte, every run.
"""

import os
import stat

ENTRY = (
    "Our README promises a good time, our LICENSE promises nothing, "
    "and our only test makes sure the joke fits in 199 characters."
)


def output_path():
    """Where the entry goes: env override first, /output/entry.txt otherwise."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
