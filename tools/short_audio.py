#!/usr/bin/env python3
"""short_audio.py: the Shorts' soundtracks, cut from the mastered film soundtrack (out/soundtrack.m4a) at the shorts.json segments,
joined with 0.25 s fades at every join (no clicks), the last 1.2 s faded out, normalised to −14 LUFS → audio/short<N>.m4a."""
import json, os, subprocess
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
S = json.load(open('shorts.json', encoding='utf-8'))
for n, sp in S.items():
    segs = sp['segs']; tot = sum(b - a for a, b, _ in segs); parts, labels = [], []
    for k, (a, b, _) in enumerate(segs):
        d = b - a; fi = f'afade=t=in:d=0.25,' if k else ''; fo = f'afade=t=out:st={d - 1.2:.3f}:d=1.2' if k == len(segs) - 1 else f'afade=t=out:st={d - .25:.3f}:d=0.25'
        parts.append(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{fi}{fo}[s{k}]'); labels.append(f'[s{k}]')
    f = ';'.join(parts) + f";{''.join(labels)}concat=n={len(segs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[o]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/soundtrack.m4a', '-filter_complex', f, '-map', '[o]', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', f'audio/short{n}.m4a'], check=True)
    print(n, round(tot, 1), 's ->', f'audio/short{n}.m4a')
