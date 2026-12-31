// ── this episode's motion graphics: Whyalla, "five promises" ──
// The PROMISE LEDGER (every chapter card: a bone ledger sheet with five numbered clauses; the previous clause is stamped KEPT / BROKEN as the
// story moves on, the new clause types in), the blast furnace in section (charge, hot blast, the hearth's glow: lit in 1941 and 1965, cold in 2026),
// Spencer Gulf maps (the 1901 tramway, ore ships to Port Pirie and Newcastle, the Morgan pipeline), the slipway (HMAS Whyalla, the ships, the last
// launch), the ship carried 2 km inland, brass tally tags for the jobs, the 1958 Act's title page, a population gauge. Spliced into index.html.
const ORE = '#9a4527', ORE2 = '#c2643a', STEEL = '#7f8589', HOT = '#f39a3a', KEPTC = '#2e6b3f', BROKEC = '#a8321f', OPENC = '#5d5040';
const LEDGER = [ ['SHIP THE ORE', '1901', 'KEPT', KEPTC], ['BUILD THE SHIPS', '1941', 'BROKEN · 1978', BROKEC], ['A STEELWORKS FOR THE ORE', '1958', 'KEPT · TO 2000', KEPTC],
  ['THE TOWN THAT SAVED ITSELF', '2017', 'BROKEN', BROKEC], ['MAKE STEEL AGAIN', '2026', 'NOT DECIDED', OPENC] ];
function wrapLines(s, o, maxW) { const ws = s.split(' '), out = []; let cur = '';
  for (const w of ws) { const t = cur ? cur + ' ' + w : w; if (measure(t, o) > maxW && cur) { out.push(cur); cur = w; } else cur = t; } if (cur) out.push(cur); return out; }
function emberGround(t, k = 1) {   // coal ground with a faint furnace glow low in the frame
  ground(); const g = x.createRadialGradient(W * .3, H + 120, 40, W * .3, H + 120, 900); g.addColorStop(0, `rgba(190,90,40,${.16 * k})`); g.addColorStop(1, 'rgba(190,90,40,0)');
  x.fillStyle = g; x.fillRect(0, 0, W, H); x.save(); x.globalAlpha = .05; x.fillStyle = GRAIN[Math.floor(t * 12) % 6]; x.fillRect(0, 0, W, H); x.restore(); }
// the ledger sheet; o: rows visible, done (rows already stamped), now (row stamped at tNow), cur (row typing from tCur), dim others
function ledger(t, X, Y, w, o) {
  const rowH = 132, h = 150 + 5 * rowH + 40;
  x.save(); x.translate(X + w / 2, Y + h / 2); x.rotate((o.rot ?? -1.1) * Math.PI / 180); x.translate(-w / 2, -h / 2);
  x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; paperCard(0, 0, w, h, t); x.shadowBlur = 0;
  txt('WHYALLA · THE PROMISES', 48, 74, { s: 26, f: 'Adv', ls: 6, c: C.ink }); hair(48, 100, w - 48, 100, '#b9ab8e', 2); hair(48, 106, w - 48, 106, '#b9ab8e', 1);
  for (let i = 0; i < 5; i++) {
    const y = 150 + i * rowH, n = i + 1, vis = n <= (o.rows ?? 5); hair(48, y + rowH - 18, w - 48, y + rowH - 18, '#d3c7ad', 1);
    x.save(); x.globalAlpha *= vis ? 1 : .35; x.fillStyle = vis ? C.tagb : '#cdbf9f'; x.beginPath(); x.arc(84, y + 46, 26, 0, 7); x.fill();
    txt(String(n), 84, y + 56, { s: 30, f: 'Adv', c: vis ? '#3a2b16' : '#a89878', al: 'center' }); x.restore();
    if (!vis) continue;
    const [title, yr, verdict, col] = LEDGER[i]; let shown = title, a = 1;
    if (o.cur === n) { const k = seg(t, o.tCur, o.tCur + 1.1); shown = title.slice(0, Math.round(title.length * k)); }
    else if (o.hl && o.hl !== n) a = .55;
    let fsz = 34; while (fsz > 22 && measure(title, { s: fsz, f: 'Adv', ls: 1 }) > w - 132 - 290) fsz -= 1;
    x.save(); x.globalAlpha *= a; txt(shown, 132, y + 58, { s: fsz, f: 'Adv', ls: 1, c: C.ink, id: 'lg' + n });
    if (o.cur !== n || t > o.tCur + 1.1) txt(yr, 134, y + 94, { s: 20, f: 'Mono', w: 600, ls: 2, c: C.ink2 }); x.restore();
    const stampT = (o.done || []).includes(n) ? -99 : o.now === n ? o.tNow : null;
    if (stampT != null) stamp(verdict, w - 150, y + 62, t, stampT, { s: verdict.length > 8 ? 22 : 32, c: col, rot: -7 + (n % 2) * 3, seed: n, box: true });
  }
  x.restore();
}
function sTag(t, s) {   // chapter card, silent: the promise ledger
  const l = t - s.t0, sp = s.sp ?? 1; emberGround(t);
  const k = eo(seg(l, 0, .7 * sp)); x.save(); x.translate(0, (1 - k) * 40); x.globalAlpha = k;
  ledger(t, 1010, 110, 800, { rows: s.rows, done: s.done, now: s.now, tNow: s.t0 + .8, cur: s.cur, tCur: s.t0 + (s.now ? 1.6 : 1.0) * sp, hl: s.hl }); x.restore();
  const t0 = s.t0 + .35 * sp; drop(s.kicker, 120, 330, t, t0, { s: 40, ls: 6, c: C.brass, id: 'tk' });
  const tl = wrapLines(s.title, { s: 92, f: 'Adv' }, 800); tl.forEach((ln, i) => drop(ln, 116, 450 + i * 104, t, t0 + (.35 + i * .15) * sp, { s: 92, c: C.cream, id: 'tt' + i }));
  drop(s.year, 120, 450 + tl.length * 104 + 40, t, t0 + .8 * sp, { s: 60, ls: 4, c: C.brass, id: 'ty' });
  txt(s.place, 122, 450 + tl.length * 104 + 100, { s: 24, f: 'Mono', w: 600, ls: 3, c: C.dim, a: seg(l, 1.4 * sp, 2.0 * sp), id: 'tp' });
}
function chip(t, s) {   // top right for the whole chapter
  if (!s.chip) return; const [a, b] = s.chip, k = s.chipIn ? seg(t, s.t0 + .3, s.t0 + .9) : 1, w = measure(a, { s: 18, f: 'Adv', ls: 3 }) + 120;
  x.save(); x.globalAlpha *= k * .92; shade(W - w - 40, 30, w, 50, .82); x.fillStyle = C.tagb; x.beginPath(); x.arc(W - w - 14, 55, 9, 0, 7); x.fill();
  txt(a, W - w, 62, { s: 18, f: 'Adv', ls: 3, c: C.cream }); txt(b, W - 58, 62, { s: 18, f: 'Adv', ls: 2, c: C.brass, al: 'right' }); x.restore();
}
function sLedger(t, s) {   // the ledger as a narrated scene (cold open, close)
  emberGround(t, .6); const k = eo(seg(t, s.t0, s.t0 + .6));
  x.save(); x.globalAlpha = k; const z = lerp(1, 1.04, LK(t, s)); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  ledger(t, 560, 70, 800, { rows: s.rows, done: s.done, now: s.now, tNow: AT(s, s.nowAt), cur: 0, rot: .8 }); x.restore();
  if (s.q) for (let i = 0; i < 5; i++) { const a0 = AT(s, s.q[i]); if (t > a0) { x.save(); x.globalAlpha = seg(t, a0, a0 + .3); txt('?', 1290, 70 + 150 + i * 132 + 64, { s: 46, f: 'Adv', c: OPENC, al: 'center' }); x.restore(); } }
  items(t, s, s.items);
}

// ── maps: Spencer Gulf (Natural Earth, public domain) ──
function proj(v) { return ([lo, la]) => [lerp(v[4], v[6], (lo - v[0]) / (v[2] - v[0])), lerp(v[7], v[5], (la - v[1]) / (v[3] - v[1]))]; }
function landPath(rings, P) { x.beginPath(); for (const r of rings) { r.forEach((p, i) => { const [a, b] = P(p); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.closePath(); } }
function pathLen(Q) { const L = [0]; for (let i = 1; i < Q.length; i++) L.push(L[i - 1] + Math.hypot(Q[i][0] - Q[i - 1][0], Q[i][1] - Q[i - 1][1])); return L; }
function partial(Q, L, k) { const tot = L[L.length - 1] * k; x.beginPath(); x.moveTo(Q[0][0], Q[0][1]); let end = Q[0];
  for (let i = 1; i < Q.length; i++) { if (L[i] <= tot) { x.lineTo(Q[i][0], Q[i][1]); end = Q[i]; } else { const f = (tot - L[i - 1]) / (L[i] - L[i - 1]); end = [lerp(Q[i - 1][0], Q[i][0], f), lerp(Q[i - 1][1], Q[i][1], f)]; x.lineTo(end[0], end[1]); break; } } return end; }
function dot(a, b, k, hl, nm, o = {}) { if (k <= 0) return; x.save(); x.globalAlpha = k; x.fillStyle = hl ? C.brass : C.cream; x.beginPath(); x.arc(a, b, hl ? 11 : 7, 0, 7); x.fill();
  if (hl) { x.strokeStyle = C.brass; x.lineWidth = 2; x.beginPath(); x.arc(a, b, 20, 0, 7); x.stroke(); }
  if (nm) txt(nm, a + (o.dx ?? 22), b + (o.dy ?? 9), { s: o.s || 26, f: 'Adv', ls: 3, c: hl ? C.brass : C.cream, al: o.al || 'left', sh: 'rgba(0,0,0,.9)', id: 'pl' + nm }); x.restore(); }
const PL = { wy: [137.575, -33.035], ik: [137.153, -32.731], ib: [137.155, -32.995], pp: [138.017, -33.186], pa: [137.766, -32.493], mo: [139.668, -34.031], ad: [138.6, -34.93], nc: [151.78, -32.93], pl: [137.79, -32.99], br: [153.03, -27.47] };
const TRAM = [[137.153, -32.731], [137.21, -32.79], [137.3, -32.86], [137.4, -32.93], [137.5, -32.99], [137.575, -33.035]];
const SEA1 = [[137.6, -33.04], [137.8, -33.1], [137.98, -33.17], [138.017, -33.186]];
const EAST = [[137.6, -33.06], [137.4, -34.2], [137.0, -35.3], [138.5, -36.2], [140.6, -38.3], [143.5, -39.2], [146.4, -39.4], [148.6, -38.2], [150.2, -37.4], [150.9, -35.5], [151.4, -33.9], [151.78, -32.93]];
const PIPE = [[139.668, -34.031], [139.25, -33.78], [138.7, -33.42], [138.3, -33.0], [138.0, -32.7], [137.766, -32.493], [137.66, -32.7], [137.575, -33.035]];
const MURRAY = [[140.95, -34.08], [140.5, -34.18], [140.0, -34.17], [139.67, -34.03], [139.5, -34.2], [139.35, -34.5], [139.3, -35.0], [139.15, -35.3]];
const VIEWS = { gulf: [136.25, -33.75, 138.75, -32.25], wide: [135.9, -35.3, 140.3, -32.0], aus: [111, -44.5, 156, -9.5] };
function fitView(b) { const cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2, k = Math.cos(cy * Math.PI / 180), sx = 1920 / ((b[2] - b[0]) * k), sy = 1080 / (b[3] - b[1]), s = Math.min(sx, sy) * .92;
  const hw = 960 / (s * k), hh = 540 / s; return [cx - hw, cy - hh, cx + hw, cy + hh, 0, 0, 1920, 1080]; }
function sMap(t, s) {
  const l = t - s.t0, v = fitView(VIEWS[s.view] || VIEWS.gulf), P = proj(v), z = lerp(1, 1.05, eio(LK(t, s)));
  x.save(); x.fillStyle = C.sea; x.fillRect(0, 0, W, H); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  landPath(s.view === 'aus' ? MAP.world : MAP.local, P); x.fillStyle = C.land; x.fill(); x.strokeStyle = '#4a4134'; x.lineWidth = 2; x.stroke();
  const on = AT(s, s.on ?? .3), go = k => seg(l, on - s.t0 + k, on - s.t0 + k + (s.dur || 3.2));
  const D = (k, nm, a, hl, o) => { const [px, py] = P(PL[k]); dot(px, py, a, hl, nm, o); return [px, py]; };
  if (s.view !== 'aus') {
    const [gx, gy] = P([137.72, -33.55]); txt('SPENCER GULF', gx, gy, { s: 30, it: 1, c: '#7f8a8f', al: 'center', a: seg(l, .2, .8) });
    if (s.view === 'gulf') { const [mx, my] = P([137.13, -32.9]); txt('MIDDLEBACK RANGE', mx - 20, my, { s: 20, f: 'Mono', w: 600, ls: 3, c: C.dim, al: 'right', a: seg(l, .5, 1) }); }
  }
  if (s.mode === 'place') {
    const [bx, by] = P([136.85, -33.25]); txt('BARNGARLA COUNTRY', bx, by, { s: 34, f: 'Adv', ls: 10, c: C.tagb, al: 'center', a: seg(l, .3, 1.2), id: 'bc' });
    D('wy', 'WHYALLA', seg(l, .1, .5), 1); D('ik', 'IRON KNOB', seg(l, 1.6, 2), 0, { al: 'right', dx: -22 });
  }
  if (s.mode === 'tram') {
    const Q = TRAM.map(P), L = pathLen(Q), k = eio(go(0)); x.save(); x.strokeStyle = ORE2; x.lineWidth = 6; x.setLineDash([16, 8]); const e = partial(Q, L, k); x.stroke(); x.restore();
    D('ik', 'IRON KNOB', 1, 0, { al: 'right', dx: -22 }); D('wy', t > on + 3.4 ? 'HUMMOCK HILL' : '', seg(l, on - s.t0 + 3, on - s.t0 + 3.4), 1);
    if (k > 0 && k < 1) for (let i = 0; i < 3; i++) { x.fillStyle = i ? ORE : C.cream; x.fillRect(e[0] - 9 - i * 22, e[1] - 9, 18, 18); }
  }
  if (s.mode === 'ship') {
    D('ik', 'IRON KNOB', 1, 0, { al: 'right', dx: -22 }); x.save(); x.strokeStyle = ORE2; x.lineWidth = 5; x.setLineDash([16, 8]); const Q0 = TRAM.map(P); partial(Q0, pathLen(Q0), 1); x.stroke(); x.restore();
    D('wy', 'WHYALLA', 1, 1); D('pp', 'PORT PIRIE', seg(l, .3, .8), 0);
    const Q = SEA1.map(P), L = pathLen(Q), k = eio(go(0)); x.save(); x.strokeStyle = C.cream; x.lineWidth = 3; x.setLineDash([6, 10]); const e = partial(Q, L, k); x.stroke(); x.restore();
    if (k > 0 && k < 1) { x.fillStyle = C.cream; x.beginPath(); x.moveTo(e[0] + 16, e[1]); x.lineTo(e[0] - 12, e[1] - 7); x.lineTo(e[0] - 12, e[1] + 7); x.fill(); }
    const [px, py] = P(PL.pp); txt('LEAD SMELTERS · ORE USED AS FLUX', px - 10, py + 56, { s: 20, f: 'Mono', w: 600, ls: 2, c: C.dim, al: 'center', a: seg(l, on - s.t0 + 2.6, on - s.t0 + 3.2) });
  }
  if (s.mode === 'east') {
    const Q = EAST.map(P), L = pathLen(Q), k = eio(go(0)); x.save(); x.strokeStyle = ORE2; x.lineWidth = 4; x.setLineDash([12, 9]); const e = partial(Q, L, k); x.stroke(); x.restore();
    D('wy', 'WHYALLA', 1, 1, { al: 'right', dx: -26 }); D('nc', 'NEWCASTLE', seg(l, on - s.t0 + s.dur - .4, on - s.t0 + s.dur), 1);
    if (k > 0 && k < 1) { x.fillStyle = C.cream; x.beginPath(); x.arc(e[0], e[1], 8, 0, 7); x.fill(); }
  }
  if (s.mode === 'pipe') {
    x.save(); x.strokeStyle = '#4f6f80'; x.lineWidth = 4; const QM = MURRAY.map(P); x.beginPath(); QM.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.stroke(); x.restore();
    const [rx, ry] = P([140.35, -34.32]); txt('RIVER MURRAY', rx, ry, { s: 20, f: 'Mono', w: 600, ls: 2, c: '#7f9aa8', al: 'center' });
    const Q = PIPE.map(P), L = pathLen(Q), k = eio(go(0)); x.save(); x.strokeStyle = '#a8c4cf'; x.lineWidth = 7; x.lineCap = 'round'; partial(Q, L, k); x.stroke(); x.restore();
    D('mo', 'MORGAN', 1, 0, { dy: 34, dx: -10 }); D('pa', 'PORT AUGUSTA', seg(l, .4, .9), 0); D('wy', 'WHYALLA', 1, 1, { al: 'right', dx: -26 }); D('ad', 'ADELAIDE', seg(l, .4, .9), 0);
    txt(num(Math.round(359 * k)) + ' KM', W - 120, 190, { s: 96, f: 'Adv', c: C.brass, al: 'right', sh: 'rgba(0,0,0,.9)', id: 'km' });
  }
  x.restore(); srcTag(s.view === 'aus' ? 'MAP: NATURAL EARTH (PUBLIC DOMAIN) · ROUTE APPROXIMATE' : 'MAP: NATURAL EARTH (PUBLIC DOMAIN) · ROUTES APPROXIMATE', 60, 1050, .8); items(t, s, s.items);
}

// ── the blast furnace in section (drawing, illustrative) ──
function heatAt(t, s) { if (!s.heat) return 1; const [h0, h1, a, b] = s.heat; return lerp(h0, h1, eio(seg(t, AT(s, a), AT(s, b)))); }
function sFurnace(t, s) {
  const l = t - s.t0, h = heatAt(t, s), cx = 760, z = lerp(1, 1.04, eio(LK(t, s)));
  emberGround(t, h * .8); x.save(); x.translate(cx, 560); x.scale(z, z); x.translate(-cx, -560);
  const prof = [[-120, 150], [-205, 560], [-205, 640], [-170, 780], [-170, 900]], R = prof.map(([a, b]) => [cx + a, b]), Lf = prof.map(([a, b]) => [cx - a, b]).reverse();
  const shell = () => { x.beginPath(); [...R, ...Lf].forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); };
  x.save(); shell(); x.lineWidth = 34; x.strokeStyle = '#3b3530'; x.stroke(); x.clip();   // brick lining, then the burden inside
  const per = 58, off = (l * 14 * h) % per;
  for (let y = 150 - per + off; y < 900; y += per) { x.fillStyle = ORE; x.fillRect(cx - 230, y, 460, per * .45); x.fillStyle = '#2a2521'; x.fillRect(cx - 230, y + per * .45, 460, per * .4); x.fillStyle = '#a9a291'; x.fillRect(cx - 230, y + per * .85, 460, per * .15); }
  const gz = x.createRadialGradient(cx, 720, 20, cx, 720, 300); gz.addColorStop(0, `rgba(255,190,90,${.95 * h})`); gz.addColorStop(.5, `rgba(240,110,40,${.6 * h})`); gz.addColorStop(1, 'rgba(120,40,10,0)');
  x.fillStyle = gz; x.fillRect(cx - 260, 450, 520, 460);
  const mg = x.createLinearGradient(0, 830, 0, 900); mg.addColorStop(0, h > .05 ? `rgba(255,${150 + 70 * h},60,${.3 + .7 * h})` : '#55504a'); mg.addColorStop(1, h > .05 ? `rgba(200,70,20,${.4 + .6 * h})` : '#3a3632');
  x.fillStyle = mg; x.fillRect(cx - 200, 836, 400, 70); if (h < .5) { x.fillStyle = `rgba(70,68,66,${(1 - h * 2) * .85})`; x.fillRect(cx - 230, 150, 460, 760); }
  x.restore(); shell(); x.lineWidth = 4; x.strokeStyle = '#8a8178'; x.stroke();
  x.fillStyle = '#2d2925'; x.fillRect(cx - 250, 900, 500, 26); x.fillRect(cx - 140, 120, 280, 34);   // hearth base, throat
  x.strokeStyle = '#6c655d'; x.lineWidth = 10; x.beginPath(); x.ellipse(cx, 690, 300, 26, 0, 0, 7); x.stroke();   // bustle pipe
  for (const sd of [-1, 1]) for (let i = 0; i < 2; i++) { const yy = 715 + i * 22; x.strokeStyle = '#6c655d'; x.lineWidth = 8; x.beginPath(); x.moveTo(cx + sd * 300, 690); x.lineTo(cx + sd * 188, yy); x.stroke();
    x.fillStyle = `rgba(255,${170 + 60 * h},90,${h})`; x.beginPath(); x.arc(cx + sd * 182, yy, 7, 0, 7); x.fill(); }
  x.strokeStyle = '#5a534b'; x.lineWidth = 6; x.beginPath(); x.moveTo(cx + 140, 135); x.lineTo(cx + 560, 900); x.stroke();   // skip incline
  if (h > .05) { const kk = (l * .12) % 1, px = lerp(cx + 540, cx + 160, kk), py = lerp(870, 160, kk); x.fillStyle = '#7a7168'; x.fillRect(px - 16, py - 12, 32, 22); }
  if (h > .3) for (let i = 0; i < 5; i++) { const ph = (l * .35 + i * .2) % 1, a = (1 - ph) * .18 * (h - .3) / .7; x.fillStyle = `rgba(160,150,140,${a})`; x.beginPath(); x.ellipse(cx + Math.sin(i * 3 + l) * 30, 110 - ph * 120, 40 + ph * 90, 22 + ph * 40, 0, 0, 7); x.fill(); }
  x.restore();
  const lab = (s1, yy, a0) => { const a = seg(l, a0, a0 + .5); hair(1010, yy - 8, 1150, yy - 8, `rgba(168,158,138,${a * .6})`, 1.5); txt(s1, 1170, yy, { s: 22, f: 'Mono', w: 600, ls: 3, c: C.dim, a, id: 'fl' + yy }); };
  if (!s.nolab) { lab('IRON ORE · COKE · LIMESTONE', 470, .4); lab('HOT BLAST', 712, .7); lab('HEARTH · MOLTEN IRON', 872, 1.0); }
  srcTag('DIAGRAM: ILLUSTRATIVE', 60, 1050, .8); items(t, s, s.items);
}

// ── the 1958 Act (drawing; title from SA legislation) ──
function sAct(t, s) {
  const l = t - s.t0; emberGround(t, .5); const k = eo(seg(l, 0, .6)), wd = 860, ht = 960, X = (W - wd) / 2 - (s.dx || 0), Y = 70 + (1 - k) * 60;
  x.save(); x.globalAlpha = k; x.translate(X + wd / 2, Y + ht / 2); x.rotate(1.2 * Math.PI / 180); x.scale(lerp(1, 1.03, LK(t, s)), lerp(1, 1.03, LK(t, s))); x.translate(-wd / 2, -ht / 2);
  x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; paperCard(0, 0, wd, ht, t); x.shadowBlur = 0;
  txt('SOUTH AUSTRALIA', wd / 2, 110, { s: 26, f: 'Adv', ls: 10, c: C.ink, al: 'center' }); hair(160, 140, wd - 160, 140, '#9d8f73', 2);
  const tt = s.renamed && l > (s.renAt ?? 0) ? ['WHYALLA STEEL WORKS', 'ACT, 1958'] : ["BROKEN HILL PROPRIETARY", "COMPANY'S STEEL WORKS", 'INDENTURE ACT, 1958'];
  tt.forEach((ln, i) => txt(ln, wd / 2, 230 + i * 62, { s: 46, f: 'Adv', c: C.ink, al: 'center', id: 'ac' + i }));
  txt('No. 28 of 1958', wd / 2, 230 + tt.length * 62 + 30, { s: 22, f: 'Mono', w: 600, c: C.ink2, al: 'center' });
  x.fillStyle = 'rgba(93,80,64,.22)'; const R = rnd(58); for (let i = 0; i < 12; i++) { const yy = 520 + i * 32, ww = (i % 4 === 3 ? .55 : .92) * (wd - 240); x.fillRect(120, yy, ww * (.85 + R() * .15), 9); }
  x.restore(); srcTag('DRAWING: ILLUSTRATIVE · ACT TITLE AND NUMBER: SA LEGISLATION', 60, 1050, .8); items(t, s, s.items);
}

// ── the slipway (drawing) ──
function hullPath(L, Hh, kind) { x.beginPath(); if (kind === 'corvette') { x.moveTo(-L / 2, -Hh); x.lineTo(L / 2 + 30, -Hh - 10); x.lineTo(L / 2 - 10, 0); x.lineTo(-L / 2 + 20, 0); x.closePath(); }
  else { x.moveTo(-L / 2, -Hh); x.lineTo(L / 2 + 16, -Hh); x.quadraticCurveTo(L / 2 + 6, -10, L / 2 - 20, 0); x.lineTo(-L / 2 + 30, 0); x.lineTo(-L / 2 - 4, -Hh * .5); x.closePath(); } }
function ship(X, Y, ang, kind, sc = 1, a = 1, name) { x.save(); x.translate(X, Y); x.rotate(ang); x.scale(sc, sc); x.globalAlpha *= a;
  const L = kind === 'corvette' ? 300 : 420, Hh = kind === 'corvette' ? 62 : 70; hullPath(L, Hh, kind); x.fillStyle = kind === 'corvette' ? '#8a8d8c' : '#5b3a2b'; x.fill(); x.strokeStyle = '#c9c1b2'; x.lineWidth = 2; x.stroke();
  x.fillStyle = '#b9b2a4'; if (kind === 'corvette') { x.fillRect(-40, -Hh - 46, 70, 46); x.fillRect(-10, -Hh - 80, 26, 34); x.fillRect(60, -Hh - 26, 50, 26); } else { x.fillRect(-L / 2 + 30, -Hh - 50, 80, 50); x.fillRect(-L / 2 + 60, -Hh - 80, 22, 30); }
  if (name) txt(name, 0, -18, { s: 20, f: 'Adv', ls: 2, c: '#efe6d2', al: 'center' }); x.restore(); }
function sSlip(t, s) {
  const l = t - s.t0; emberGround(t, .4); const wl = 760;
  x.fillStyle = '#121618'; x.fillRect(0, wl, W, H - wl); for (let i = 0; i < 6; i++) { x.strokeStyle = `rgba(120,140,150,${.12 + i * .02})`; x.lineWidth = 2; x.beginPath(); for (let px = 0; px < W; px += 20) x.lineTo(px, wl + 30 + i * 44 + Math.sin(px * .01 + l * 1.2 + i) * 4); x.stroke(); }
  const A = [200, 520], B = [1180, wl + 40], ang = Math.atan2(B[1] - A[1], B[0] - A[0]);
  x.strokeStyle = '#4d463e'; x.lineWidth = 14; x.beginPath(); x.moveTo(A[0] - 120, A[1] - 40); x.lineTo(B[0] + 80, B[1] + 26); x.stroke();
  x.fillStyle = '#2b2622'; x.beginPath(); x.moveTo(0, 470); x.lineTo(A[0] - 120, A[1] - 34); x.lineTo(B[0], wl); x.lineTo(0, wl); x.fill();
  const crane = (cx, h, a = 1) => { x.save(); x.globalAlpha *= a; x.strokeStyle = '#6a625a'; x.lineWidth = 5; x.beginPath(); x.moveTo(cx - 30, 600); x.lineTo(cx, 600 - h); x.lineTo(cx + 30, 600); x.moveTo(cx - 160, 600 - h); x.lineTo(cx + 220, 600 - h); x.moveTo(cx + 220, 600 - h); x.lineTo(cx + 220, 640 - h); x.stroke(); x.restore(); };
  const dimC = s.mode === 'last' ? 1 - .7 * seg(l, s.go + 4.5, s.go + 6.5) : 1; crane(420, 380, dimC); crane(820, 300, dimC);
  if (s.mode === 'count') {
    const n = Math.round(60 * eio(seg(l, .4, s.vd ? s.vd * .8 : 5))); for (let i = 0; i < n; i++) { const c = i % 15, r = Math.floor(i / 15); ship(1080 + c * 52, 150 + r * 64, 0, i < 4 ? 'corvette' : 'cargo', .1, 1); }
    txt(n >= 60 ? 'MORE THAN 60 SHIPS' : num(n), 1440, 470, { s: 52, f: 'Adv', ls: 3, c: C.brass, al: 'center', sh: 'rgba(0,0,0,.9)', id: 'sc' }); txt('1941 – 1978', 1440, 520, { s: 26, f: 'Mono', w: 600, ls: 3, c: C.dim, al: 'center' });
  } else {
    const kind = s.mode === 'first' ? 'corvette' : 'cargo', k = eio(seg(l, s.go ?? 1, (s.go ?? 1) + 3.2)), px = lerp(A[0] + 60, B[0] + 260, k), py = lerp(A[1] - 40, B[1] + 10, k), a2 = lerp(ang, 0, seg(k, .8, 1));
    const bob = k >= 1 ? Math.sin((l - (s.go ?? 1) - 3.2) * 2) * 4 : 0; ship(px, py + bob, a2, kind, s.mode === 'first' ? 1 : .9, 1, s.name);
    if (k > .82) { const sp = seg(l, (s.go ?? 1) + 2.6, (s.go ?? 1) + 4.2); for (let i = 0; i < 14; i++) { const an = -Math.PI * (.15 + .7 * i / 13), rr = 40 + sp * 160; x.strokeStyle = `rgba(220,225,228,${(1 - sp) * .6})`; x.lineWidth = 3; x.beginPath(); x.moveTo(B[0] + 120 + Math.cos(an) * 20, wl + 10 + Math.sin(an) * 20); x.lineTo(B[0] + 120 + Math.cos(an) * rr, wl + 10 + Math.sin(an) * rr * .6); x.stroke(); } }
  }
  srcTag('DRAWING: ILLUSTRATIVE', 60, 1050, .8); items(t, s, s.items);
}

// ── HMAS Whyalla carried 2 km inland (drawing, not to scale) ──
function sInland(t, s) {
  const l = t - s.t0; ground(); x.fillStyle = C.land; x.fillRect(0, 0, W, H);
  x.fillStyle = C.sea; x.beginPath(); x.moveTo(1500, 0); x.bezierCurveTo(1420, 300, 1580, 600, 1460, 1080); x.lineTo(W, 1080); x.lineTo(W, 0); x.fill(); x.strokeStyle = '#4a4134'; x.lineWidth = 3; x.stroke();
  const Q = [[1440, 560], [1300, 600], [1100, 620], [900, 610], [700, 640], [480, 660]], Lq = pathLen(Q), k = eio(seg(l, s.go ?? 1.2, (s.go ?? 1.2) + 4.5));
  x.save(); x.strokeStyle = '#5b5247'; x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); Q.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.stroke();
  x.strokeStyle = C.brass; x.lineWidth = 4; x.setLineDash([14, 10]); const e = partial(Q, Lq, k); x.stroke(); x.restore();
  const i2 = Math.min(Q.length - 1, Q.findIndex((p, i) => Lq[i] >= Lq[Lq.length - 1] * k) || 1), an = Math.atan2(Q[i2][1] - Q[Math.max(0, i2 - 1)][1], Q[i2][0] - Q[Math.max(0, i2 - 1)][0]);
  x.save(); x.translate(e[0], e[1]); x.rotate(an + Math.PI); x.fillStyle = '#9a9d9b'; x.beginPath(); x.moveTo(-60, -14); x.lineTo(50, -14); x.lineTo(74, 0); x.lineTo(50, 14); x.lineTo(-60, 14); x.closePath(); x.fill(); x.restore();
  txt('SLIPWAY · SHORE', 1440, 520, { s: 22, f: 'Mono', w: 600, ls: 3, c: C.dim, al: 'center' }); x.fillStyle = C.tagb; x.fillRect(420, 600, 120, 120);
  txt('WHYALLA MARITIME MUSEUM', 480, 770, { s: 24, f: 'Adv', ls: 3, c: C.cream, al: 'center', a: seg(l, (s.go ?? 1.2) + 4, (s.go ?? 1.2) + 4.6), id: 'mm' });
  const rk = seg(l, (s.go ?? 1.2) + 1, (s.go ?? 1.2) + 4.5); hair(480, 860, lerp(480, 1440, rk), 860, C.brass, 4); hair(480, 845, 480, 875, C.brass, 4); if (rk >= 1) hair(1440, 845, 1440, 875, C.brass, 4);
  txt('2 KM', 960, 920, { s: 52, f: 'Adv', ls: 4, c: C.brass, al: 'center', a: rk, id: 'km2' });
  srcTag('DRAWING: ILLUSTRATIVE, NOT TO SCALE', 60, 1050, .8); items(t, s, s.items);
}

// ── brass tally tags: the jobs ──
function sTally(t, s) {
  const l = t - s.t0; if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.04, 1.1, LK(t, s)), grade: 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .72); } else emberGround(t);
  hair(140, 300, W - 140, 300, '#4a453c', 6); const n = s.jobs.length, gap = (W - 360) / Math.max(1, n - 1);
  s.jobs.forEach((jb, i) => { const a0 = AT(s, s.at0 ?? .3) + i * (s.step ?? .55), X = 180 + i * gap;
    if (hangTag(X, 300, 64, 'No ' + (i + 1), t, a0, {})) wrapLines(jb, { s: 34, f: 'Adv', ls: 2 }, 300).forEach((ln, j) => txt(ln, X, 500 + j * 44, { s: 34, f: 'Adv', ls: 2, c: C.cream, al: 'center', a: seg(t, a0 + .2, a0 + .5), sh: 'rgba(0,0,0,.9)', id: 'jb' + i + j })); });
  srcTag(s.tag, 60, 58, .8); items(t, s, s.items);
}

// ── the town's people: a gauge ──
function sGauge(t, s) {
  const l = t - s.t0; if (s.img) { const [w, h] = fitBox(s.img, 1000, 700); print_(s.img, 820, 540 - h / 2, w, h, t, s.t0, { grade: 'b' }); }
  const X = 260, Y0 = 900, Y1 = 180, MAX = 40000, k = eio(seg(l, s.on ?? .6, (s.on ?? .6) + 2.4)), v = lerp(s.from, s.to, k), yv = lerp(Y0, Y1, v / MAX);
  x.fillStyle = '#1d1a16'; x.fillRect(X - 50, Y1 - 20, 100, Y0 - Y1 + 40); x.strokeStyle = '#6c655d'; x.lineWidth = 3; x.strokeRect(X - 50, Y1 - 20, 100, Y0 - Y1 + 40);
  const g = x.createLinearGradient(0, yv, 0, Y0); g.addColorStop(0, ORE2); g.addColorStop(1, ORE); x.fillStyle = g; x.fillRect(X - 40, yv, 80, Y0 - yv);
  for (let q = 0; q <= MAX; q += 10000) { const yy = lerp(Y0, Y1, q / MAX); hair(X + 54, yy, X + 80, yy, C.dim, 2); txt(num(q), X + 92, yy + 8, { s: 22, f: 'Mono', w: 600, c: C.dim }); }
  txt(s.label ? s.label : num(Math.round(v / 100) * 100), X + 92, yv - 26, { s: 56, f: 'Adv', c: C.brass, sh: 'rgba(0,0,0,.9)', id: 'gv' }); txt(s.sub || '', X + 92, yv + 18, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.cream, a: k, id: 'gs' });
  txt('PEOPLE IN WHYALLA', X - 50, Y0 + 70, { s: 24, f: 'Adv', ls: 4, c: C.cream }); srcTag(s.tag, 60, 58, .8); items(t, s, s.items);
}

// ── a quote card: the words, who said them, the source (the narrator reads them) ──
function sVCard(t, s) {
  const l = t - s.t0; if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.06, 1.12, LK(t, s)), grade: 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .74); }
  const lines = s.q, fs = 54, lh = 72, w = Math.max(...lines.map(q => measure(q, { s: fs, it: 1 })), 620) + 170, h = 150 + lines.length * lh + 150, X = (W - w) / 2, Y = (H - h) / 2 - 30;
  quoteCard({ q: lines, fs, who: s.who, role: s.role, src: s.src }, X, Y, w, seg(l, .2, .9), t);
}
