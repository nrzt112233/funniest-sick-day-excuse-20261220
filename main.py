#!/usr/bin/env python3
"""Write the one-line sick-day excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I can't come in today — I sneezed so hard my back "
    "cracked, and I'm now legally a piece of furniture until further notice."
)


def main() -> int:
    # Gate: one line, 1-160 characters, not only white space.
    assert "\n" not in EXCUSE and "\r" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 160
    assert EXCUSE.strip()
    # Default is the grader's /output; the env override only helps local tests.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
