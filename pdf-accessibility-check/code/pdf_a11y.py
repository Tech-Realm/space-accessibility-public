#!/usr/bin/env python3
import re, sys, zlib, subprocess, shutil
raw = open(sys.argv[1], "rb").read(); text = raw
for m in re.finditer(rb"/FlateDecode.*?stream\r?\n(.*?)endstream", raw, re.S):
    try: text += zlib.decompress(m.group(1))
    except zlib.error: pass
s = text.decode("latin-1")
res = {"tagged": bool(re.search(r"/MarkInfo\s*<<[^>]*/Marked\s+true", s)) and "/StructTreeRoot" in s,
       "language": bool(re.search(r"/Lang\s*\(([a-zA-Z]{2,3}(-[A-Za-z0-9]+)?)\)", s)),
       "title": bool(re.search(r"/Title\s*\((?!\))", s)) and bool(re.search(r"/DisplayDocTitle\s+true", s)),
       "tab_order": "/Tabs /S" in s or "/Tabs/S" in s}
if shutil.which("pdftotext"):
    out = subprocess.run(["pdftotext", "-l", "3", sys.argv[1], "-"], capture_output=True, text=True).stdout
    res["has_text"] = len(out.strip()) > 0
fails = [k for k, v in res.items() if not v]
for k, v in res.items(): print("%-10s %s" % (k, "pass" if v else "FAIL"))
print("RESULT", "PASS" if not fails else "FAIL (%d)" % len(fails))
sys.exit(1 if fails else 0)
