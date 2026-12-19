#!/usr/bin/env python3
"""usage: fullcheck.py NOTES.md [EARLIER.md]
Whole-document checks: duplicate anchors, broken links, every original anchor kept, equation/ref usage."""
import re, sys
t = open(sys.argv[1]).read()
import os
# optional second argument: an earlier version whose anchors must all survive
orig = open(sys.argv[2]).read() if len(sys.argv) > 2 and os.path.exists(sys.argv[2]) else ''
ids = re.findall(r'<a id="([^"]+)"></a>', t)
dups = sorted({i for i in ids if ids.count(i) > 1})
links = re.findall(r'\]\(#([^)\s]+)\)', t)
broken = sorted(set(l for l in links if l not in set(ids)))
lost = sorted(set(re.findall(r'<a id="([^"]+)"></a>', orig)) - set(ids))
refs = set(i for i in ids if i.startswith('ref-'))
cited = set(l for l in links if l.startswith('ref-'))
eqs = [i for i in ids if i.startswith('eq-')]
uncited_eq = [e for e in eqs if e not in set(links)]
print(f'anchors={len(ids)} links={len(links)} dup={dups} broken={broken}')
print(f'lost original anchors={lost}')
print(f'refs={len(refs)} uncited refs={sorted(refs-cited)}')
print(f'equation anchors={len(eqs)} unreferenced={uncited_eq}')
print('leftover placeholders:', re.findall(r'<!-- FIG:F\d+ -->|\\tag\{NEW\}|EOFF|ERLVR|Figure 900\.\d+', t)[:20])
