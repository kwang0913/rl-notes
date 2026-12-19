#!/usr/bin/env python3
"""Check visible labels: link text label == label at target; plain 'Type X.Y' exists as a title."""
import re, sys
t = open(sys.argv[1]).read()
L = t.split('\n')
TYPES = 'Definition|Proposition|Theory|Example|Remark|Lemma|Corollary|Algorithm|Figure'
anchor_line = {}
for i, l in enumerate(L):
    for a in re.findall(r'<a id="([^"]+)"></a>', l):
        anchor_line[a] = i
titles = {}   # (type,label)
for i, l in enumerate(L):
    m = re.match(r'^\*\*(' + TYPES + r') ((?:E\d+|[A-C]|\d+)(?:\.\d+)+[a-z]?)\b', l)
    if m: titles[(m.group(1), m.group(2))] = i
heads = {}
for i, l in enumerate(L):
    m = re.match(r'^#{2,5} (?:Part |Extension |Appendix )?((?:[IVX]+|E\d+|[A-C]|\d+)(?:\.\d+)*)[. ]', l)
    if m: heads[i] = m.group(1)
tags = {}
for i, l in enumerate(L):
    for m in re.finditer(r'\\tag\{([^}]+)\}', l): tags.setdefault(i, []).append(m.group(1))

def target(i):
    j = i + 1; infig = False
    while j < len(L):
        s = L[j].strip()
        if s.startswith('<div class="figure'): infig = True; j += 1; continue
        if s == '' or s.startswith('<a id=') or s.startswith('<img') or s.startswith('<div class="theory') or s.startswith('<div class="algorithm') or s.startswith('<div style'):
            j += 1; continue
        if infig and s.startswith('```'):
            j += 1
            while j < len(L) and not L[j].strip().startswith('```'): j += 1
            j += 1; continue
        break
    return j
def ctx_section(i):
    for k in range(i, -1, -1):
        if k in heads: return heads[k]
    return None
bad = 0
for i, l in enumerate(L):
    for m in re.finditer(r'\[([^\]]*)\]\(#([^)]+)\)', l):
        txt, a = m.group(1), m.group(2)
        if a not in anchor_line or a.startswith('ref-') or a in ('example-a','example-b'): continue
        lab = re.search(r'\b(' + TYPES + r'|Eqs?\.|Sections?|Chapters?|Extensions?|Appendix|Part)?\s*\(?((?:[IVX]+|E\d+|[A-C]|\d+)(?:\.\d+)*[a-z]?)\)?\s*$', txt.strip())
        if not lab: continue
        word, num = lab.group(1), lab.group(2)
        j = target(anchor_line[a])
        tl = L[j] if j < len(L) else ''
        if word and word.startswith('Eq'):
            k = j
            while k < len(L) and k not in tags and k < j + 30: k += 1
            ok = num in tags.get(k, [])
        elif word in TYPES.split('|'):
            mm = re.match(r'^\*\*(' + TYPES + r') ([^ (.]+(?:\.[^ (]+)?)', tl)
            ok = bool(mm) and mm.group(1) == word and mm.group(2).rstrip('.') == num
        else:
            sec = heads.get(j) or ctx_section(j)
            ok = sec is not None and (sec == num or sec.startswith(num + '.') or num.startswith(sec + '.') )
        if not ok:
            bad += 1
            print(f'L{i+1}: [{txt}](#{a}) -> target L{j+1}: {tl[:70]!r}')
# plain-text labels
for i, l in enumerate(L):
    s = re.sub(r'\[[^\]]*\]\([^)]*\)', '', l)
    if l.startswith('```') : continue
    for m in re.finditer(r'\b(' + TYPES + r') ((?:E\d+|\d+)\.\d+[a-z]?)\b', s):
        if (m.group(1), m.group(2)) not in titles:
            bad += 1; print(f'L{i+1}: plain {m.group(0)!r} has no title')
print('mismatches:', bad)
