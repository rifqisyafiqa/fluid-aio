#!/usr/bin/env python3
"""Rakit teori-en.json dari terjemahan Inggris di i18n/teori-en/*.html.

Format file terjemahan:
  <details data-k="<data-cat>|<judul summary Indonesia>" ...>...</details>   satu topik / entri kamus
  <x-ui k="<teks Indonesia persis>">English HTML</x-ui>                         teks antarmuka
Pemakaian:  python3 i18n/build_teori_en.py [--extract DIR]
  --extract DIR  tulis unit Indonesia yang belum diterjemahkan ke DIR (per batch) untuk dikerjakan.
"""
import re, json, sys, os, glob, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'teori.html')
EN_DIR = os.path.join(ROOT, 'i18n', 'teori-en')
OUT = os.path.join(ROOT, 'teori-en.json')

def units(s):
    """(key, outerHTML) untuk setiap <details> di teori.html, urut dokumen."""
    out = []; cat = ''
    pos = 0
    for m in re.finditer(r'<div class="blk" data-cat="([^"]+)">|<div id="(ext)"|<details[^>]*>', s):
        if m.group(1) or m.group(2): cat = m.group(1) or m.group(2); continue
        end = s.index('</details>', m.end()) + len('</details>')
        if '<details' in s[m.end():end - 10]: raise SystemExit('nested details')
        t = re.search(r'<summary>(.*?)</summary>', s[m.start():end]).group(1)
        if '${' in t: continue
        out.append((cat + '|' + html.unescape(t), s[m.start():end]))
    return out

def load_en():
    d, ui = {}, {}
    for f in sorted(glob.glob(os.path.join(EN_DIR, '*.html'))):
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'<details data-k="([^"]+)"(.*?)</details>', t, re.S):
            k = html.unescape(m.group(1))
            if k in d: raise SystemExit(f'duplikat {k} di {f}')
            d[k] = '<details' + m.group(2) + '</details>'
        for m in re.finditer(r'<x-ui k="([^"]+)">(.*?)</x-ui>', t, re.S):
            ui[html.unescape(m.group(1))] = m.group(2).strip()
    return d, ui

def main():
    s = open(SRC, encoding='utf-8').read()
    U = units(s); keys = {k for k, _ in U}
    d, ui = load_en()
    bad = [k for k in d if k not in keys]
    if bad: raise SystemExit('kunci tidak ada di teori.html: ' + '; '.join(bad[:10]))
    for k, h in d.items():
        src = dict(U)[k]
        if ('more-btn' in src) != ('more-btn' in h): raise SystemExit('more-btn beda: ' + k)
        if h.count('<details') != 1: raise SystemExit('details ganda: ' + k)
    if '--extract' in sys.argv:
        od = sys.argv[sys.argv.index('--extract') + 1]; os.makedirs(od, exist_ok=True)
        todo = [(k, h) for k, h in U if k not in d]; b, n, cur = 0, 0, []
        def flush():
            nonlocal b, cur, n
            if cur:
                open(os.path.join(od, f'b{b:03d}.html'), 'w', encoding='utf-8').write('\n'.join(cur)); b += 1; cur = []; n = 0
        for k, h in todo:
            cur.append(f'<!-- KEY {k} -->\n{h}'); n += len(h)
            if n > 14000: flush()
        flush(); print(f'{len(todo)} unit belum diterjemahkan, {b} batch di {od}')
    json.dump({'d': d, 'ui': ui, 'total': len(U)}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f'teori-en.json: {len(d)}/{len(U)} unit, {len(ui)} teks UI')

main()
