#!/usr/bin/env python3
"""Remove false "s" hisses the TTS sometimes adds after the last word of a sentence.

  tail_fix.py <dir> [--dry] [--reuse] [--ids=a01,b02]   # --reuse: word timings from <dir>/words.json      # every <id>.wav in <dir> (already cleaned by clean_vo.py), fixed in place
                                                 # → <dir>/tails.json (what was found and cut) + <dir>/words.json (word timings)

How: faster_whisper (small) gives word timings with punctuation. For each sentence end (a word ending in . ! ? : or the line's
last word) the region from 0.15 s before the word's end to the next word's start (or the file end) is scanned in 10 ms frames.
The end of the word's sound is the last VOICED frame (level > −38 dB re the line's speech and > 45 % of the energy below 1 kHz).
After it, a run of frames that is still audible (> −46 dB) and FRICATIVE (> 55 % of the energy above 3.5 kHz) is a hiss.
A hiss run of ≥ 55 ms is cut (replaced by silence, 15 ms fades) ONLY when the word does not itself end in a hissing sound
(s, z, x, ce, se, sh, ch, f, th, ge…: "Works", "gulf", "itself", "each" keep their real endings). Short bursts (t, k, p releases) are left alone.
Nothing else in the line is touched. Run with the library Python (numpy, soundfile, faster_whisper)."""
import sys, os, json, glob, re
import numpy as np, soundfile as sf

FR = .010
HISSY = re.compile(r"(s|z|x|ce|se|ze|sh|ch|tch|f|ff|fe|ph|th|ge|dge|gh|ve|st|sk|xt|sed|zed|ced|sp)$")   # st/sk/sed: a real s or z before the stop
def ends_hissy(word):
    w = re.sub(r"[^a-z']", '', word.lower()).rstrip("'")
    if w.endswith("'s") or w.endswith("s'"): return True
    if w in ('rough', 'enough', 'tough'): return True
    if w.endswith('gh'): return False          # though, through, high: silent gh
    return bool(HISSY.search(w)) or word.strip('.,!?:;"”').endswith(('5', '6', '7'))   # six, seven

def frames(y, sr):
    n = int(FR * sr); m = len(y) // n; f = y[:m * n].reshape(m, n)
    rms = np.sqrt((f ** 2).mean(1) + 1e-12); db = 20 * np.log10(rms)
    sp = np.abs(np.fft.rfft(f * np.hanning(n), axis=1)) ** 2; fr = np.fft.rfftfreq(n, 1 / sr); tot = sp[:, fr > 70].sum(1) + 1e-12
    low = sp[:, (fr > 70) & (fr < 1000)].sum(1) / tot; high = sp[:, fr > 3500].sum(1) / tot
    ref = np.percentile(db[db > db.max() - 40], 90)
    return db - ref, low, high, n

def scan(rel, low, high, a, b):
    """last voiced frame in [a, b), then the fricative run after it → (start, end) in frames or None"""
    a, b = max(0, a), min(len(rel), b)
    vz = [i for i in range(a, b) if rel[i] > -38 and low[i] > .45]
    if not vz: return None, None
    v = vz[-1] + 1; i = v
    while i < b and rel[i] > -46 and high[i] > .55: i += 1
    # allow the hiss to begin after a 1–2 frame dip
    if i == v:
        j = v
        while j < min(b, v + 3) and not (rel[j] > -46 and high[j] > .55): j += 1
        i = j
        while i < b and rel[i] > -46 and high[i] > .55: i += 1
        return (j, i) if i - j > 0 else None, v
    return (v, i), v

def main():
    d = sys.argv[1]; dry = '--dry' in sys.argv
    only = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--ids=')), None)
    from faster_whisper import WhisperModel
    m = None if '--reuse' in sys.argv else WhisperModel('small', device='cpu', compute_type='int8')
    rep, words = {}, {}
    TEXT = {l['id']: l['text'] for l in json.load(open(os.path.join(os.path.dirname(os.path.abspath(d)), 'lines.json'), encoding='utf-8'))}
    wp = os.path.join(d, 'words.json')
    if os.path.exists(wp): words = json.load(open(wp))
    for f in sorted(glob.glob(os.path.join(d, '*.wav'))):
        k = os.path.basename(f)[:-4]
        if only and k not in only.split(','): continue
        y, sr = sf.read(f, dtype='float32'); y = y if y.ndim == 1 else y.mean(1)
        if '--reuse' in sys.argv and k in words: W = words[k]
        else:
            segs, _ = m.transcribe(f, language='en', word_timestamps=True, initial_prompt='Whyalla, Barngarla, Iron Knob, Middleback Range, Hummock Hill, Port Pirie, HMAS, KordaMentha, Latimore.')
            W = [dict(w=x.word.strip(), a=round(x.start, 3), b=round(x.end, 3)) for s in segs for x in s.words]
        words[k] = W
        rel, low, high, n = frames(y, sr); found = []
        # judge each ending by the SCRIPT's word, not whisper's (whisper writes "two point four billion dollars" as "$2.4 billion.")
        text = TEXT.get(k, ''); tends = [re.findall(r"[\w'’-]+", s_)[-1] for s_ in re.split(r'[.!?:]', text) if re.findall(r"[\w'’-]+", s_)]
        wends = [j for j, w in enumerate(W) if j == len(W) - 1 or re.search(r'[.!?:]["”]?$', w['w'])]
        pairs = dict(zip(wends, tends)) if len(wends) == len(tends) else {len(W) - 1: tends[-1] if tends else ''}
        for j, w in enumerate(W):
            last = j == len(W) - 1
            if j not in pairs: continue
            a = int((w['b'] - .15) / FR); b = int(((W[j + 1]['a'] - .02) if not last else len(y) / sr) / FR)
            run, v = scan(rel, low, high, a, b)
            if not run: continue
            dur = (run[1] - run[0]) * FR
            if dur < .055: continue
            keep = ends_hissy(pairs[j]) or ends_hissy(w['w'])
            found.append(dict(word=pairs[j], t=round(run[0] * FR, 2), dur=round(dur, 3), real=keep, cut=not keep))
            if not keep and not dry:
                s0, s1 = run[0] * n, min(len(y), run[1] * n + n); fd = int(.015 * sr)
                y[s0:s1] = 0
                if s0 > fd: y[s0 - fd:s0] *= np.cos(np.linspace(0, np.pi / 2, fd)) ** 2
        if found: rep[k] = found
        if not dry and any(x['cut'] for x in found): sf.write(f, y, sr, subtype='PCM_16')
    json.dump(rep, open(os.path.join(d, 'tails.json'), 'w'), indent=1)
    json.dump(words, open(wp, 'w'), indent=0)
    cut = sum(x['cut'] for v in rep.values() for x in v); kept = sum(x['real'] for v in rep.values() for x in v)
    print(f'{len(words)} lines scanned; {cut} false hisses cut; {kept} real final s/f/th sounds kept')
    for k, v in rep.items():
        for x in v: print(f"  {k} {'CUT ' if x['cut'] else 'keep'} {x['word']:<16} at {x['t']:.2f}s  {x['dur'] * 1000:.0f} ms")

if __name__ == '__main__': main()
