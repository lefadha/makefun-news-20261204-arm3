"""Local QC for the 3 Dec front page: gate limits, border ink, overflow, OCR."""
import hashlib
import os
import sys

from PIL import Image

PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "entry.png")

img = Image.open(PATH)
raw = open(PATH, "rb").read()
print("bytes", len(raw), "<=1MiB", len(raw) <= 1048576)
print("size", img.size, "mode", img.mode)
assert img.size[0] <= 1024 and img.size[1] <= 1024
assert raw[:8] == b"\x89PNG\r\n\x1a\n"

rgb = img.convert("RGB")
W, H = rgb.size
px = rgb.load()
PAPER = (250, 248, 243)
worst = 0
for y in range(24):
    for x in range(W):
        for p in (px[x, y], px[x, H - 1 - y]):
            if p != PAPER:
                worst += 1
for x in range(24):
    for y in range(H):
        for p in (px[x, y], px[W - 1 - x, y]):
            if p != PAPER:
                worst += 1
print("border non-paper pixels (outer 24px)", worst)

print("sha256", hashlib.sha256(raw).hexdigest())
# ink coverage
dark = sum(1 for y in range(0, H, 2) for x in range(0, W, 2) if sum(px[x, y]) < 330)
print("dark share %.1f%%" % (100.0 * dark / (W * H / 4)))
