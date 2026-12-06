#!/usr/bin/env python3
import sys
def lum(h):
    h = h.lstrip("#"); h = "".join(c * 2 for c in h) if len(h) == 3 else h
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + 0.05) / (y + 0.05)
def suggest(fg, bg, target=4.5):
    h = fg.lstrip("#"); h = "".join(c * 2 for c in h) if len(h) == 3 else h
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]; dark = lum(bg) > 0.5
    for step in range(256):
        c = [max(0, v - step) if dark else min(255, v + step) for v in rgb]; hx = "#%02x%02x%02x" % tuple(c)
        if ratio(hx, bg) >= target: return hx
for line in open(sys.argv[1]):
    if not line.strip() or line.startswith("//"): continue  # // comments (hex colours start with #)
    fg, bg = line.split()[:2]; r = ratio(fg, bg)
    res = "AA-normal %s AA-large %s AAA-normal %s" % tuple("pass" if r >= t else "FAIL" for t in (4.5, 3, 7))
    print("%s on %s ratio=%.2f %s%s" % (fg, bg, r, res, "" if r >= 4.5 else " suggest " + suggest(fg, bg)))
