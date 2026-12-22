"""Thumbnails A/B/C for Works Town Ep. 5 (Whyalla) in the locked style (wt_style.py; fonts from klaude/workstown-title/fonts), per the thumbnail plan.
A: IT WON'T / RESTART. over No. 2 Blast Furnace, Whyalla (photo Kaarenmax19, 2007, CC BY-SA 4.0), sky pulled down to ink, no smoke; tag 1965.
B: ONE DEAL / BUILT IT. over iron pouring at the Whyalla blast furnace, workers at the hearth (SA State Government Photographer, CC0), archive sepia; tag 1958.
C: A SHIP 2 KM / FROM THE SEA. over HMAS Whyalla at the Maritime Museum (photo Bahnfrend, 2017, CC BY-SA 4.0); no tag (reserve, and Short 1 cover)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); os.chdir(H)
F = os.path.join(H, '..', '..', 'workstown-title', 'fonts')
import wt_style as S, tag as TG
S.ANTON = os.path.join(F, 'Anton-Regular.ttf'); S.STAMP = os.path.join(F, 'texgyreadventor-bold.otf'); TG.STAMP = S.STAMP
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
os.makedirs('out', exist_ok=True)
CAP = 'WHYALLA, SA · 1965–2026'
def fit(name, fx=.5, fy=.5, z=1.0):
    im = Image.open(f'../assets/{name}.jpg').convert('RGB'); r = S.W / S.H
    w, h = (im.width, round(im.width / r)) if im.width / im.height < r else (round(im.height * r), im.height)
    w, h = round(w / z), round(h / z); x0, y0 = round((im.width - w) * fx), round((im.height - h) * fy)
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((S.W, S.H), Image.LANCZOS)
def sharpen(im): return im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
def grade(im, mode):
    a = np.asarray(im).astype(np.float32) / 255; g = a.mean(2, keepdims=True)
    if mode == 'cool': a = g * np.array([.86, .95, 1.08]) * 1.0
    elif mode == 'warm': a = a * np.array([1.06, 1.0, .9])
    else: a = .06 + a * .94   # neutral, lifted shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def tagged(c, text, x=48, y=478, d=150):
    t = TG.tag(d, text, seed=3, size=.42 if len(text) <= 2 else .3, font=S.STAMP).convert('RGBA'); c = c.convert('RGBA')
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); mk = t.split()[3].filter(ImageFilter.GaussianBlur(12)); sh.paste((0, 0, 0, 170), (x + 14, y + 22), mk); c.alpha_composite(sh); c.alpha_composite(t, (x, y))
    return c.convert('RGB')
def pit(im, start=.62):   # the bottom third sinks into black, as if eaten from below
    a = np.asarray(im).astype(np.float32) / 255; h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    k = np.clip((y - start) / (1 - start), 0, 1) ** 1.3; return Image.fromarray((np.clip(a * (1 - .94 * k), 0, 1) * 255).astype(np.uint8))
def warm_roof(im, amt=1.12):
    a = np.asarray(im).astype(np.float32) / 255; r, g, b = a[..., 0], a[..., 1], a[..., 2]; m = np.clip((r - b - .12) * 4, 0, 1)[..., None]
    a = a * (1 - m) + np.clip(a * np.array([amt, 1.0, .9]), 0, 1) * m; return Image.fromarray((a * 255).astype(np.uint8))
def ink_sky(im, amt=.55, cut=.5):   # pull the sky down: darken bright low-saturation pixels in the top part
    a = np.asarray(im).astype(np.float32) / 255; h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    w = np.clip((cut - y) / cut, 0, 1) ** .8; L = a.mean(2, keepdims=True); m = np.clip((L - .45) * 2.5, 0, 1)
    a = a * (1 - amt * w * m) ; a = a * np.array([.92, .96, 1.04]) ** (w * m); return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def sepia(im, k=.5):
    a = np.asarray(im).astype(np.float32) / 255; g = a.mean(2, keepdims=True); s_ = g * np.array([1.07, .98, .84]); a = a * (1 - k) + s_ * k
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
# A — IT WON'T RESTART.
a = sharpen(S.pop(fit('c_k010', .22, .25, 1.15), color=.85, contrast=1.1)); a = ink_sky(grade(a, 'cool'), .78, .7); a = S.grad(a, top=330, tmax=170, left=720, lmax=190, bottom=200, bmax=120)
a, _ = S.words(a, [[("IT WON'T", S.WHITE)], [('RESTART.', S.BRASS)]], 48, 60, 560, start=170); a = tagged(a, '1965', x=47, y=478); S.finish(a, CAP, 'out/thumb_A.jpg')
# B — ONE DEAL BUILT IT.
b = sharpen(S.pop(fit('c_k090', .6, .4, 1.05), color=1.0, contrast=1.1)); b = sepia(b, .55); b = S.grad(b, top=300, tmax=150, left=760, lmax=220, bottom=220, bmax=150)
b, _ = S.words(b, [[('ONE DEAL', S.WHITE)], [('BUILT IT.', S.BRASS)]], 48, 60, 560, start=160); b = tagged(b, '1958', x=47, y=478); S.finish(b, CAP, 'out/thumb_B.jpg')
# C — A SHIP 2 KM FROM THE SEA.
c = sharpen(S.pop(fit('c_k016', .7, .45, 1.0), color=1.0, contrast=1.08)); c = ink_sky(c, .45, .5); c = S.grad(c, top=320, tmax=170, left=780, lmax=210, bottom=220, bmax=150)
c, _ = S.words(c, [[('A SHIP 2 KM', S.WHITE)], [('FROM THE SEA.', S.BRASS)]], 48, 60, 600, start=150); S.finish(c, CAP, 'out/thumb_C.jpg')
for k in 'ABC': Image.open(f'out/thumb_{k}.jpg').resize((360, 203), Image.LANCZOS).save(f'out/phone_{k}.png')
print('thumbs A B C')
