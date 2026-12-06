#!/usr/bin/env python3
import re, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument("srt"); ap.add_argument("--cps", type=float, default=17); ap.add_argument("--line", type=int, default=42); a = ap.parse_args()
def t(s):
    h, m, rest = s.split(":"); sec, ms = rest.replace(".", ",").split(","); return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000
cues = []
for blk in re.split(r"\n\s*\n", open(a.srt, encoding="utf-8-sig").read().strip()):
    L = blk.strip().splitlines()
    if len(L) < 2: continue
    m = re.match(r"(\S+)\s*-->\s*(\S+)", L[1])
    if not m: print("cue %s: bad timing line" % L[0]); continue
    cues.append((L[0], t(m.group(1)), t(m.group(2)), [re.sub(r"<[^>]+>", "", x) for x in L[2:]]))
n = 0
for i, (idx, s, e, lines) in enumerate(cues):
    p = []; d = e - s; chars = len(" ".join(lines))
    if i and s < cues[i - 1][2]: p.append("overlaps previous by %.2fs" % (cues[i - 1][2] - s))
    if d < 1: p.append("too short %.2fs" % d)
    if d > 7: p.append("too long %.2fs" % d)
    if len(lines) > 2: p.append("%d lines" % len(lines))
    for x in lines:
        if len(x) > a.line: p.append("line %d chars" % len(x))
    if d > 0 and chars / d > a.cps: p.append("reading speed %.1f cps" % (chars / d))
    if p: n += 1; print("cue %s: %s" % (idx, "; ".join(p)))
print("cues=%d with_problems=%d" % (len(cues), n))
