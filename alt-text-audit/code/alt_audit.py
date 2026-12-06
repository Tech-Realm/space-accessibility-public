#!/usr/bin/env python3
import os, re, sys, csv, html, collections
rows = []
for d, _, fs in os.walk(sys.argv[1]):
    for f in sorted(fs):
        p = os.path.join(d, f); t = open(p, errors="replace").read()
        if f.endswith(".md"):
            rows += [(f, m.group(2), m.group(1)) for m in re.finditer(r"!\[([^\]]*)\]\(([^)\s]+)", t)]
        if f.endswith((".html", ".md")):
            for m in re.finditer(r"<img\b[^>]*>", t, re.I):
                tag = m.group(0); src = re.search(r'src="([^"]*)"', tag); alt = re.search(r'alt="([^"]*)"', tag)
                rows.append((f, src.group(1) if src else "", html.unescape(alt.group(1)) if alt else None))
by_alt = collections.defaultdict(set)
for _, s, a in rows:
    if a: by_alt[a.lower()].add(s)
w = csv.writer(sys.stdout, lineterminator="\n"); w.writerow(["file", "src", "alt", "verdict"]); bad = 0
for f, s, a in rows:
    if a is None: v = "missing"
    elif a == "": v = "ok (decorative)"
    elif re.search(r"\.(png|jpe?g|gif|svg|webp)$", a, re.I) or re.fullmatch(r"(?i)(img|dsc|image)[_-]?\d+", a): v = "filename"
    elif re.match(r"(?i)(image|picture|photo|graphic) of\b", a): v = "redundant prefix"
    elif len(a) > 150: v = "too long"
    elif len(by_alt[a.lower()]) > 1: v = "duplicate for different images"
    else: v = "ok"
    bad += not v.startswith("ok"); w.writerow([f, s, a if a is not None else "", v])
print("images=%d flagged=%d" % (len(rows), bad))
