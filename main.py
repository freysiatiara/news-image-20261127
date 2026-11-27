#!/usr/bin/env python3
"""News-image 27 Nov 2026 entrypoint (stdlib only).

Copies the pre-rendered entry.png beside this script to the grader's
output location. Deterministic: both runs write the same bytes.
"""
import os
import shutil


def resolve_output():
    for key in ("ENTRY_OUTPUT", "OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(key)
        if value:
            if key == "ENTRY_OUTPUT":
                return value
            return os.path.join(value, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = resolve_output()
    # Guard: when the output path already IS the bundled image, there is
    # nothing to copy; just make sure the mode is readable (0644).
    if os.path.abspath(src) == os.path.abspath(dst):
        os.chmod(dst, 0o644)
        return
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    # Read-back check: the copy must be byte-identical to the source.
    with open(src, "rb") as f:
        want = f.read()
    with open(dst, "rb") as f:
        got = f.read()
    if want != got:
        raise SystemExit("entry.png copy mismatch")


if __name__ == "__main__":
    main()
