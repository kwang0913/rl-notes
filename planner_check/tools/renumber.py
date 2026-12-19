#!/usr/bin/env python3
"""Renumber headings, numbered items, equation tags and figures by position, and rewrite references.

usage: renumber.py IN.md OUT.md [--report REPORT.txt]

Model
- Containers: Parts (## Part ...), chapters (### N. ...), extensions (### Extension X. ...),
  appendices (### Appendix X. ...), sections (#### a.b ...) and subsections (##### a.b.c ...).
- Old labels are what the headings and item titles say now; new labels are assigned by order of appearance.
  Placeholder labels (EOFF, ERLVR, 3.4, 2.5a, NEW) are fine: they get new labels too.
- Items with a shared counter: Definition, Proposition, Theory, Example, Remark, Lemma, Corollary.
  Separate counters: Algorithm, Figure, equation \tag.
- Appendix items (labels starting with A., B., C.) are not renumbered.
- References are rewritten (a) inside link text, using the target anchor; (b) in plain text, via old→new maps.
  Code fences (mermaid) and <a id> lines are left untouched.
"""
import re, sys
from collections import OrderedDict

ITEM_SHARED = ['Definition', 'Proposition', 'Theory', 'Example', 'Remark', 'Lemma', 'Corollary']
ITEM_TYPES = ITEM_SHARED + ['Algorithm', 'Figure']
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']
LBL = r'(?:E\d+|EOFF|ERLVR|[A-C]|\d+)(?:\.\d+[a-z]?)*'   # e.g. 3, 3.4, E2.3, EOFF.1, 2.5a, B.4

def main(inp, outp, report=None):
    text = open(inp, encoding='utf-8').read()
    lines = text.split('\n')
    rep = []

    # ---------- pass 0: mark code fences ----------
    in_code = [False] * len(lines)
    fence = False
    for i, l in enumerate(lines):
        if l.startswith('```'):
            in_code[i] = True
            fence = not fence
            continue
        in_code[i] = fence

    # ---------- pass 1: headings ----------
    head_re = {
        'part': re.compile(r'^## Part ([IVX]+)\. '),
        'chapter': re.compile(r'^### (\d+)\. '),
        'extension': re.compile(r'^### Extension (E\d+|EOFF|ERLVR)\. '),
        'appendix': re.compile(r'^### Appendix ([A-Z])\. '),
        'section': re.compile(r'^#### ((?:E\d+|EOFF|ERLVR|[A-C]|\d+)\.\d+[a-z]?) '),
        'subsection': re.compile(r'^##### ((?:E\d+|EOFF|ERLVR|\d+)\.\d+\.\d+[a-z]?) '),
    }
    heads = []  # (line, kind, old, new)
    part_n = chap_n = ext_n = 0
    app_n = -1
    cur_top = None; sec_n = sub_n = 0; cur_sec_new = None
    for i, l in enumerate(lines):
        if in_code[i]:
            continue
        for kind, rx in head_re.items():
            m = rx.match(l)
            if not m:
                continue
            old = m.group(1)
            if kind == 'part':
                part_n += 1; new = ROMAN[part_n - 1]
            elif kind == 'chapter':
                chap_n += 1; new = str(chap_n); cur_top = new; sec_n = 0
            elif kind == 'extension':
                ext_n += 1; new = f'E{ext_n}'; cur_top = new; sec_n = 0
            elif kind == 'appendix':
                app_n += 1; new = chr(ord('A') + app_n); cur_top = new; sec_n = 0
            elif kind == 'section':
                sec_n += 1; sub_n = 0
                new = f'{cur_top}.{sec_n}'; cur_sec_new = new
            else:
                sub_n += 1; new = f'{cur_sec_new}.{sub_n}'
            heads.append((i, kind, old, new))
            break
    if any(l.startswith('## ') and not l.startswith('## Part') for l in []):
        pass
    head_map = {}   # (kind-group, old) -> new
    def hg(kind):
        return 'top' if kind in ('chapter', 'extension', 'appendix') else kind
    for i, kind, old, new in heads:
        key = (hg(kind), old)
        if key in head_map and head_map[key] != new:
            rep.append(f'WARN duplicate old heading label {key}: {head_map[key]} vs {new}')
        head_map[key] = new

    # container at each line: (top_new, top_old, sec_new, sec_old, kind_of_top)
    ctx = [None] * len(lines)
    top = (None, None, None); sec = (None, None); sub = (None, None)
    hi = 0
    head_at = {h[0]: h for h in heads}
    for i in range(len(lines)):
        if i in head_at:
            _, kind, old, new = head_at[i]
            if kind == 'part':
                top = (None, None, None); sec = (None, None); sub = (None, None)
            elif kind in ('chapter', 'extension', 'appendix'):
                top = (new, old, kind); sec = (None, None); sub = (None, None)
            elif kind == 'section':
                sec = (new, old); sub = (None, None)
            else:
                sub = (new, old)
        elif lines[i].startswith('## ') and not in_code[i]:
            top = (None, None, None); sec = (None, None); sub = (None, None)
        ctx[i] = (top, sec, sub)

    # anchors -> line index of their target
    anchor_line = {}
    for i, l in enumerate(lines):
        for a in re.findall(r'<a id="([^"]+)"></a>', l):
            anchor_line[a] = i

    def next_content(i):
        j = i + 1
        in_fig = False
        while j < len(lines):
            s = lines[j].strip()
            if s.startswith('<div class="figure'):
                in_fig = True; j += 1; continue
            if s == '' or re.fullmatch(r'(<a id="[^"]+"></a>\s*)+', s) or s.startswith('<img ') \
               or s in ('<div class="theory">', '<div class="algorithm">', '<div class="algorithm long">'):
                j += 1; continue
            if in_fig and s.startswith('```'):
                # skip a fenced diagram inside a figure block; the caption follows it
                j += 1
                while j < len(lines) and not lines[j].strip().startswith('```'):
                    j += 1
                j += 1; continue
            break
        return j

    # ---------- pass 2: items and equation tags ----------
    item_title = re.compile(r'^\*\*(' + '|'.join(ITEM_TYPES) + r') ((?:E\d+|EOFF|ERLVR|\d+)\.\d+[a-z]?)\b')
    counters = {}
    item_map = {}       # (type, old) -> new ; shared types use type-insensitive key too
    shared_map = {}     # old -> new for shared counter (any shared type)
    item_line = {}      # line -> (type, old, new)
    tag_map = {}        # old tag -> new
    tag_line = {}       # line -> new tag
    new_tags = []
    for i, l in enumerate(lines):
        if in_code[i]:
            continue
        top_new = ctx[i][0][0]
        top_kind = ctx[i][0][2]
        m = item_title.match(l)
        if m and top_new and top_kind in ('chapter', 'extension'):
            typ, old = m.group(1), m.group(2)
            cname = 'shared' if typ in ITEM_SHARED else typ
            k = (top_new, cname)
            prev = shared_map.get(old) if cname == 'shared' else item_map.get((typ, old))
            if prev is not None:
                item_line[i] = (typ, old, prev)
                continue
            counters[k] = counters.get(k, 0) + 1
            new = f'{top_new}.{counters[k]}'
            item_line[i] = (typ, old, new)
            if cname == 'shared':
                if old in shared_map and shared_map[old] != new:
                    rep.append(f'WARN duplicate shared label {old}')
                shared_map[old] = new
            else:
                if (typ, old) in item_map and item_map[(typ, old)] != new:
                    rep.append(f'WARN duplicate {typ} label {old}')
                item_map[(typ, old)] = new
        for tm in re.finditer(r'\\tag\{([^}]*)\}', l):
            old = tm.group(1)
            if top_new and top_kind in ('chapter', 'extension'):
                k = (top_new, 'eq')
                counters[k] = counters.get(k, 0) + 1
                new = f'{top_new}.{counters[k]}'
                if old != 'NEW':
                    if old in tag_map and tag_map[old] != new:
                        rep.append(f'WARN duplicate tag {old}')
                    tag_map[old] = new
                tag_line.setdefault(i, []).append((old, new))

    def item_new(typ, old):
        if typ in ITEM_SHARED:
            return shared_map.get(old)
        return item_map.get((typ, old))

    # anchor -> descriptor
    def anchor_info(a):
        if a not in anchor_line:
            return None
        i = anchor_line[a]
        j = next_content(i)
        info = {'ctx': ctx[min(j, len(lines) - 1)], 'head': None, 'item': None, 'tags': None}
        if j in head_at:
            info['head'] = head_at[j]
            info['ctx'] = ctx[j]
        if j in item_line:
            info['item'] = item_line[j]
        # equation: anchor before \[ ... \tag
        if j < len(lines) and lines[j].strip().startswith('\\['):
            k = j
            while k < len(lines) and k not in tag_line and not lines[k].strip().startswith('\\]'):
                k += 1
            if k in tag_line:
                info['tags'] = tag_line[k]
            elif k < len(lines) and k in tag_line:
                info['tags'] = tag_line[k]
        return info

    # ---------- pass 3: rewrite ----------
    out = []
    link_re = re.compile(r'\[([^\]]*)\]\(#([^)\s]+)\)')
    tok_re = re.compile(LBL)

    def relabel_link_text(txt, a):
        info = anchor_info(a)
        if info is None:
            rep.append(f'UNRESOLVED link #{a} text={txt!r}')
            return txt
        (tnew, told, tkind), (snew, sold), (bnew, bold) = info['ctx']
        cands = {}
        if told and tnew: cands[told] = tnew
        if sold and snew: cands[sold] = snew
        if bold and bnew: cands[bold] = bnew
        if info['head']:
            _, kind, old, new = info['head']
            if kind == 'part':
                cands[old] = new
        if info['item']:
            typ, old, new = info['item']; cands[old] = new
        if info['tags']:
            for old, new in info['tags']:
                cands[old] = new
        def sub(m):
            t = m.group(0)
            # skip roman part labels handled separately; skip pure years etc.
            return cands.get(t, t)
        # handle Part roman numerals
        if info['head'] and info['head'][1] == 'part':
            _, _, old, new = info['head']
            return re.sub(r'\b' + old + r'\b', new, txt)
        # item-typed link text ("Theory 4.2") pointing at a non-item anchor: map through the item tables
        im = re.fullmatch(r'(' + '|'.join(ITEM_TYPES) + r')(s?) ((?:E\d+|EOFF|ERLVR|\d+)\.\d+[a-z]?)', txt.strip())
        if im and not info['item']:
            nn = item_new(im.group(1), im.group(3))
            if nn:
                if nn != im.group(3):
                    rep.append(f'item-link #{a}: {txt!r} -> {nn}')
                return f'{im.group(1)}{im.group(2)} {nn}'
        # new equation tags cited as "Eq. (NEW)"
        if 'NEW' in txt and info['tags']:
            txt = txt.replace('NEW', info['tags'][0][1])
        # "Section X" / "Chapter X" pointing at a non-heading anchor: use the containing section/chapter
        if not info['head']:
            hm2 = re.fullmatch(r'((?:Sections?|Chapters?|Appendix)\s+)(' + LBL + r')', txt.strip())
            if hm2 and hm2.group(2) not in cands:
                w = hm2.group(1)
                newl = tnew if w.startswith('Chapter') else (bnew or snew or tnew)
                if newl:
                    rep.append(f'container-link #{a}: {txt!r} -> {newl}')
                    if w.startswith('Section') and re.match(r'[A-C]\.', newl):
                        w = 'Appendix '
                    return w + newl
        # alias anchor on a heading: "[Section 9.1](#sec-9-1)" where sec-9-1 now sits on heading 3.4
        if info['head'] and info['head'][1] != 'part':
            hm = re.fullmatch(r'((?:Sections?|Chapters?|Extensions?|Appendix)\s+)?(' + LBL + r')', txt.strip())
            if hm and hm.group(2) not in cands:
                _, kind, old, new = info['head']
                rep.append(f'alias-link #{a}: {txt!r} -> {new}')
                word = hm.group(1) or ''
                if word.startswith('Section') and re.match(r'[A-C]\.', new):
                    word = 'Appendix '
                return word + new
        return tok_re.sub(sub, txt)

    type_alt = '|'.join(ITEM_TYPES)
    ILBL = r'(?:E\d+|EOFF|ERLVR|[A-C]|\d+)\.\d+[a-z]?(?:\.\d+)?'
    TAIL = r'((?:\s*(?:–|,|and|or|to)\s*(?:' + ILBL + r'))*)'
    HTAIL = r'((?:\s*(?:–|,|and|or|to)\s*(?:' + LBL + r'))*)'
    plain_item = re.compile(r'\b(' + type_alt + r')(s?) (' + ILBL + r')\b' + TAIL)
    plain_eq = re.compile(r'\b(Eqs?\.) \((' + LBL + r')\)((?:\s*(?:–|,|and|or)\s*\((?:' + LBL + r')\))*)')
    plain_head = re.compile(r'\b(Sections?|Chapters?|Extensions?|Appendix|Appendices|Part) (' + LBL + r'|[IVX]+)\b' + HTAIL)

    def plain_sub(seg, lineno):
        def map_item(typ, old):
            new = item_new(typ, old)
            if new is None:
                if not re.match(r'[A-C]\.', old):
                    rep.append(f'L{lineno+1} UNMAPPED item {typ} {old!r}')
                return old
            if new != old:
                rep.append(f'L{lineno+1} item {typ} {old} -> {new}')
            return new
        def map_head(word, old):
            if word == 'Part':
                if not re.fullmatch(r'[IVX]+', old):
                    return old
                new = head_map.get(('part', old))
            elif word.startswith('Chapter'):
                new = head_map.get(('top', old))
            else:
                new = head_map.get(('top', old)) or head_map.get(('section', old)) or head_map.get(('subsection', old))
            if new is None:
                if re.fullmatch(r'[A-C]\.\d+(?:\.\d+)?', old):
                    return old
                rep.append(f'L{lineno+1} UNMAPPED head {word} {old!r}')
                return old
            if new != old:
                rep.append(f'L{lineno+1} head {word} {old} -> {new}')
            return new
        def f_item(m):
            typ, s_, old, tail = m.group(1), m.group(2), m.group(3), m.group(4) or ''
            tail = re.sub(ILBL, lambda t: map_item(typ, t.group(0)), tail)
            return f'{typ}{s_} {map_item(typ, old)}{tail}'
        def map_tag(old):
            new = tag_map.get(old)
            if new is None:
                rep.append(f'L{lineno+1} UNMAPPED eq {old!r}')
                return old
            if new != old:
                rep.append(f'L{lineno+1} eq {old} -> {new}')
            return new
        def f_eq(m):
            tail = re.sub(r'\((' + LBL + r')\)', lambda t: '(' + map_tag(t.group(1)) + ')', m.group(3) or '')
            return f'{m.group(1)} ({map_tag(m.group(2))}){tail}'
        def f_head(m):
            word, old, tail = m.group(1), m.group(2), m.group(3) or ''
            tail = re.sub(LBL, lambda t: map_head(word, t.group(0)), tail)
            return f'{word} {map_head(word, old)}{tail}'
        seg = plain_item.sub(f_item, seg)
        seg = plain_eq.sub(f_eq, seg)
        seg = plain_head.sub(f_head, seg)
        return seg

    for i, l in enumerate(lines):
        if in_code[i] or re.fullmatch(r'\s*(<a id="[^"]+"></a>\s*)+', l):
            out.append(l); continue
        # headings: replace own label
        if i in head_at:
            _, kind, old, new = head_at[i]
            if kind == 'part':
                l = l.replace(f'## Part {old}.', f'## Part {new}.', 1)
            elif kind == 'chapter':
                l = l.replace(f'### {old}.', f'### {new}.', 1)
            elif kind == 'extension':
                l = l.replace(f'### Extension {old}.', f'### Extension {new}.', 1)
            elif kind == 'appendix':
                l = l.replace(f'### Appendix {old}.', f'### Appendix {new}.', 1)
            else:
                l = re.sub(r'^(#+) ' + re.escape(old) + ' ', lambda m: f'{m.group(1)} {new} ', l, count=1)
            if old != new:
                rep.append(f'L{i+1} heading {old} -> {new}')
            out.append(l); continue
        # item title own label
        if i in item_line:
            typ, old, new = item_line[i]
            l = l.replace(f'**{typ} {old}', f'**{typ} {new}', 1)
            prefix_len = len(f'**{typ} {new}')
            head, rest = l[:prefix_len], l[prefix_len:]
        else:
            head, rest = '', l
        # tags
        if i in tag_line:
            it = iter(tag_line[i])
            rest = re.sub(r'\\tag\{([^}]*)\}', lambda m: '\\tag{' + next(it)[1] + '}', rest)
        # split into link / non-link segments
        pieces = []
        pos = 0
        for m in link_re.finditer(rest):
            pieces.append(plain_sub(rest[pos:m.start()], i))
            pieces.append('[' + relabel_link_text(m.group(1), m.group(2)) + '](#' + m.group(2) + ')')
            pos = m.end()
        pieces.append(plain_sub(rest[pos:], i))
        out.append(head + ''.join(pieces))
    res = '\n'.join(out)
    open(outp, 'w', encoding='utf-8').write(res)
    if report:
        open(report, 'w').write('\n'.join(rep) + '\n')
    nchg = sum(1 for r in rep if '->' in r)
    print(f'headings={len(heads)} items={len(item_line)} tags={sum(len(v) for v in tag_line.values())} '
          f'changes={nchg} warnings={sum(1 for r in rep if r.startswith("WARN"))} '
          f'unmapped={sum(1 for r in rep if "UNMAPPED" in r or "UNRESOLVED" in r)}')

if __name__ == '__main__':
    a = sys.argv[1:]
    rpt = None
    if '--report' in a:
        k = a.index('--report'); rpt = a[k + 1]; a = a[:k] + a[k + 2:]
    main(a[0], a[1], rpt)
