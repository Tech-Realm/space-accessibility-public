#!/usr/bin/env python3
import sys, os, re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.f = []; s.lang = s.title = False; s.h = 0; s.ids = {}; s.labels = set(); s.inputs = []; s.open = []; s.in_title = False; s.title_txt = ""
    def handle_starttag(s, t, a):
        a = dict(a)
        if "id" in a:
            if a["id"] in s.ids: s.f.append("4.1.1 duplicate id '%s'" % a["id"])
            s.ids[a["id"]] = 1
        if t == "html" and a.get("lang"): s.lang = True
        if t == "title": s.in_title = True
        if t == "img":
            if "alt" not in a: s.f.append("1.1.1 img without alt: %s" % a.get("src"))
            elif re.search(r"\.(png|jpe?g|gif|svg|webp)$", a["alt"] or "", re.I) or re.match(r"(?i)img[_-]?\d+", a["alt"] or ""): s.f.append("1.1.1 alt is a filename: %s" % a["alt"])
        if re.fullmatch(r"h[1-6]", t):
            lv = int(t[1])
            if s.h and lv > s.h + 1: s.f.append("1.3.1 heading skips h%d -> h%d" % (s.h, lv))
            s.h = lv
        if t == "label" and a.get("for"): s.labels.add(a["for"])
        if t in ("input", "select", "textarea") and a.get("type") not in ("hidden", "submit", "button", "image"):
            s.inputs.append((a.get("id"), a.get("aria-label") or a.get("aria-labelledby") or a.get("title"), a.get("name")))
        if t in ("a", "button"): s.open.append([t, a, ""])
    def handle_endtag(s, t):
        if t == "title": s.in_title = False
        if t in ("a", "button") and s.open and s.open[-1][0] == t:
            tag, a, txt = s.open.pop()
            if not txt.strip() and not a.get("aria-label") and not a.get("title"): s.f.append(("2.4.4 empty link: %s" % a.get("href")) if tag == "a" else "4.1.2 button without accessible name")
    def handle_data(s, d):
        if s.in_title: s.title_txt += d
        for o in s.open: o[2] += d
def check(path):
    p = P(); p.feed(open(path, errors="replace").read())
    if not p.lang: p.f.insert(0, "3.1.1 <html> has no lang")
    if not p.title_txt.strip(): p.f.insert(1, "2.4.2 page has no <title>")
    for i, lab, name in p.inputs:
        if not lab and (not i or i not in p.labels): p.f.append("1.3.1/4.1.2 form field without label: %s" % (i or name))
    return p.f
files = []
for x in sys.argv[1:]:
    files += [os.path.join(d, f) for d, _, fs in os.walk(x) for f in fs if f.endswith(".html")] if os.path.isdir(x) else [x]
total = 0
for f in sorted(files):
    fs = check(f); total += len(fs)
    for m in fs: print("%s: %s" % (os.path.basename(f), m))
print("failures=%d files=%d" % (total, len(files)))
sys.exit(1 if total else 0)
