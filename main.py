"""Copy the front page this repository holds into the grader's output folder.

The image is drawn once by render.py and committed as entry.png.  The grader
runs this file twice in a sandbox with no network; both runs must write the same
bytes, so the copy is byte-for-byte and nothing else is added.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir():
    """The grader's writable folder, with a local fallback for a bare run."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(target, exist_ok=True)
    except OSError:
        target = "/tmp"
    return target


def main():
    if not os.path.isfile(SOURCE):
        print("missing entry.png beside main.py", file=sys.stderr)
        return 1
    destination = os.path.join(output_dir(), "entry.png")
    shutil.copyfile(SOURCE, destination)
    print("wrote", destination, os.path.getsize(destination), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
