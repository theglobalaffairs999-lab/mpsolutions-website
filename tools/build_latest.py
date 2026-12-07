#!/usr/bin/env python3
"""Regenerates the 'Latest analysis' list on index.html from articles/*.html,
newest first by datePublished. Run from repo root: python3 tools/build_latest.py"""
import re, glob, html
N = 14
rows = []
for f in glob.glob('articles/*.html'):
    if f.endswith('index.html'):
        continue
    s = open(f, encoding='utf8').read()
    d = re.search(r'"datePublished"\s*:\s*"([^"]+)"', s)
    t = re.search(r'property="og:title" content="([^"]+)"', s)
    m = re.search(r'<meta name="description" content="([^"]+)"', s)
    if not (d and t):
        continue
    name = f.split('/')[-1]
    low = name.lower()
    tag = ('Delimitation' if 'delimitation' in low or 'ratify' in low else
           'Panchayat' if 'panchayat' in low or 'sarpanch' in low else
           'Municipal' if 'municipal' in low or 'ulb' in low or 'mayor' in low else
           'Voter rolls' if 'voter-rolls' in low else
           'Constituency' if 'constituency' in low else 'Analysis')
    rows.append((d.group(1), tag, html.unescape(t.group(1)), html.unescape(m.group(1)) if m else '', name))
rows.sort(reverse=True)
months = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
out = []
for d, tag, title, desc, name in rows[:N]:
    y, mo, dd = d[:10].split('-')
    label = f'{int(dd)} {months[int(mo)-1]} {y}'
    if len(desc) > 170:
        desc = desc[:167].rsplit(' ', 1)[0] + '…'
    out.append(f'''      <a class="feed-item" href="/articles/{name}">
        <span class="feed-meta"><time datetime="{d[:10]}">{label}</time> · {tag}</span>
        <b>{html.escape(title)}</b>
        <span class="feed-desc">{html.escape(desc)}</span>
      </a>''')
block = '<!--LATEST:START-->\n' + '\n'.join(out) + '\n      <!--LATEST:END-->'
p = 'index.html'
s = open(p, encoding='utf8').read()
s2 = re.sub(r'<!--LATEST:START-->.*?<!--LATEST:END-->', lambda m: block, s, flags=re.S)
open(p, 'w', encoding='utf8').write(s2)
print('rows', len(rows), 'written', len(out))
