#!/usr/bin/env python3
"""Copy the bundled 27 November 2026 news image to the output directory.

The grader runs this with no network and standard library only, so the
program does nothing but copy entry.png next to this file into the
output directory and check the copy is byte-identical.
"""

import hashlib
import os
import shutil
import sys

MAX_BYTES = 1_048_576


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    expected = sha256_of(source)
    shutil.copyfile(source, target)
    actual = sha256_of(target)
    copied_size = os.path.getsize(target)
    if copied_size != size:
        print(f"copy size mismatch: {copied_size} vs source {size} bytes",
              file=sys.stderr)
        return 1
    if actual != expected:
        print("copy failed sha256 check", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes, sha256 {actual})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
