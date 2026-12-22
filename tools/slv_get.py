#!/usr/bin/env python3
"""slv_get.py <list> <width> <outdir>: State Library Victoria IIIF → <outdir>/<IE>.jpg at the given width (first canvas). Logs w×h of the full image."""
import json, sys, os, time, urllib.request
H = {'User-Agent': 'Mozilla/5.0 (documentary research)'}
lst, W, out = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(out, exist_ok=True)
def get(u, n=4):
    for a in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=120).read()
        except Exception as e: err = e; time.sleep(5)
    raise err
for ln in open(lst, encoding='utf-8'):
    ie = ln.split()[0] if ln.strip() else None
    if not ie or os.path.exists(f'{out}/{ie}.jpg'): continue
    try:
        m = json.loads(get(f'https://rosetta.slv.vic.gov.au/delivery/iiif/presentation/2.1/{ie}/manifest'))
        cv = m['sequences'][0]['canvases'][0]; svc = cv['images'][0]['resource']['service']['@id']
        open(f'{out}/{ie}.jpg', 'wb').write(get(f'{svc}/full/{W},/0/default.jpg'))
        print(ie, cv.get('width'), cv.get('height'), m.get('attribution', '')[:40], flush=True)
    except Exception as e: print(ie, 'FAIL', e, flush=True)
