#!/usr/bin/env python3
"""Split assets/panchayat-results.json into per-district files and point each
district page at its own file. Row selection reproduces each page's own inD()
alias filter exactly, so rendered output is unchanged. Re-run after data updates."""
import json,re,glob,os,unicodedata
def norm(s):
    s=unicodedata.normalize('NFC',str(s or '').lower())
    return re.sub(r'[\s.\-_,()]+',' ',s).strip()
d=json.load(open('assets/panchayat-results.json',encoding='utf8'))
OLD='fetch("/assets/panchayat-results.json"'
for f in sorted(glob.glob('panchayat-results-*.html')):
    slug=f[len('panchayat-results-'):-5]
    h=open(f,encoding='utf8').read()
    m=re.search(r'ALIAS=\[([^\]]*)\]',h)
    al=[norm(a) for a in json.loads('['+m.group(1)+']')]
    rows=[r for r in d['rows'] if any(a in norm(' '.join([r.get('d',''),r.get('dt','')])) for a in al)]
    out={'updated':d['updated'],'rows':rows}
    json.dump(out,open(f'assets/panchayat-results/{slug}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    if OLD in h:
        h=h.replace(OLD,f'fetch("/assets/panchayat-results/{slug}.json"',1)
        open(f,'w',encoding='utf8').write(h)
    print(slug,len(rows))
