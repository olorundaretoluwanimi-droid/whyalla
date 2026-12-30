#!/usr/bin/env python3
"""Score, foley and narration for Works Town Ep. 5, "This Australian Town's Furnace Burned for 60 Years. Then It Stopped." (Whyalla) → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (original, written in code): "the Gulf waltz", A minor / C major, 3/4 at 80 BPM — a new key, metre and band for Works Town
(nylon guitar, oboe, bassoon, low strings; no piano, no music box, no bells). ONE score on ONE continuous bar grid from the first note to the
credits; every bar's chord comes from one global timeline, and when a chapter changes, the old colour fades over two bars while the new one
fades in on the same chords: no stops, no silences, never two tunes at once.
  Cold open: low strings and a slow guitar. 1 ship the ore: the guitar waltz moves, oboe tune. 2 build the ships: + marimba motion, horn tune.
  3 the steelworks: the warmest — full strings, oboe and flute in thirds, bassoon bass. 1978 and 4: the guitar alone (a soft bassoon in 4).
  5: the cold-open colour comes back and thins out under the last lines. Close: the tune once more, on the oboe, into the credits.
Sound marks (synthesised, the Works Town family, all kept low): soft shutter on photos, paper for quote cards, a low thump on chapter cards,
  ONE dry stamp thud for every verdict on the ledger (the same sound each time), soft stamps, the Works Town ident under the title.
  No engine, machine or furnace hums; no noise beds or room tone.
Balance: every voice line levelled alike; score evened (−4/+6 dB) and ducked under speech; effects capped well under the voice."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(55); np.random.seed(55)
BPM = 80; BEAT = 60 / BPM; BAR = 3 * BEAT
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'Am': ('A2', ['E3', 'A3', 'C4']), 'C': ('C3', ['G3', 'C4', 'E4']), 'G': ('G2', ['D3', 'G3', 'B3']), 'F': ('F2', ['C3', 'F3', 'A3']),
      'E': ('E2', ['B2', 'E3', 'G#3']), 'Dm': ('D3', ['A3', 'D4', 'F4']), 'Em': ('E2', ['B2', 'E3', 'G3'])}
PROG = {'cold': ['Am', 'Am', 'F', 'E'], 'maj': ['C', 'G', 'Am', 'F'], 'min': ['Am', 'F', 'C', 'G'], 'warm': ['F', 'C', 'Dm', 'G', 'C', 'G', 'Am', 'F'],
        'solo': ['Am', 'Em', 'F', 'E']}
TUNE = [(0, 'E5', 2), (2, 'G5', 1), (3, 'D5', 2), (5, 'B4', 1), (6, 'C5', 1), (7, 'E5', 1), (8, 'A5', 1), (9, 'F5', 2), (11, 'A4', 1),
        (12, 'G4', 1), (13, 'C5', 1), (14, 'E5', 1), (15, 'D5', 3), (18, 'C5', 1), (19, 'B4', 1), (20, 'A4', 1), (21, 'A4', 3)]   # over C G Am F ×2
TUNE_MIN = [(0, 'E5', 2), (2, 'A4', 1), (3, 'C5', 2), (5, 'A4', 1), (6, 'G4', 1), (7, 'C5', 1), (8, 'E5', 1), (9, 'D5', 3),
            (12, 'E5', 1), (13, 'D5', 1), (14, 'C5', 1), (15, 'A4', 2), (17, 'C5', 1), (18, 'E5', 1), (19, 'D5', 1), (20, 'C5', 1), (21, 'B4', 3)]   # over Am F C G ×2
title = next((s for s in SC if s['type'] == 'title'), None);   # None: no title card (30 Dec 2026), the hook flows into chapter 1
endcard = next(s for s in SC if s['type'] == 'end')
tags = [s for s in SC if s['type'] == 'tag']; VW = lambda i: VO[i]['t']
G0 = VW('h01') - BEAT          # the grid starts a beat before the first line and never moves
def bar_at(t): return int(np.floor((t - G0) / BAR + 1e-6))
def bt(i): return G0 + i * BAR
close_t = VO['z01']['t'] - 1.0
spans = [('hook', G0, (title['t0'] - .4) if title else tags[0]['t0'])] + [(s['chap'], tags[i]['t0'], tags[i + 1]['t0'] if i + 1 < len(tags) else close_t) for i, s in enumerate(tags)] + [('close', close_t, endcard['t0'] + 18)]
COL = {'hook': 'cold', 'p1': 'maj', 'p2': 'maj', 'p3': 'warm', 'y78': 'solo', 'p4': 'solo', 'p5': 'cold', 'close': 'maj'}
snap = lambda t: bar_at(t + BAR * .5)
SP = [(n, snap(a) if n != 'hook' else 0, snap(b)) for n, a, b in spans]
def chord(i):
    for n, b0, b1 in SP:
        if b0 <= i < b1: P_ = PROG[COL[n]]; return P_[(i - b0) % len(P_)]
    return 'C'
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, fade=1.0, **k):
    if fade > .01: ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v * (.55 + .45 * fade), pan=pan, gain=g * fade, **k))
XF = 2
def clamp01(v): return max(0.0, min(1.0, v))
def fader(i, b0, b1, first, last):
    fi = 1.0 if first else clamp01((i - (b0 - XF) + .5) / (2 * XF)); fo = 1.0 if last else clamp01(((b1 + XF) - i - .5) / (2 * XF)); return min(fi, fo)
def tune(i0, inst, minor=False, v=.42, g=.12, pan=0, tr=0, fade=1.0, thirds=None):
    for b, p, n in (TUNE_MIN if minor else TUNE):
        q = oc(p, tr) if tr else p; E(bt(i0) + b * BEAT, inst, q, n * BEAT * .95, v, pan, g, fade)
        if thirds: E(bt(i0) + b * BEAT, thirds[0], oc(q, -1) if False else q, n * BEAT * .95, v * .8, -pan, g * thirds[1], fade)
def guitar(t, bb, cc, v=.34, g=.11, f=1.0, sparse=False):   # fingerpicked 3/4: bass, then the chord as six eighths
    pat = [bb, cc[0], cc[1], cc[2], cc[1], cc[0]] if not sparse else [bb, None, cc[1], None, cc[2], None]
    for j, p in enumerate(pat):
        if p: E(t + j * BEAT / 2, 'guitar_nylon', p, BEAT * (1.6 if j == 0 else 1.0), v * (1.15 if j == 0 else 1), .08, g, f)
for k, (name, b0, b1) in enumerate(SP):
    first, last = k == 0, k == len(SP) - 1
    lo, hi = (b0 if first else b0 - XF), (b1 if last else b1 + XF)
    if name == 'hook' and title: hi = bar_at(title['t0'] - .4) + 1
    if name == 'hook' and not title: hi = b1 + 2 * XF   # no title: the cold-open colour carries on under the first card while chapter 1 comes in
    for i in range(lo, hi):
        t = bt(i)
        if t < G0 - .01 or t > DUR - 2: continue
        f = fader(i, b0, b1, first, last)
        if name == 'hook' and not title: f = clamp01(((b1 + 2 * XF) - i - .5) / (2 * XF))
        if name == 'hook' and title and t + BAR > title['t0']: f *= clamp01((title['t0'] - .3 - t) / BAR)   # breathes out into the ident (no hard stop)
        if name == 'p5':   # the cold colour thins out under the sale and the last lines of the chapter
            f *= 1 - .45 * clamp01((t - VW('f07')) / (BAR * 6))
        bb, cc = CH[chord(i)]; lo_b = oc(bb, -1) if bb[-1] in '23' and bb[0] in 'CDEFG' else bb
        if name in ('hook', 'p5'):
            E(t, 'contrabass', bb if bb[-1] == '2' else oc(bb, -1), BAR + .3, .26, 0, .09, f, attack=1.0)
            E(t, 'cellos', bb if bb[-1] != '2' else oc(bb, 1), BAR + .3, .22, -.2, .06, f, attack=1.2); E(t, 'violas', cc[1], BAR + .3, .16, .2, .035, f, attack=1.4)
            if i % 2 == 0: guitar(t, bb, cc, .26, .085, f, sparse=True)
        elif name in ('p1', 'close'):
            guitar(t, bb, cc, .34, .11, f); E(t, 'cellos_pizz', lo_b if lo_b[-1] != '1' else bb, BEAT, .4, -.25, .07, f)
            E(t, 'violas', cc[2], BAR + .3, .14, .25, .028, f, attack=1.4)
        elif name == 'p2':
            guitar(t, bb, cc, .34, .1, f); E(t, 'cellos', bb if bb[-1] != '2' else oc(bb, 1), BAR + .3, .2, -.2, .05, f, attack=1.0)
            for j in range(3): E(t + j * BEAT, 'marimba', oc(cc[(j + 1) % 3], 1), BEAT * .9, .22, .3, .035, f)
        elif name == 'p3':   # the warmest: full strings, bassoon bass, guitar
            guitar(t, bb, cc, .3, .09, f); E(t, 'bassoon', bb if bb[-1] != '2' else oc(bb, 1), BAR * .95, .3, -.2, .06, f, attack=.2)
            E(t, 'cellos', bb if bb[-1] != '2' else oc(bb, 1), BAR + .3, .24, -.25, .06, f, attack=1.0); E(t, 'violas', cc[1], BAR + .3, .18, .1, .04, f, attack=1.2)
            E(t, 'violins', oc(cc[2], 1), BAR + .3, .14, .3, .028, f, attack=1.5)
        elif name in ('y78', 'p4'):   # the guitar alone (a soft bassoon under 4)
            guitar(t, bb, cc, .3, .1, f, sparse=(i % 2 == 1))
            if name == 'p4' and i % 2 == 0: E(t, 'bassoon', bb if bb[-1] != '2' else oc(bb, 1), BAR * 1.9, .22, -.2, .04, f, attack=.6)
    # each colour's tune on the card downbeat (the card has no voice), once more later in long chapters
    if name == 'p1': tune(b0, 'oboe', v=.4, g=.11); tune(b0 + 16, 'flute', v=.34, g=.08)
    elif name == 'p2': tune(b0, 'horn', v=.36, g=.09, tr=-1); tune(b0 + 16, 'oboe', v=.34, g=.08)
    elif name == 'p3': tune(b0, 'oboe', v=.42, g=.11); tune(b0, 'flute', v=.3, g=.06, tr=1); tune(b0 + 16, 'violins', v=.32, g=.06)
    elif name == 'y78': tune(b0, 'guitar_nylon', minor=True, v=.36, g=.1)
    elif name == 'p4': tune(b0 + 1, 'bassoon', minor=True, v=.3, g=.07, tr=-1)
    elif name == 'p5': tune(b0, 'oboe', minor=True, v=.3, g=.07)
    elif name == 'close':
        tune(b0, 'oboe', v=.36, g=.09); te = bar_at(endcard['t0']) + 1; tune(te, 'oboe', v=.34, g=.09); tune(te, 'flute', v=.26, g=.05, tr=1)
        [E(bt(te + 8), 'guitar_nylon', p, 6, .3, .1, .1) for p in ('C3', 'G3', 'C4', 'E4')]
ev = [e for e in ev if e['t'] < DUR - 1]
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.6, mix=.22)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (6 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
if title: i0, i1 = int((title['t0'] - .6) * SR), int((title['t0'] + 8.0) * SR); ff = int(.6 * SR)   # under the ident the ident is the only music: a short fade, never a cut
if title: mus[i0:i0 + ff] *= np.linspace(1, 0, ff)[:, None]; mus[i0 + ff:i1] = 0
if title: fi = int(.8 * SR); mus[i1:i1 + fi] *= np.linspace(0, 1, fi)[:, None]
# ── sound marks (kept low) ──
fx = np.zeros((N, 2), np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
def card_thump(v=1.0): return (thump(.6, 70) * v).astype(np.float32)
def verdict(v=1.0):   # one dry rubber-stamp thud, the same every time: a short low knock and a paper slap
    k = thump(.22, 105) * 1.0; s = bp(noise(.06), 900, 4000) * env_exp(.06, .012); n = len(k); s = np.pad(s, (0, max(0, n - len(s))))[:n]
    return (norm(k + s * .5) * v).astype(np.float32)
for c in CU['cues']:
    if c['k'] == 'card': add(fx, card_thump(.32), c['t'] + .05, .1, 0)
    elif c['k'] == 'verdict': add(fx, verdict(.5), c['t'], .12, 0)
    elif c['k'] == 'shutter': add(fx, shutter(.3), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.45), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.2, 140), c['t'], .035, .2)
if title: I_, isr = sf.read(os.path.join(D, '../workstown-title/audio/ident.wav')); I_ = soxr.resample(I_, isr, SR) if isr != SR else I_
if title: I_ = I_.astype(np.float32) if I_.ndim == 2 else np.repeat(I_[:, None], 2, 1).astype(np.float32)
if title: add(fx, I_[:, 0], title['t0'], .42, -.1); add(fx, I_[:, 1], title['t0'], .42, .1)
# ── narration ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
if title: h8 = VO['h08']; i0, i1 = int(h8['t'] * SR), int((h8['t'] + h8['d'] + .2) * SR); fx[i0:i1] *= .55   # the ident under "This is Works Town."
MG = float(os.environ.get('MG', 12.0))
out = mus * MG + fx * .7 + voc
if os.environ.get('STEM'): sf.write(os.path.join(D, 'out/stem_bed.wav'), (mus * MG + fx * .7).astype(np.float32), SR)
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('parts under voice: music', round(db((mus * MG)[vm]), 1), 'fx', round(db((fx * .7)[vm]), 1)); print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * MG + fx * .7)[vm]), 1), 'music alone', round(db((mus * MG)[~vm]), 1))
# loudest effect peaks vs the voice (effects must never jump out)
fpk = np.abs(fx).max(1); w = int(.05 * SR); pk = [float(fpk[i:i + w].max()) for i in range(0, N - w, w)]
print('fx peak', round(20 * np.log10(max(pk) * .7 + 1e-9), 1), 'dBFS (voice peak', round(20 * np.log10(np.abs(voc).max() + 1e-9), 1), ')')
