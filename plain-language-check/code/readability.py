#!/usr/bin/env python3
import re, sys
t = open(sys.argv[1]).read()
t = re.sub(r"```.*?```", " ", t, flags=re.S); t = re.sub(r"https?://\S+|[#*_>`\[\]()]", " ", t)
sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n{2,}", t) if re.search(r"[A-Za-z]", s)]
words = re.findall(r"[A-Za-z']+", t)
def syl(w):
    w = w.lower().strip("'"); g = re.findall(r"[aeiouy]+", w); n = len(g)
    if w.endswith("e") and n > 1 and not w.endswith(("le", "ee")): n -= 1
    return max(1, n)
S = sum(syl(w) for w in words); W = len(words); N = max(1, len(sents))
fre = 206.835 - 1.015 * W / N - 84.6 * S / W; fk = 0.39 * W / N + 11.8 * S / W - 15.59
print("words=%d sentences=%d avg_sentence=%.1f reading_ease=%.0f grade=%.1f" % (W, N, W / N, fre, fk))
for s in sents:
    n = len(re.findall(r"[A-Za-z']+", s))
    if n > 25: print("LONG (%d words): %s..." % (n, s[:80]))
