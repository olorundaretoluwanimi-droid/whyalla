#!/usr/bin/env python3
"""lines.json + cleaned narration durations + word timings + the shot list below → film.json (scenes, voice starts, captions, credits) and audio/cues.json.
Works Town Ep. 5, Whyalla: cold open (the July 2026 view of the works; the furnace going cold; 500 jobs; the 1958 Act; the promise ledger),
the Works Town title ("This is Works Town." starts 1.2 s into the clip, as the tag lands), then five promises and a 1978 interlude.
Chapter cards are SILENT: each holds CARD_HOLD s (music only) and shows the PROMISE LEDGER: the previous promise is stamped, the new one types in.
Quote cards: the card comes up and the narrator reads the words with who said them, VQ_LEAD s later; the card holds a little after.
Captions follow the voice: each caption line starts on the word it begins with (faster_whisper word timings in audio/vo/words.json).
Shot values: a dict (one scene for the line), a list [(fraction, shot), …] (several scenes in one line, so no still holds too long),
or cont(...) to keep the previous scene and add items. 'at': seconds after the scene starts, or a negative fraction of the line."""
import json, os, copy, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.path.join(D, 'audio/vo/dur.json')))
WORDS = json.load(open(os.path.join(D, 'audio/vo/words.json'))) if os.path.exists(os.path.join(D, 'audio/vo/words.json')) else {}
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 18.0, 1.2
PRE_CARD, CARD_HOLD, VQ_LEAD, VQ_TAIL = 0.6, 5.2, 1.1, 1.6
QUIET = {'h02', 'h06', 'a10', 'b09', 'c08', 'c09', 'd04', 'd06', 'e08', 'f02', 'f05', 'f09', 'z01', 'z02'}
PAUSE = {'h02': .5, 'h03': .3, 'h07': .4, 'c09': .6, 'e08': .6, 'f02': .4, 'z02': 1.0}

def I(k, **o): return dict(k=k, **o)
def cont(**k): return dict(cont=True, **k)
def ST(text, at=.3, x=1540, y=200, s=60, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=120, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def pr(img, tag, cap, **k): return dict(type='print', img=img, tag=tag, cap=cap, **k)
def hero(img, tag, cap=None, **k): return dict(type='hero', img=img, tag=tag, cap=cap, box=FULL, **k)
def pair(Lp, Rp, tag, **k): return dict(type='pair', L=Lp, R=Rp, tag=tag, **k)
FULL = [0, 0, 1920, 1080]
SL = lambda acc, who='PHOTOGRAPHER UNKNOWN': f'{who} · STATE LIBRARY OF SOUTH AUSTRALIA {acc} (OUT OF COPYRIGHT)'
SGP = 'SA STATE GOVERNMENT PHOTOGRAPHER · WIKIMEDIA COMMONS (CC0)'
T = {  # source tags
 's_prg737_1': SL('PRG 737/1'), 's_b62485': SL('B 62485'), 's_prg280_1_1_31': SL('PRG 280/1/1/31'), 's_b10961': SL('B 10961'), 's_b53999': SL('B 53999'),
 's_b53971': SL('B 53971'), 's_b62482': SL('B 62482'), 's_b76587': SL('B 76587'), 's_prg1664_18_15': SL('PRG 1664/18/15'), 's_b77408': SL('B 77408'),
 's_b77412': SL('B 77412'), 's_b19243': SL('B 19243'), 's_b53298': SL('B 53298'), 's_b20325': SL('B 20325'), 's_b34675': SL('B 34675'), 's_b77411': SL('B 77411'),
 's_prg1642_13_450': SL('PRG 1642/13/450', 'DOROTHY VERNON SMITH'), 's_b62487': SL('B 62487'), 's_b29078': SL('B 29078'), 's_b70893_3': SL('B 70893/3'), 's_b8605': SL('B 8605'), 's_b62492': SL('B 62492'), 's_b77409': SL('B 77409'),
 'c_k071': 'PHOTO: CALISTEMON (CC BY-SA 4.0)', 'c_k070': 'PHOTO: CALISTEMON (CC BY-SA 4.0)', 'c_k072': 'PHOTO: CALISTEMON (CC BY-SA 4.0)', 'c_k073': 'PHOTO: CALISTEMON (CC BY-SA 4.0)',
 'c_k078': 'PHOTO: CALISTEMON (CC BY-SA 4.0)', 'c_k079': 'PHOTO: CALISTEMON (CC BY-SA 4.0)',
 'c_k010': 'PHOTO: KAARENMAX19 (CC BY-SA 4.0)', 'c_k129': 'PHOTO: KAARENMAX19 (CC BY-SA 4.0)', 'c_k009': 'PHOTO: UCL ENGINEERING (CC BY-SA 2.0)',
 'c_k002': 'PHOTO: UCL ENGINEERING (CC BY-SA 2.0)', 'c_k047': 'PHOTO: UCL ENGINEERING (CC BY-SA 2.0)',
 'c_k016': 'PHOTO: BAHNFREND (CC BY-SA 4.0)', 'c_k017': 'PHOTO: BAHNFREND (CC BY-SA 4.0)', 'c_k067': 'PHOTO: BAHNFREND (CC BY-SA 4.0)', 'c_k068': 'PHOTO: BAHNFREND (CC BY-SA 4.0)',
 'c_k022': 'ALLAN C. GREEN · STATE LIBRARY VICTORIA H91.108/273 (PUBLIC DOMAIN)', 'c_k015': 'AUSTRALIAN WAR MEMORIAL P01185.005 (PUBLIC DOMAIN)',
 'c_k045': 'SA DEPARTMENT OF MINES, MINING REVIEW (1908) · PUBLIC DOMAIN', 'c_k054': 'SAM HOOD · STATE LIBRARY OF NSW (PUBLIC DOMAIN)',
 'c_k049': 'PHOTO: ADAM JENKINS (CC BY 2.0)', 'c_k014': 'PHOTO: MEL TURNER (CC BY 4.0)', 'c_k013': 'PHOTO: ALEXANDER MACDUFF (CC0)', 'c_k126': 'PHOTO: STEPHEN EDMONDS (CC BY-SA 3.0)',
 'c_k001': SGP, 'c_k087': SGP, 'c_k088': SGP, 'c_k090': SGP, 'c_k106': SGP, 'c_k108': SGP, 'c_k110': SGP, 'c_k114': SGP, 'c_k116': SGP, 'c_k122': SGP, 'c_k124': SGP,
 'c_k037': SGP, 'c_pipe1': SGP, 'c_pipe2': SGP,
}
P = lambda img, cap, **k: pr(img, T[img], cap, **k)
H = lambda img, cap=None, **k: hero(img, T[img], cap, **k)
side = lambda img, cap, **k: dict(img=img, cap=cap, **k)
FUR = lambda **k: dict(type='furnace', **k)
ACT = lambda **k: dict(type='act', **k)
TALLY = lambda jobs, img=None, **k: dict(type='tally', jobs=jobs, img=img, tag=T.get(img), **k)
VCARD_IMG = {'c06': 'c_k087', 'd03': 's_b34675', 'f04': 'c_k090', 'f06': 'c_k073'}
# chapter → (kicker, title, year, place line, ledger state)
CH = {'p1': ('PROMISE 1 OF 5', 'Ship the ore', '1901', 'IRON KNOB → HUMMOCK HILL', dict(rows=1, cur=1)),
      'p2': ('PROMISE 2 OF 5', 'Build the ships', '1941', 'THE SHIPYARD', dict(rows=2, done=[], now=1, cur=2)),
      'p3': ('PROMISE 3 OF 5', 'A steelworks for the ore', '1958', 'THE INDENTURE', dict(rows=3, done=[1], cur=3)),
      'y78': ('THE SHIPYARD', 'The yard closes', '1978', 'PROMISE 2 OF 5 · BROKEN', dict(rows=3, done=[1], now=2, hl=2)),
      'p4': ('PROMISE 4 OF 5', 'The town that saved itself', '2017', 'ARRIUM · GFG ALLIANCE', dict(rows=4, done=[1, 2], now=3, cur=4)),
      'p5': ('PROMISE 5 OF 5', 'Make steel again', '2026', 'THE FURNACE · THE SALE', dict(rows=5, done=[1, 2, 3], now=4, cur=5))}
CHIP = {k: (f'{v[0]} · {v[1].upper()}' if k != 'y78' else '1978 · THE YARD CLOSES', v[2] if k != 'y78' else '') for k, v in CH.items()}
S = {
 # ── cold open ──
 'h01': [(0, H('c_k070', 'The Whyalla steelworks, from Hummock Hill · July 2026', z=[1.0, 1.12], fx=.62, items=[ST('14 SEPTEMBER 2026', at=.3, x=1500, y=190, s=54)])),
         (.52, H('c_k071', 'The works and the gulf, from Hummock Hill · July 2026', z=[1.06, 1.14], fx=.3))],
 'h02': FUR(heat=[1, 0, .2, -.95], items=[ST('OUT SINCE EARLY APRIL', at=.2, x=1440, y=200, s=46), ST('NOT TO BE LIT AGAIN', at=-.55, x=1440, y=300, s=46, seed=2, rot=2)]),
 'h03': H('c_k010', 'No. 2 Blast Furnace, Whyalla · photo 2007', z=[1.0, 1.08], items=[CT(500, 'JOBS', at=.15, x=1480, y=840), ST('+ ABOUT 100 LABOUR HIRE', at=-.55, x=1480, y=200, s=44)]),
 'h04': [(0, H('c_k009', 'The blast furnace at Whyalla · photo 2014', z=[1.0, 1.1], items=[ST('1965', at=.3, x=1600, y=200, s=90)])),
         (.42, P('s_prg1642_13_450', 'The first blast furnace at Whyalla · May 1946'))],
 'h05': ACT(items=[ST('1958', at=-.4, x=1560, y=300, s=110)]),
 'h06': cont(items=[ST('STILL LAW', at=.1, x=470, y=520, s=76, rot=-8, c='#a8321f'), ST('TERMS ON THE TABLE', at=-.5, x=1480, y=760, s=52, rot=4, seed=3)]),
 'h07': dict(type='ledger', rows=0, q=[-.12, -.2, -.28, -.36, -.44]),
 'h08': cont(),   # "This is Works Town." said over the ledger; no title clip (handoff, 31 Dec 2026)
 # ── 1 ──
 'a01': dict(type='map', view='gulf', mode='place'),
 'a02': P('s_prg737_1', 'Iron Knob · 1935'),
 'a03': P('s_b62485', 'Carting iron ore from Iron Knob · 1897', items=[ST('1899 · BHP LEASE', at=-.4, x=1520, y=160, s=52)]),
 'a04': dict(type='map', view='gulf', mode='ship', on=-.45, dur=2.6),
 'a05': dict(type='map', view='gulf', mode='tram', on=.4, dur=4.0, items=[ST('AUGUST 1901', at=-.5, x=1560, y=880, s=64)]),
 'a06': pair(side('s_prg280_1_1_31', 'The jetty at Whyalla · 1904'), side('s_b10961', 'Whyalla jetty · 1907', at=-.45), SL('PRG 280/1/1/31, B 10961')),
 'a07': dict(type='map', view='aus', mode='east', on=.3, dur=4.2, items=[ST('JANUARY 1915', at=.2, x=1500, y=200, s=60)]),
 'a08': [(0, P('s_b53999', 'Iron ore bins at Whyalla · 1915')), (.5, P('s_b53971', 'The first office building in Whyalla · 1915'))],
 'a09': [(0, P('s_b62482', 'The old Whyalla Post Office · 1923')), (.5, P('s_b8605', 'Whyalla · 1933', items=[ST('WHYALLA · 1920', at=-.3, x=1520, y=160, s=56)]))],
 'a10': [(0, H('c_k045', 'Hummock Hill (Whyalla) from the west · 1908', z=[1.0, 1.1], grade='b')), (.5, P('s_b62492', 'Part of the town of Whyalla · 1933'))],
 # ── 2 ──
 'b01': [(0, P('s_b77409', 'Whyalla · 1940', items=[ST('1937', at=.3, x=1600, y=160, s=80)])), (.5, P('c_k054', 'The blast furnace under construction, with a BHP ship · October 1939', grade='b'))],
 'b02': dict(type='map', view='wide', mode='pipe', on=-.3, dur=4.0, items=[ST('MARCH 1943', at=-.6, x=1500, y=880, s=60)]),
 'b02a': [(0, H('c_pipe1', 'Building the Morgan–Whyalla pipeline · 1940s', z=[1.0, 1.08], grade='b')), (.5, H('c_pipe2', 'Men working on the Morgan–Whyalla pipeline · 1940s', z=[1.0, 1.08], grade='b'))],
 'b03': [(0, P('s_b76587', 'Blast furnaces under construction, Whyalla · 1941')), (.45, P('s_prg1664_18_15', 'No. 1 Blast Furnace at Whyalla · 1942', items=[ST('MAY 1941', at=.2, x=1560, y=160, s=60)]))],
 'b04': P('s_b77408', 'Whyalla shipyards from the air · 1940'),
 'b05': dict(type='slip', mode='first', go=.6, items=[ST('12 MAY 1941', at=.2, x=1500, y=170, s=64), I('txt', text='HMAS WHYALLA', x=1500, y=290, s=40, f='Adv', ls=4, al='center', at=-.6)]),
 'b06': [(0, P('s_b77412', 'A ship at the Whyalla shipyards · 1941')), (.5, P('c_k015', 'HMAS Pirie, built at Whyalla, leaving the port · 1946', grade='b'))],
 'b07': [(0, P('s_b19243', 'The Iron Kimberley at Whyalla · 1949')), (.45, P('s_b53298', 'A ship on the slip at Whyalla · 1945', items=[ST('1975 · SEAWAY PRINCE', at=-.5, x=1460, y=160, s=50)]))],
 'b08': [(0, TALLY(['BOILERMAKERS', 'RIGGERS', 'SHIPWRIGHTS', 'WELDERS'], 'c_k116', at0=.1, step=.45)), (.5, dict(type='slip', mode='count'))],
 'b09': H('c_k016', 'HMAS Whyalla at the Whyalla Maritime Museum · photo 2017', z=[1.0, 1.1], items=[ST('2 KM FROM THE SEA', at=-.5, x=1460, y=190, s=56)]),
 # ── 3 ──
 'c01': H('c_k090', 'Iron from the blast furnace, Whyalla · State Government photograph', z=[1.0, 1.1], grade='b'),
 'c02': ACT(items=[ST('1958', at=.4, x=1560, y=300, s=110), ST('AN INTEGRATED STEELWORKS', at=-.45, x=1440, y=860, s=44, rot=3, seed=4)]),
 'c03': FUR(heat=[0, 1, .2, .45], items=[ST('COMMISSIONED · 1965', at=.25, x=1450, y=190, s=52), ST('COLD · 2026', at=-.6, x=1450, y=290, s=52, c='#a8321f', seed=3, rot=2)]),
 'c04': dict(type='gauge', **{'from': 14000}, to=30000, sub='THE 1960s', img='c_k001', tag=T['c_k001'], on=.5),
 'c05': [(0, H('c_k124', 'Housing Trust houses, Whyalla · State Government photograph', z=[1.0, 1.08], grade='b')), (.5, H('c_k122', 'Essington Lewis Avenue, Whyalla · State Government photograph', z=[1.0, 1.08], grade='b'))],
 'c07': TALLY(['COKE OVENS', 'ROLLING MILL', 'BLAST FURNACE', 'BOILERMAKERS', 'RIGGERS'], 'c_k108', at0=.3, step=.5),
 'c07a': H('c_k129', 'Whyalla steelworks, from the Lincoln Highway · photo 2011', z=[1.0, 1.08], items=[ST('STEEL RAIL', at=-.45, x=1540, y=190, s=64)]),
 'c08': dict(type='gauge', **{'from': 30000}, to=33500, label='WELL OVER 30,000', sub='THE MID-1970s', img='c_k088', tag=T['c_k088'], on=.3),
 'c09': H('c_k114', 'Whyalla shipyard · State Government photograph', z=[1.0, 1.1], grade='b'),
 # ── 1978 ──
 'd01': P('s_b20325', 'Whyalla shipyards · 1950'),
 'd02': dict(type='slip', mode='last', go=.4, name='IRON CURTIS', items=[ST('1978', at=.3, x=1560, y=170, s=90), CT(1800, 'MADE REDUNDANT', at=-.4, x=1500, y=420, s=110)]),
 'd04': H('c_k079', 'Whyalla from Hummock Hill · July 2026', z=[1.0, 1.08]),
 'd05': [(0, P('c_k022', 'Rip, formerly HMAS Whyalla · 15 November 1950', grade='b')), (.5, H('c_k017', 'HMAS Whyalla, home in Whyalla · photo 2017', z=[1.0, 1.08], items=[ST('1984 · $5,000', at=.1, x=1520, y=190, s=60)]))],
 'd06': dict(type='inland', go=.8, items=[ST('APRIL 1987', at=.3, x=1520, y=170, s=64)]),
 'd07': [(0, H('c_k068', 'The Whyalla works, from Hummock Hill · photo 2017', z=[1.0, 1.08], items=[ST('OCTOBER 2000 · ONESTEEL', at=.3, x=1460, y=190, s=50)])), (.5, H('c_k129', 'Whyalla steelworks, from the Lincoln Highway · photo 2011', z=[1.1, 1.18], fx=.3))],
 # ── 4 ──
 'e01': [(0, H('c_k129', 'Whyalla steelworks · photo 2011', z=[1.04, 1.14], items=[ST('2016 · ADMINISTRATION', at=.2, x=1460, y=190, s=52)])), (.45, H('c_k009', 'The blast furnace at Whyalla · photo 2014', z=[1.12, 1.2], fy=.3, items=[CT(3000, 'STEELWORKERS', at=.3, x=1480, y=860)]))],
 'e02': [(0, H('c_k002', 'The casthouse of the blast furnace, Whyalla · photo 2014', z=[1.0, 1.08], items=[ST('−10% PAY', at=.2, x=1540, y=190, s=70)])),
         (.48, H('c_k047', 'Molten iron from the blast furnace, Whyalla · photo 2014', z=[1.0, 1.08], items=[ST('SEPTEMBER 2017', at=.2, x=1500, y=190, s=56)]))],
 'e03': H('c_k126', 'The Whyalla pellet plant, from Hummock Hill', z=[1.0, 1.06], items=[ST('$1 BILLION', at=.2, x=1560, y=190, s=70), ST('GREEN STEEL', at=-.45, x=1520, y=300, s=56, seed=2, rot=2)]),
 'e04': dict(type='type', lines=['2018', 'THE TOWN THAT', 'SAVED ITSELF'], s=90, step=.6, hl=0, img='c_k049', at=.1, tag='ABC, AUSTRALIAN STORY, 24 SEPTEMBER 2018 · PHOTO: ADAM JENKINS (CC BY 2.0)'),
 'e05': H('c_k067', 'The Whyalla works, from Hummock Hill · photo 2017', z=[1.0, 1.08], items=[ST('$15 MILLION UNPAID · SA WATER', at=-.5, x=1380, y=190, s=48)]),
 'e06': ACT(renamed=1, renAt=0, items=[ST('AMENDED · 19 FEB 2025', at=-.6, x=1460, y=800, s=50, rot=4), ST('ADMINISTRATION', at=-.35, x=470, y=520, s=60, rot=-8, c='#a8321f', seed=5)]),
 'e07': H('c_k071', 'Whyalla from Hummock Hill · July 2026', z=[1.0, 1.08], items=[ST('$2.4 BILLION', at=-.5, x=1540, y=190, s=80)]),
 'e08': FUR(heat=[1, 1, 0, 1], nolab=1),
 # ── 5 ──
 'f01': FUR(heat=[1, .15, -.3, -.95], nolab=1, items=[ST('EARLY APRIL 2026', at=.2, x=1450, y=200, s=52)]),
 'f02': H('c_k072', 'The works from Hummock Hill, the furnace out · July 2026', z=[1.0, 1.1]),
 'f03': FUR(heat=[.15, 0, .1, -.5], nolab=1, items=[ST('14 SEPTEMBER 2026', at=.2, x=1450, y=200, s=52), CT(500, 'EMPLOYEES', at=-.55, x=1450, y=640), I('txt', text='+ ABOUT 100 LABOUR HIRE', x=1450, y=760, s=34, f='Adv', ls=3, al='center', at=-.75)]),
 'f05': [(0, H('c_k014', 'An iron ore train near Whyalla · photo 2012', z=[1.0, 1.08], items=[ST('MINES AND PORT: RUNNING', at=.3, x=1460, y=190, s=50)])), (.5, H('c_k013', 'An iron ore train on the Middleback Range line', z=[1.0, 1.08]))],
 'f07': [(0, H('c_k078', 'Whyalla from Hummock Hill · July 2026', z=[1.0, 1.08], items=[ST('10 DECEMBER 2026', at=.2, x=1500, y=190, s=56)])),
         (.55, dict(type='type', lines=['PREFERRED BUYER', 'M RESOURCES'], s=90, step=.6, hl=1, img='c_k078', at=.1, tag='PRIME MINISTER OF AUSTRALIA, MEDIA RELEASE, 10 DECEMBER 2026'))],
 'f08': H('c_k049', 'The port at Whyalla · photo 2010', z=[1.0, 1.08], items=[ST('BLUESCOPE · RIGHT TO MATCH', at=-.5, x=1440, y=190, s=50)]),
 'f09': ACT(renamed=1, renAt=0, items=[ST('TERMS UNDER NEGOTIATION', at=-.5, x=1440, y=800, s=50, rot=4, c='#a8321f')]),
 # ── close ──
 'z01': [(0, H('c_k079', 'Whyalla from Hummock Hill · July 2026', z=[1.0, 1.08])), (.45, H('c_k073', 'Whyalla from Hummock Hill · July 2026', z=[1.0, 1.1], items=[ST('1978', at=-.5, x=520, y=220, s=80), ST('2016', at=-.65, x=960, y=260, s=80, seed=2, rot=2), ST('2025', at=-.8, x=1400, y=220, s=80, seed=3)]))],
 'z02': dict(type='ledger', rows=5, done=[1, 2, 3, 4], now=5, nowAt=-.82),
 'z03': TALLY(['THE SHIPYARD', 'THE BLAST FURNACE', 'THE ROLLING MILL', 'THE COKE OVENS', 'THE MINES AT IRON KNOB'], 's_b77411', at0=.8, step=.6),
 'z04': H('c_k071', 'Whyalla and its steelworks, from Hummock Hill · July 2026', z=[1.04, 1.12], items=[ST('NEXT · GWALIA, WA', at=-.5, x=1500, y=190, s=56)]),
}
# ── timeline ──
scenes, subs, voice, cues = [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(max(.05, vt - t0 + (v if v >= 0 else -v * d)), 3)
def norm(w): return re.sub(r"[^a-z0-9]", '', w.lower())
def caption_times(lid, caps, vt, d):
    """start of each caption line = the start of the word it begins with (whisper timings); fallback: share of characters"""
    W = WORDS.get(lid) or []; tot = sum(len(s) for s in caps)
    if not W: a = vt; out = []
    else:
        cum = []; acc = 0; tw = sum(len(norm(w['w'])) or 1 for w in W)
        for w in W: cum.append(acc / tw); acc += len(norm(w['w'])) or 1
    out = []; c = 0
    for s in caps:
        f = c / tot; c += len(s)
        if W: j = min(range(len(W)), key=lambda i: abs(cum[i] - f)); out.append(vt + W[j]['a'] if out or j else vt + W[0]['a'])
        else: out.append(vt + d * f)
    end = vt + (W[-1]['b'] + .35 if W else d)
    return [(round(out[i], 3), round(out[i + 1] if i + 1 < len(out) else min(end, vt + d + .4), 3)) for i in range(len(out))]
t = 0.4; prev_ch = None; title_t = None
for l in L:
    lid, ch = l['id'], l['chapter']; d = DUR[lid]
    card_end = None
    if ch != prev_ch and ch in CH:   # chapter card, narrated over (Hershey v4 pace, 1 Jan 2027): first 2.0 s, line at 0.8 s; later 3.0 s, line at 1.6 s
        kicker, title, yr, place, st = CH[ch]; first = not any(x['type'] == 'tag' for x in scenes)
        add(dict(type='tag', kicker=kicker, title=title, year=yr, place=place, chap=ch, sp=.55 if first else .8, nofade=1 if first else 0, **st), t); cues.append(dict(k='card', t=round(t, 3)))
        if st.get('now'): cues.append(dict(k='verdict', t=round(t + .8, 3)))
        cl, lead = (2.0, .8) if first else (3.0, 1.6)
        card_end = t + cl; t += lead
    prev_ch = ch
    if l.get('card'):   # a quote card, read aloud
        c = l['card']; add(dict(type='vcard', q=c['q'], who=c['who'], role=c['role'], src=c['src'], img=VCARD_IMG.get(lid), va=VQ_LEAD, vd=d, line=lid), t)
        cues.append(dict(k='paper', t=round(t, 3))); voice.append(dict(id=lid, t=round(t + VQ_LEAD, 3), d=d, q=1)); t += VQ_LEAD + d + VQ_TAIL; continue
    vt = t
    if lid == 'h08': continue   # no "This is Works Town." at all (user, 1 Jan 2027: Hershey v4 opening): the cold open ends on its own hook line, then the 2-s chapter 1 card
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    shots = sh if isinstance(sh, list) else [(0, sh)]
    for fi, (fr, one) in enumerate(shots):
        if one.get('cont'):
            last = scenes[-1]
            for it in one.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
            continue
        sc = copy.deepcopy(one); sc['line'] = lid; st0 = max(0.0, vt - .25) if fi == 0 else vt + fr * d
        if card_end: st0 = max(st0, card_end + (1.2 if fi else 0))
        sc['vd'] = d - (st0 - vt) if fi else d
        if ch in CHIP: sc['chip'] = CHIP[ch]
        if scenes and scenes[-1]['type'] == 'tag': sc['chipIn'] = 1
        for key in ('nowAt',):
            if key in sc and sc[key] < 0: sc[key] = rel(sc[key], vt, st0, d)
        if 'q' in sc: sc['q'] = [rel(v, vt, st0, d) for v in sc['q']]
        for it in sc.get('items', []):
            if it.get('at', .4) < 0: it['at'] = rel(it['at'], vt, st0, d) if fi == 0 else round(-it['at'] * sc['vd'], 3)
        if sc['type'] == 'furnace' and sc.get('heat'):
            h0, h1, a, b = sc['heat']; sc['heat'] = [h0, h1, rel(a, vt, st0, d) if a < 0 else a, rel(b, vt, st0, d) if b < 0 else b]
        if sc['type'] == 'map' and sc.get('on', .3) < 0: sc['on'] = rel(sc['on'], vt, st0, d)
        last = add(sc, st0)
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        for (a, b), s in zip(caption_times(lid, l['subs'], vt, d), l['subs']): subs.append(dict(t0=a, t1=b, text=s))
    t = vt + d + (QGAP if lid in QUIET else GAP) + PAUSE.get(lid, 0)
end = add(dict(type='end', img='c_k079', grade='m'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
for i in range(len(subs) - 1): subs[i]['t1'] = min(subs[i]['t1'], subs[i + 1]['t0'])
CREDITS = ["This Australian Town's Furnace Burned for 60 Years. Then It Stopped.",
           'PHOTOGRAPHS · STATE LIBRARY OF SOUTH AUSTRALIA (OUT OF COPYRIGHT) · SA STATE GOVERNMENT PHOTOGRAPHER (CC0)',
           'SAM HOOD, STATE LIBRARY OF NSW · ALLAN C. GREEN, STATE LIBRARY VICTORIA · AUSTRALIAN WAR MEMORIAL (PUBLIC DOMAIN)',
           'CALISTEMON · BAHNFREND · KAARENMAX19 · UCL ENGINEERING · ADAM JENKINS · MEL TURNER · STEPHEN EDMONDS',
           '(CC BY / CC BY-SA / CC0 / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'MAPS · NATURAL EARTH (PUBLIC DOMAIN) · DRAWINGS AND DIAGRAMS: ILLUSTRATIVE',
           'SOURCES · SA LEGISLATION · THE CONVERSATION (PETER STANLEY, 2017) · INDAILY · KORDAMENTHA · PRIME MINISTER OF AUSTRALIA',
           'ROY KRIEGLER, WORKING FOR THE COMPANY (1980) · ABC AUSTRALIAN STORY (2018) · REUTERS · STEELORBIS',
           'WE ACKNOWLEDGE THE BARNGARLA PEOPLE, TRADITIONAL OWNERS OF THE COUNTRY IN THIS FILM,',
           'AND PAY OUR RESPECTS TO THEIR ELDERS, PAST AND PRESENT.']
film = dict(need=[], dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'print', 'pair') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] == 'ledger' and s.get('now'): cues.append(dict(k='verdict', t=round(s['t0'] + s['nowAt'], 3)))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line'), chapter=s.get('chap')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
long = [(s.get('line'), s['type'], round(s['t1'] - s['t0'], 1)) for s in scenes if s['type'] in ('hero', 'print') and s['t1'] - s['t0'] > 7.5]
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, no title card')
print('stills over 7.5 s:', long)
for s in scenes:
    if s['type'] == 'tag': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['kicker']} · {s['title']} · {s['year']}")
