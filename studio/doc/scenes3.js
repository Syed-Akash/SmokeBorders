// The Last Word (brand "lastword", 5 Dec 2026): shots for a channel that reads real wills line by line.
//   will   : a page of the will on a desk; the narrator's line is highlighted as it is read
//   tree   : the family tree, drawn branch by branch, with who-gets-what tags and a red NOTHING stamp
//   ledger : "who gets what": amounts count up; a later ruling strikes an amount and writes the new one in
//   quote  : one sentence, big, with who said it and where it is recorded
// parts (sets): maltese (Trouble), mausoleum, skyline (Manhattan), bizjet
(function (G) {
  const K = G.SCENE_KIT, { clamp, lerp, io, o3, rnd, glow, cam, layer, TYPE, SERIF, BODY } = K, SH = G.SCENE_SHOTS, PARTS = G.SCENE_PARTS;
  const GOLD = '#c9a24a', CREAM = '#f3e7cf', INK = '#1c2230', RED = '#b3161c';
  let NOISE = null;
  function grain(c, W, H, a) {
    if (!NOISE) { NOISE = document.createElement('canvas'); NOISE.width = NOISE.height = 256; const k = NOISE.getContext('2d'), d = k.createImageData(256, 256);
      for (let i = 0; i < d.data.length; i += 4) { const v = Math.random() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255 } k.putImageData(d, 0, 0) }
    c.save(); c.globalAlpha = a; c.globalCompositeOperation = 'overlay'; const ox = (Math.random() * 256) | 0, oy = (Math.random() * 256) | 0;
    for (let x = -ox; x < W; x += 256) for (let y = -oy; y < H; y += 256) c.drawImage(NOISE, x, y); c.restore() }
  function vignette(c, W, H, a) { const g = c.createRadialGradient(W / 2, H / 2, H * .3, W / 2, H / 2, W * .75); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); c.fillStyle = g; c.fillRect(0, 0, W, H) }
  // a walnut desk under a warm lamp (cached: it never changes)
  let DESK = null;
  function desk(W, H) {
    if (DESK && DESK.width === W) return DESK;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
    const g = c.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#3a2516'); g.addColorStop(1, '#1a0f08'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    for (let i = 0; i < 140; i++) { const y = rnd(i) * H, a = .04 + rnd(i + 9) * .08; c.strokeStyle = `rgba(${rnd(i + 2) > .5 ? '255,210,160' : '0,0,0'},${a})`; c.lineWidth = 1 + rnd(i + 4) * 3;
      c.beginPath(); c.moveTo(-50, y); for (let x = 0; x <= W + 60; x += 60) c.lineTo(x, y + Math.sin(x / (180 + rnd(i) * 200) + i) * (6 + rnd(i + 7) * 14)); c.stroke() }
    // a fountain pen lying across the desk, bottom right
    c.save(); c.translate(W * .83, H * .86); c.rotate(-.55); c.fillStyle = 'rgba(0,0,0,.45)'; c.fillRect(-250, 14, 520, 34);
    const pg = c.createLinearGradient(0, -18, 0, 18); pg.addColorStop(0, '#2b2b2b'); pg.addColorStop(.5, '#0c0c0c'); pg.addColorStop(1, '#1d1d1d'); c.fillStyle = pg; c.beginPath(); c.roundRect(-250, -16, 380, 32, 16); c.fill();
    c.fillStyle = GOLD; c.fillRect(70, -16, 10, 32); c.fillRect(-180, -16, 6, 32); c.fillStyle = '#d8c48a'; c.beginPath(); c.moveTo(130, -12); c.lineTo(260, 0); c.lineTo(130, 12); c.closePath(); c.fill(); c.restore();
    const lg = c.createRadialGradient(W * .3, H * .15, 50, W * .3, H * .15, W * .9); lg.addColorStop(0, 'rgba(255,200,130,.28)'); lg.addColorStop(1, 'rgba(0,0,0,.55)'); c.fillStyle = lg; c.fillRect(0, 0, W, H);
    DESK = cv; return cv }
  function wrap(c, text, maxW) { const out = []; for (const para of String(text).split('\n')) { const ws = para.split(' '); let line = ''; for (const w of ws) { const t = line ? line + ' ' + w : w; if (c.measureText(t).width > maxW && line) { out.push(line); line = w } else line = t } out.push(line) } return out }

  // ---------- will ----------
  // S = {head: true|false (the title block), article: 'ARTICLE ONE', clause: 'F.', lines: ['...', ...] (paragraphs; '[...]' = skipped text),
  //      hl: [paragraph index, ...] highlighted in order from S.at (s) at S.rate words/s, sign: {name, date} (signature drawn), stamp, focus: 0-1 (where the page sits)}
  SH['will'] = (c, W, H, S) => {
    const u = S.u; c.drawImage(desk(W, H), 0, 0);
    const pw = 1080, mx = 120, tw = pw - mx - 90;
    c.save(); c.font = `400 31px ${TYPE}`;
    const paras = [].concat(S.lines || []).map(p => ({ p, L: p === '[...]' ? ['[ . . . ]'] : wrap(c, p, tw) }));
    let ph = 120 + (S.head ? 210 : 0) + (S.article ? 90 : 0) + paras.reduce((a, q) => a + q.L.length * 46 + 26, 0) + (S.sign ? 220 : 0) + 80; ph = Math.max(ph, 900);
    c.restore();
    const hl = [].concat(S.hl == null ? paras.map((_, i) => i).filter(i => paras[i].p !== '[...]') : S.hl), rate = S.rate || 2.6, at = S.at == null ? .8 : S.at;
    // when does each highlighted paragraph start / end (the narrator reads them in order)
    const sched = {}; let t0 = at; for (const i of hl) { const n = (paras[i] ? paras[i].p.split(' ').length : 0); sched[i] = [t0, t0 + n / rate]; t0 += n / rate + .3 }
    // the camera follows the paragraph being read
    let ys = [], y = 80 + (S.head ? 210 : 0) + (S.article ? 90 : 0); for (const q of paras) { ys.push(y); y += q.L.length * 46 + 26 }
    let cur = hl.find(i => u < sched[i][1]); if (cur == null) cur = hl[hl.length - 1];
    const focusY = (cur != null && ys[cur] != null ? ys[cur] + paras[cur].L.length * 23 : ph * .4), z = 1.0 + .07 * io(clamp(u / 12));
    const ty = H / 2 - focusY * z, tyC = Math.min(H * .12, Math.max(H - ph * z - 40, ty));
    c.save(); c.translate(W / 2 + Math.sin(u * .2) * 6, 0); c.translate(0, lerp(tyC + 40, tyC, io(clamp(u / 1.2)))); c.scale(z, z); c.rotate(S.tilt != null ? S.tilt : -.012);
    // paper
    c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(-pw / 2 + 22, 26, pw, ph); c.fillStyle = '#f4efe3'; c.fillRect(-pw / 2, 0, pw, ph);
    const pg = c.createLinearGradient(-pw / 2, 0, pw / 2, ph); pg.addColorStop(0, 'rgba(255,255,255,.25)'); pg.addColorStop(1, 'rgba(150,120,80,.18)'); c.fillStyle = pg; c.fillRect(-pw / 2, 0, pw, ph);
    c.strokeStyle = 'rgba(190,40,40,.55)'; c.lineWidth = 2; for (const dx of [mx - 30, mx - 22]) { c.beginPath(); c.moveTo(-pw / 2 + dx, 0); c.lineTo(-pw / 2 + dx, ph); c.stroke() }
    c.fillStyle = INK; c.textBaseline = 'alphabetic'; let yy = 80;
    if (S.head) { c.textAlign = 'center'; c.font = `700 34px ${SERIF}`; c.letterSpacing = '6px'; c.fillText('LAST WILL AND TESTAMENT', 0, yy + 30); c.font = `400 24px ${SERIF}`; c.fillText('OF', 0, yy + 80);
      c.font = `700 40px ${SERIF}`; c.fillText(S.testator || 'LEONA M. HELMSLEY', 0, yy + 140); c.letterSpacing = '0px'; c.fillRect(-160, yy + 170, 320, 2); yy += 210 }
    if (S.article) { c.textAlign = 'center'; c.font = `700 32px ${TYPE}`; c.letterSpacing = '4px'; c.fillText(S.article, 0, yy + 40); c.letterSpacing = '0px'; yy += 90 }
    c.textAlign = 'left'; c.font = `400 31px ${TYPE}`;
    paras.forEach((q, i) => {
      const y0 = ys[i]; let lineY = y0 + 34;
      if (i === 0 && S.clause) { c.font = `700 31px ${TYPE}`; c.fillText(S.clause, -pw / 2 + mx - 6 - c.measureText(S.clause).width - 12, lineY); c.font = `400 31px ${TYPE}` }
      const sc = sched[i], k = sc ? clamp((u - sc[0]) / Math.max(.3, sc[1] - sc[0])) : 0, total = q.L.reduce((a, l) => a + l.length, 0); let done = k * total;
      for (const l of q.L) {
        const lw = c.measureText(l).width, part = clamp(done / Math.max(1, l.length)); done -= l.length;
        if (sc && part > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(255,214,90,.8)'; c.fillRect(-pw / 2 + mx - 6, lineY - 30, (lw + 12) * io(part), 40); c.restore() }
        c.fillStyle = q.p === '[...]' ? 'rgba(28,34,48,.4)' : INK; c.fillText(l, -pw / 2 + mx, lineY); lineY += 46 }
    });
    if (S.sign) { const sy = y + 60, k = clamp((u - (S.sign.at || 1.5)) / 2.2); c.strokeStyle = INK; c.lineWidth = 2; c.beginPath(); c.moveTo(pw / 2 - 520, sy + 60); c.lineTo(pw / 2 - 90, sy + 60); c.stroke();
      c.save(); c.beginPath(); c.rect(pw / 2 - 520, sy - 40, 430 * k, 110); c.clip(); c.font = `italic 400 64px ${SERIF}`; c.fillStyle = '#1a2a5a'; c.fillText(S.sign.name || 'Leona M. Helmsley', pw / 2 - 500, sy + 46); c.restore();
      c.font = `400 24px ${TYPE}`; c.fillStyle = INK; c.fillText(S.sign.date || '', pw / 2 - 520, sy + 100) }
    if (S.stamp) { const k = clamp((u - (S.stampAt || 2)) / .25); if (k > 0) { c.save(); c.translate(pw * .2, (ys[S.stampOn || 0] || 300) + 40); c.rotate(-.16); c.scale(1.6 - .6 * k, 1.6 - .6 * k); c.globalAlpha = .82 * k; c.strokeStyle = RED; c.fillStyle = RED; c.lineWidth = 6; c.font = `700 54px ${BODY}`; const w = c.measureText(S.stamp).width + 50; c.strokeRect(-w / 2, -42, w, 84); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(S.stamp, 0, 2); c.restore() } }
    c.restore();
    vignette(c, W, H, .55); grain(c, W, H, .05);
    if (S.note) { c.save(); c.globalAlpha = .75 * clamp((u - .5) / .6); c.font = `italic 400 26px ${SERIF}`; c.fillStyle = CREAM; c.textAlign = 'left'; c.fillText(S.note, 60, H - 50); c.restore() }
  };

  // ---------- tree ----------
  // S = {nodes: [{id, name, sub, x, y (0-1), at, tag, tagCol, stamp, dim, focus}], links: [[from, to, at, kind ('child'|'marriage')]], title}
  SH['tree'] = (c, W, H, S) => {
    const u = S.u; c.fillStyle = '#120e0b'; c.fillRect(0, 0, W, H); glow(c, W * .5, H * .4, 900, '201,162,74', .08);
    for (let i = 0; i < 60; i++) { c.strokeStyle = `rgba(201,162,74,${.02 + rnd(i) * .02})`; c.lineWidth = 1; c.beginPath(); c.moveTo(0, rnd(i) * H); c.lineTo(W, rnd(i + 1) * H); c.stroke() }
    const N = {}; for (const n of S.nodes || []) N[n.id] = n;
    const fx = S.focus && N[S.focus] ? N[S.focus] : null, z = fx ? lerp(1, 1.35, io(clamp((u - (S.focusAt || 0)) / 1.4))) : 1 + .03 * clamp(u / 10);
    c.save(); if (fx) { c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W * lerp(.5, fx.x, io(clamp((u - (S.focusAt || 0)) / 1.4))), -H * lerp(.5, fx.y, io(clamp((u - (S.focusAt || 0)) / 1.4)))) } else { c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2) }
    if (S.title) { c.textAlign = 'center'; c.fillStyle = GOLD; c.font = `700 28px ${BODY}`; c.letterSpacing = '10px'; c.globalAlpha = clamp(u / .6); c.fillText(S.title, W / 2, 90); c.letterSpacing = '0px'; c.globalAlpha = 1 }
    for (const [a, b, at, kind] of S.links || []) { const A = N[a], B = N[b]; if (!A || !B) continue; const k = io(clamp((u - (at || 0)) / .7)); if (k <= 0) continue;
      c.strokeStyle = GOLD; c.lineWidth = 3; c.globalAlpha = .9;
      if (kind === 'marriage') { for (const d of [-5, 5]) { c.beginPath(); c.moveTo(W * A.x, H * A.y + d); c.lineTo(W * lerp(A.x, B.x, k), H * A.y + d); c.stroke() } }
      else { const xa = W * A.x, ya = H * A.y + 62, xb = W * B.x, yb = H * B.y - 62, ym = (ya + yb) / 2; const pts = [[xa, ya], [xa, ym], [xb, ym], [xb, yb]]; let L = 0; const seg = []; for (let i = 1; i < 4; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); L += d }
        let left = L * k; c.beginPath(); c.moveTo(xa, ya); for (let i = 1; i < 4 && left > 0; i++) { const f = Math.min(1, left / seg[i - 1]); c.lineTo(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)); left -= seg[i - 1] } c.stroke() }
      c.globalAlpha = 1 }
    for (const n of S.nodes || []) { const k = o3(clamp((u - (n.at || 0)) / .5)); if (k <= 0) continue; const x = W * n.x, y = H * n.y, w = n.w || 300, h = 110;
      c.save(); c.globalAlpha = k * (n.dim ? .45 : 1); c.translate(x, y + (1 - k) * 20);
      c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(-w / 2 + 8, -h / 2 + 10, w, h); c.fillStyle = '#f1e6cf'; c.fillRect(-w / 2, -h / 2, w, h); c.strokeStyle = GOLD; c.lineWidth = 4; c.strokeRect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12);
      c.fillStyle = '#1e140c'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `700 ${n.big ? 40 : 34}px ${SERIF}`; c.fillText(n.name, 0, n.sub ? -14 : 0);
      if (n.sub) { c.font = `400 22px ${BODY}`; c.fillStyle = '#6a5440'; c.fillText(n.sub, 0, 26) }
      if (n.tag) { const tk = o3(clamp((u - (n.tagAt || n.at || 0) - .3) / .4)); if (tk > 0) { c.globalAlpha = k * tk; c.font = `700 30px ${BODY}`; const tw = c.measureText(n.tag).width + 40; c.fillStyle = n.tagCol || '#2f6b3a'; c.beginPath(); c.roundRect(-tw / 2, h / 2 + 14, tw, 50, 25); c.fill(); c.fillStyle = '#fff'; c.fillText(n.tag, 0, h / 2 + 40) } }
      if (n.stamp) { const sk = clamp((u - (n.stampAt || 2)) / .22); if (sk > 0) { c.globalAlpha = .9 * sk; c.rotate(-.14); c.scale(1.7 - .7 * sk, 1.7 - .7 * sk); c.strokeStyle = RED; c.fillStyle = RED; c.lineWidth = 5; c.font = `700 40px ${BODY}`; const sw = c.measureText(n.stamp).width + 36; c.strokeRect(-sw / 2, -30, sw, 60); c.fillText(n.stamp, 0, 2) } }
      c.restore() }
    c.restore(); vignette(c, W, H, .6); grain(c, W, H, .05);
  };

  // ---------- ledger ----------
  // S = {title, rows: [{who, note, amount (number), at, now (new amount), nowAt, hl, word ('Nothing' instead of a number)}], total}
  const money = v => '$' + Math.round(v).toLocaleString('en-US');
  SH['ledger'] = (c, W, H, S) => {
    const u = S.u; c.drawImage(desk(W, H), 0, 0);
    const rows = S.rows || [], pw = 1400, ph = 200 + rows.length * 104 + 60;
    c.save(); c.translate(W / 2, H / 2 - ph / 2 + 10 + (1 - io(clamp(u / .8))) * 30); c.rotate(-.006); const z = 1 + .03 * clamp(u / 10); c.scale(z, z);
    c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(-pw / 2 + 20, 24, pw, ph); c.fillStyle = '#eef0e2'; c.fillRect(-pw / 2, 0, pw, ph);
    c.strokeStyle = 'rgba(60,120,90,.35)'; c.lineWidth = 2; for (let y = 150; y < ph - 20; y += 52) { c.beginPath(); c.moveTo(-pw / 2 + 20, y); c.lineTo(pw / 2 - 20, y); c.stroke() }
    c.strokeStyle = 'rgba(190,50,50,.5)'; for (const x of [-pw / 2 + 90, pw / 2 - 420]) { c.beginPath(); c.moveTo(x, 20); c.lineTo(x, ph - 20); c.stroke() }
    c.fillStyle = '#1e2a22'; c.textAlign = 'center'; c.font = `700 40px ${SERIF}`; c.letterSpacing = '8px'; c.fillText(S.title || 'WHO GETS WHAT', 0, 88); c.letterSpacing = '0px';
    rows.forEach((r, i) => { const k = o3(clamp((u - (r.at || 0)) / .45)); if (k <= 0) return; const y = 190 + i * 104;
      c.save(); c.globalAlpha = k;
      if (r.hl) { const hk = io(clamp((u - (r.at || 0) - .4) / .6)); c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(255,214,90,.75)'; c.fillRect(-pw / 2 + 80, y - 44, (pw - 160) * hk, 84); c.restore() }
      c.textAlign = 'left'; c.fillStyle = '#1e2a22'; c.font = `700 38px ${SERIF}`; c.fillText(r.who, -pw / 2 + 120, y); if (r.note) { c.font = `400 24px ${BODY}`; c.fillStyle = '#5a6a5e'; c.fillText(r.note, -pw / 2 + 120, y + 32) }
      c.textAlign = 'right'; c.font = `700 44px ${TYPE}`;
      if (r.word) { c.fillStyle = RED; c.fillText(r.word, pw / 2 - 60, y + 6) }
      else { const v = (r.amount || 0) * io(clamp((u - (r.at || 0)) / 1.1)); c.fillStyle = '#1e2a22'; c.fillText(money(v), pw / 2 - 60, y + 6);
        if (r.now != null) { const sk = clamp((u - (r.nowAt || 3)) / .4); if (sk > 0) { const w = c.measureText(money(r.amount)).width; c.strokeStyle = RED; c.lineWidth = 6; c.beginPath(); c.moveTo(pw / 2 - 60, y - 10); c.lineTo(pw / 2 - 60 - w * sk, y - 14); c.stroke();
          const nk = o3(clamp((u - (r.nowAt || 3) - .4) / .4)); c.globalAlpha = k * nk; c.fillStyle = RED; c.font = `italic 700 40px ${SERIF}`; c.fillText(r.nowWord || money(r.now), pw / 2 - 60 - w - 40, y + 4) } } }
      c.restore() });
    c.restore(); vignette(c, W, H, .5); grain(c, W, H, .05);
  };

  // ---------- quote ----------
  // S = {text, who, where, hl: 'words to underline', bg: 'black'|'paper'}
  SH['quote'] = (c, W, H, S) => {
    const u = S.u, paper = S.bg === 'paper'; c.fillStyle = paper ? '#ece2c8' : '#0d0a08'; c.fillRect(0, 0, W, H); if (!paper) glow(c, W * .5, H * .45, 800, '201,162,74', .1);
    c.save(); const z = 1 + .04 * clamp(u / 8); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2);
    c.font = `italic 400 ${S.size || 72}px ${SERIF}`; const L = wrap(c, S.plain ? S.text : '“' + S.text + '”', W - 380), lh = (S.size || 72) * 1.25, y0 = H / 2 - L.length * lh / 2 + 20;
    const n = Math.floor(u * (S.speed || 30)); let left = n; c.textAlign = 'center'; c.fillStyle = paper ? '#2a1d12' : CREAM;
    L.forEach((l, i) => { c.fillText(l.slice(0, Math.max(0, left)), W / 2, y0 + i * lh); left -= l.length + 1 });
    const full = L.join(' ').length, done = clamp((n - full) / 20);
    if (S.hl && done > 0) { L.forEach((l, i) => { const j = l.indexOf(S.hl); if (j < 0) return; const before = c.measureText(l.slice(0, j)).width, w = c.measureText(S.hl).width, lw = c.measureText(l).width, x = W / 2 - lw / 2 + before;
      c.fillStyle = RED; c.fillRect(x, y0 + i * lh + 16, w * io(done), 6) }) }
    const a = o3(clamp((n - full) / 25)); c.globalAlpha = a; c.font = `700 30px ${BODY}`; c.letterSpacing = '6px'; c.fillStyle = GOLD; c.fillText((S.who || '').toUpperCase(), W / 2, y0 + L.length * lh + 50); c.letterSpacing = '0px';
    if (S.where) { c.font = `italic 400 30px ${SERIF}`; c.fillStyle = paper ? '#5a4632' : 'rgba(243,231,207,.7)'; c.fillText(S.where, W / 2, y0 + L.length * lh + 100) }
    c.restore(); vignette(c, W, H, .55); grain(c, W, H, .06);
  };

  // ---------- parts ----------
  // Trouble: a small white Maltese with a red bow. pose: sit | stand | walk | lie; old: cloudy eyes (2010); wag
  PARTS.maltese = (c, W, H, u, p) => {
    const s = (p.s || 1) * H / 1080, x = W * (p.x || .5) + (p.walk ? lerp(-1, 1, io(clamp(u / (p.walkDur || 6)))) * W * p.walk : 0), y = H * (p.y || .86), f = p.facing || 1, pose = p.pose || 'sit', old = p.old;
    const bob = pose === 'walk' || p.walk ? Math.abs(Math.sin(u * 9)) * 4 : Math.sin(u * 2) * 1.5, blink = (u % 3.7) > 3.55, wag = Math.sin(u * (old ? 4 : 11)) * (old ? .15 : .45);
    c.save(); c.translate(x, y); c.scale(s * f, s);
    c.fillStyle = 'rgba(0,0,0,.25)'; c.beginPath(); c.ellipse(0, 4, 120, 18, 0, 0, 7); c.fill();
    const fur = (cx, cy, rx, ry, n, seed) => { c.beginPath(); c.ellipse(cx, cy, rx, ry, 0, 0, 7); c.fill(); for (let i = 0; i < n; i++) { const a = i / n * 6.283, r = 8 + rnd(seed + i) * 10; c.beginPath(); c.arc(cx + Math.cos(a) * rx * .95, cy + Math.sin(a) * ry * .95, r, 0, 7); c.fill() } };
    const white = old ? '#e9e4da' : '#fbf8f2', shade = old ? '#cfc8ba' : '#e6dfd2';
    c.translate(0, -bob);
    // tail (a plume over the back)
    c.save(); c.translate(-70, pose === 'lie' ? -40 : -88); c.rotate(-.6 + wag); c.fillStyle = shade; fur(-10, -30, 26, 40, 10, 40); c.fillStyle = white; fur(-6, -34, 20, 32, 8, 50); c.restore();
    // legs
    c.fillStyle = shade; if (pose !== 'lie') for (const [lx, ph] of [[-55, 0], [-30, Math.PI], [35, Math.PI], [58, 0]]) { const st = pose === 'walk' || p.walk ? Math.sin(u * 9 + ph) * 10 : 0; c.beginPath(); c.roundRect(lx - 11 + st, pose === 'sit' && lx < 0 ? -40 : -55, 22, pose === 'sit' && lx < 0 ? 40 : 55, 10); c.fill() }
    // body (long silky coat that brushes the floor)
    c.fillStyle = shade; fur(0, pose === 'lie' ? -36 : pose === 'sit' ? -80 : -82, 92, pose === 'sit' ? 58 : 48, 18, 10); c.fillStyle = white; fur(4, pose === 'lie' ? -40 : pose === 'sit' ? -86 : -88, 84, pose === 'sit' ? 52 : 42, 16, 20);
    if (pose !== 'lie') { c.fillStyle = white; c.beginPath(); c.moveTo(-90, -70); for (let i = 0; i <= 12; i++) c.lineTo(-90 + i * 15, -18 + (i % 2) * 8 + Math.sin(u * 2 + i) * 2); c.lineTo(90, -70); c.fill() }
    // head
    const hx = pose === 'sit' ? 70 : 88, hy = pose === 'lie' ? -70 : pose === 'sit' ? -150 : -130, tilt = Math.sin(u * .7) * .08 + (p.tilt || 0);
    c.save(); c.translate(hx, hy); c.rotate(tilt);
    c.fillStyle = shade; fur(-22, 18, 22, 52, 9, 60); fur(30, 18, 22, 52, 9, 70);   // long ears
    c.fillStyle = white; fur(4, 0, 52, 46, 14, 80); fur(30, 18, 28, 22, 8, 90);   // head, muzzle
    c.fillStyle = '#c21d2a'; c.beginPath(); c.moveTo(-10, -44); c.lineTo(-34, -60); c.lineTo(-30, -30); c.closePath(); c.fill(); c.beginPath(); c.moveTo(-10, -44); c.lineTo(14, -62); c.lineTo(10, -30); c.closePath(); c.fill(); c.beginPath(); c.arc(-10, -44, 7, 0, 7); c.fill();   // the bow
    for (const ex of [-4, 26]) { if (blink) { c.strokeStyle = '#1a1210'; c.lineWidth = 3; c.beginPath(); c.moveTo(ex - 7, -2); c.lineTo(ex + 7, -2); c.stroke() } else { c.fillStyle = old ? '#8f9aa6' : '#120c0a'; c.beginPath(); c.arc(ex, -2, 8, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.85)'; c.beginPath(); c.arc(ex + 2.5, -5, 2.6, 0, 7); c.fill() } }
    c.fillStyle = '#120c0a'; c.beginPath(); c.ellipse(46, 14, 8, 6, 0, 0, 7); c.fill();   // nose
    if (!old && (p.pant || pose === 'walk')) { c.fillStyle = '#e27a8a'; c.beginPath(); c.ellipse(36, 38 + Math.sin(u * 8) * 2, 7, 11, 0, 0, 7); c.fill() }
    c.restore(); c.restore();
  };
  // a classical mausoleum (Sleepy Hollow): steps, four columns, a pediment with the name, a stained-glass skyline in the door
  PARTS.mausoleum = (c, W, H, u, p) => {
    const s = (p.s || 1) * H / 1080, x = W * (p.x || .5), y = H * (p.y || .84); c.save(); c.translate(x, y); c.scale(s, s);
    c.fillStyle = 'rgba(0,0,0,.3)'; c.beginPath(); c.ellipse(0, 10, 520, 40, 0, 0, 7); c.fill();
    const stone = c.createLinearGradient(-400, -600, 400, 0); stone.addColorStop(0, '#d9d3c6'); stone.addColorStop(1, '#9e9789'); c.fillStyle = stone;
    for (let i = 0; i < 3; i++) c.fillRect(-460 + i * 20, -40 - i * 30, 920 - i * 40, 30);   // steps
    c.fillRect(-380, -520, 760, 430);   // walls
    c.fillStyle = '#c9c2b4'; c.beginPath(); c.moveTo(-430, -520); c.lineTo(0, -700); c.lineTo(430, -520); c.closePath(); c.fill(); c.fillStyle = '#b0a999'; c.fillRect(-430, -540, 860, 30);
    c.fillStyle = '#5a5448'; c.font = `700 52px ${SERIF}`; c.textAlign = 'center'; c.letterSpacing = '14px'; c.fillText(p.name || 'HELMSLEY', 0, -455); c.letterSpacing = '0px';
    for (const cx of [-300, -150, 150, 300]) { const g = c.createLinearGradient(cx - 30, 0, cx + 30, 0); g.addColorStop(0, '#a8a193'); g.addColorStop(.5, '#ecE6d8'); g.addColorStop(1, '#9a9385'); c.fillStyle = g; c.fillRect(cx - 30, -430, 60, 340); c.fillStyle = '#b8b1a3'; c.fillRect(cx - 40, -440, 80, 18); c.fillRect(cx - 40, -100, 80, 14) }
    // the door: stained glass with the Manhattan skyline
    c.save(); c.beginPath(); c.rect(-90, -420, 180, 330); c.clip(); const sg = c.createLinearGradient(0, -420, 0, -90); sg.addColorStop(0, '#2a4a8a'); sg.addColorStop(.6, '#c86a3a'); sg.addColorStop(1, '#e8b85a'); c.fillStyle = sg; c.fillRect(-90, -420, 180, 330);
    c.fillStyle = 'rgba(20,20,30,.85)'; const bs = [[-90, 110], [-70, 160], [-50, 120], [-35, 230], [-20, 140], [0, 290], [18, 150], [34, 190], [52, 130], [70, 170]]; for (const [bx, bh] of bs) c.fillRect(bx, -90 - bh, 18, bh);
    c.fillRect(-4, -90 - 330, 8, 50); c.strokeStyle = '#2a2a2a'; c.lineWidth = 5; for (let i = -90; i <= 90; i += 45) { c.beginPath(); c.moveTo(i, -420); c.lineTo(i, -90); c.stroke() } for (let j = -420; j <= -90; j += 55) { c.beginPath(); c.moveTo(-90, j); c.lineTo(90, j); c.stroke() }
    c.restore(); c.strokeStyle = '#6a6458'; c.lineWidth = 10; c.strokeRect(-95, -425, 190, 340);
    if (p.glow) { c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,190,110,.18)'; c.fillRect(-90, -420, 180, 330); c.globalCompositeOperation = 'source-over' }
    c.restore();
  };
  // Manhattan skyline across the frame; the Empire State Building is the tall one with the mast
  PARTS.skyline = (c, W, H, u, p) => {
    const y = H * (p.y || .72), night = p.night, col = p.col || (night ? '#0d1220' : 'rgba(40,46,60,.92)'); c.fillStyle = col;
    const q = (p.seed || 0) * 97; for (let i = 0; i < 46; i++) { const bx = (i / 46) * W * 1.05 - 20, bw = 26 + rnd(i + q) * 40, bh = 120 + rnd(i + 3 + q) * 260 * (1 - Math.abs(i - 23) / 40); c.fillRect(bx, y - bh, bw, bh + H);
      if (night) { c.fillStyle = 'rgba(255,214,140,.7)'; for (let w = 0; w < 18; w++) if (rnd(i * 40 + w + q) > .55) c.fillRect(bx + 6 + (w % 3) * 10, y - bh + 14 + Math.floor(w / 3) * 22, 5, 8); c.fillStyle = col } }
    const ex = W * (p.esb || .56); c.fillRect(ex - 50, y - 520, 100, 520 + H); c.fillRect(ex - 36, y - 600, 72, 90); c.fillRect(ex - 22, y - 660, 44, 70); c.fillRect(ex - 8, y - 740, 16, 90); c.fillRect(ex - 2, y - 800, 4, 70);
    if (night) { c.fillStyle = 'rgba(255,240,200,.85)'; c.fillRect(ex - 22, y - 650, 44, 6); c.fillRect(ex - 36, y - 590, 72, 5) }
  };
  // a small private jet in flight
  PARTS.bizjet = (c, W, H, u, p) => {
    const s = (p.s || 1) * H / 1080, x = W * lerp(p.x0 == null ? -.1 : p.x0, p.x1 == null ? 1.1 : p.x1, clamp(u / (p.dur || 8))), y = H * (p.y || .35) - clamp(u / (p.dur || 8)) * H * (p.climb || .08);
    c.save(); c.translate(x, y); c.rotate(-(p.climb || .08) * .6); c.scale(s, s); c.fillStyle = '#eef0f2'; c.beginPath(); c.ellipse(0, 0, 230, 34, 0, 0, 7); c.fill();
    c.beginPath(); c.moveTo(-40, 10); c.lineTo(-140, 90); c.lineTo(-90, 90); c.lineTo(40, 14); c.fill(); c.beginPath(); c.moveTo(-170, -10); c.lineTo(-240, -100); c.lineTo(-205, -100); c.lineTo(-130, -18); c.fill();
    c.fillStyle = '#c9a24a'; c.fillRect(-180, -6, 330, 6); c.fillStyle = '#20303e'; for (let i = 0; i < 6; i++) c.fillRect(-90 + i * 40, -16, 22, 12); c.beginPath(); c.ellipse(195, -8, 30, 14, 0, 0, 7); c.fill();
    c.fillStyle = '#c8ccd0'; c.beginPath(); c.ellipse(-150, -30, 40, 18, 0, 0, 7); c.fill(); c.restore();
  };

  // ---------- more parts for episode 1 (Helmsley) ----------
  // other courtroom angles: 'gallery' (from behind the public benches, the bench far away), 'witness' (the witness box close, the jury beyond)
  function courtAngle(c, W, H, u, p, wd) {
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, wd[0]); g.addColorStop(1, wd[1]); c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600);
    c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 5; for (let x = -100; x < W + 100; x += 140) c.strokeRect(x + 10, H * .1, 120, H * .3);
    if (p.view === 'gallery') {
      c.fillStyle = 'rgba(240,220,170,.1)'; c.beginPath(); c.arc(W * .5, H * .17, 50, 0, 7); c.fill(); c.strokeStyle = GOLD; c.lineWidth = 4; c.beginPath(); c.arc(W * .5, H * .17, 44, 0, 7); c.stroke();
      c.fillStyle = '#5a3a24'; c.fillRect(W * .5 - 260, H * .36, 520, H * .16); c.fillStyle = '#6a4a30'; c.fillRect(W * .5 - 270, H * .355, 540, 12);
      for (let r = 0; r < 3; r++) { const y = H * (.62 + r * .13), sc = 1 + r * .35; c.fillStyle = '#3a2416'; c.fillRect(-300, y, W + 600, 30 * sc); c.fillStyle = '#2a1a10'; c.fillRect(-300, y + 30 * sc, W + 600, 50 * sc);
        for (let i = 0; i < 9; i++) { if (rnd(i + r * 9 + (p.seed || 0)) < .35) continue; const hx = (i + .5) * W / 9 + (r % 2) * 60; c.fillStyle = ['#1a1a1a', '#3a2a20', '#5a4a3a', '#2a2a30'][(i + r) % 4]; c.beginPath(); c.arc(hx, y - 34 * sc, 26 * sc, 0, 7); c.fill(); c.fillRect(hx - 34 * sc, y - 12 * sc, 68 * sc, 30 * sc) } }
    } else {
      const jx = W * .7; c.fillStyle = '#3a2416'; c.fillRect(jx - 420, H * .5, 840, H * .2); c.fillStyle = '#5a3a24'; c.fillRect(jx - 430, H * .49, 860, 16);
      for (let i = 0; i < 12; i++) { const px = jx - 380 + (i % 6) * 150, py = H * (.49 - (i < 6 ? 0 : .09)); c.fillStyle = ['#2a2a2a', '#4a3a2a', '#6a5a4a', '#1a1a1a'][i % 4]; c.beginPath(); c.arc(px, py - 30, 22, 0, 7); c.fill(); c.fillRect(px - 26, py - 10, 52, 30) }
      c.fillStyle = '#4a2c18'; c.fillRect(-300, H * .74, W * .62 + 300, H); c.fillStyle = '#6a4228'; c.fillRect(-300, H * .73, W * .62 + 310, 18);
      c.fillStyle = '#1a1a1a'; c.fillRect(W * .44, H * .6, 10, H * .14); c.beginPath(); c.ellipse(W * .445, H * .6, 26, 14, 0, 0, 7); c.fill();
    }
    c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-300, H * .93, W + 600, H);
  }
  // a courtroom: wood panelling, the bench and seal at the back, the jury box at the side. p.view: 'bench' | 'jury' | 'gallery'
  PARTS.courtroom = (c, W, H, u, p) => {
    const sd = p.seed || 0, woods = [['#4a3020', '#1e130b'], ['#3a2a22', '#140e0a'], ['#5a3a22', '#24160c'], ['#3e3a34', '#161412']], wd = woods[sd % 4];
    if (p.view === 'gallery' || p.view === 'witness') return courtAngle(c, W, H, u, p, wd);
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, wd[0]); g.addColorStop(1, wd[1]); c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600);
    if (sd % 3 === 1) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,220,160,.06)'; c.beginPath(); c.moveTo(W * .05, 0); c.lineTo(W * .25, 0); c.lineTo(W * .6, H); c.lineTo(W * .3, H); c.closePath(); c.fill(); c.restore() }
    c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 6; for (let x = -200; x < W + 200; x += 180) { c.strokeRect(x + 14, H * .12, 150, H * .36) }
    const bx = W * (p.view === 'jury' ? .3 : .5);
    c.fillStyle = 'rgba(240,220,170,.12)'; c.beginPath(); c.arc(bx, H * .2, 90, 0, 7); c.fill(); c.strokeStyle = GOLD; c.lineWidth = 6; c.beginPath(); c.arc(bx, H * .2, 80, 0, 7); c.stroke();
    c.fillStyle = GOLD; c.font = `700 22px ${SERIF}`; c.textAlign = 'center'; c.fillText(p.seal || 'IN GOD WE TRUST', bx, H * .2 + 125);
    // the bench
    const bg = c.createLinearGradient(0, H * .5, 0, H * .78); bg.addColorStop(0, '#5a3a24'); bg.addColorStop(1, '#2a1a10'); c.fillStyle = bg; c.fillRect(bx - 420, H * .5, 840, H * .3);
    c.fillStyle = '#6a4a30'; c.fillRect(bx - 440, H * .49, 880, 22); c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 4; for (let i = 0; i < 4; i++) c.strokeRect(bx - 390 + i * 200, H * .56, 170, H * .18);
    // flags
    for (const k of [-1, 1]) { const fx = bx + k * 560; c.fillStyle = '#b8a070'; c.fillRect(fx - 4, H * .14, 8, H * .64); c.fillStyle = k < 0 ? '#2a3a7a' : '#8a1a1a'; c.beginPath(); c.moveTo(fx + 4, H * .16); c.quadraticCurveTo(fx + 70, H * .2 + Math.sin(u) * 8, fx + 60, H * .42); c.lineTo(fx + 4, H * .4); c.closePath(); c.fill() }
    if (p.view === 'jury' || p.jury) { const jx = W * .8; c.fillStyle = '#3a2416'; c.fillRect(jx - 300, H * .62, 600, H * .4); c.fillStyle = '#5a3a24'; c.fillRect(jx - 310, H * .6, 620, 20);
      for (let i = 0; i < 12; i++) { const px = jx - 250 + (i % 6) * 100, py = H * (.6 - (i < 6 ? .02 : .1)); c.fillStyle = ['#2a2a2a', '#4a3a2a', '#6a5a4a', '#1a1a1a'][i % 4]; c.beginPath(); c.arc(px, py - 40, 24, 0, 7); c.fill(); c.fillRect(px - 30, py - 16, 60, 40) } }
    c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(-300, H * .9, W + 600, H);
  };
  // the front of the judge's bench, drawn over people standing behind it (a judge seated at the bench)
  PARTS.benchfront = (c, W, H, u, p) => { const bx = W * (p.view === 'jury' ? .3 : .5);
    const bg = c.createLinearGradient(0, H * .5, 0, H * .78); bg.addColorStop(0, '#5a3a24'); bg.addColorStop(1, '#2a1a10'); c.fillStyle = bg; c.fillRect(bx - 420, H * .5, 840, H * .3);
    c.fillStyle = '#6a4a30'; c.fillRect(bx - 440, H * .49, 880, 22); c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 4; for (let i = 0; i < 4; i++) c.strokeRect(bx - 390 + i * 200, H * .56, 170, H * .18) };
  // a country mansion (Dunnellen Hall, Greenwich): brick, white trim, tall chimneys, lit windows at dusk, a lawn and drive
  PARTS.mansion = (c, W, H, u, p) => {
    const s = (p.s || 1) * H / 1080, x = W * (p.x || .5), y = H * (p.y || .78), night = p.night; c.save(); c.translate(x, y); c.scale(s, s);
    c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-760, -8, 1520, 30);
    const wall = night ? '#3a2420' : '#8a4a36'; c.fillStyle = wall; c.fillRect(-700, -420, 1400, 420); c.fillRect(-260, -560, 520, 140);
    c.fillStyle = night ? '#1a1414' : '#3a3434'; c.beginPath(); c.moveTo(-730, -420); c.lineTo(-560, -600); c.lineTo(560, -600); c.lineTo(730, -420); c.closePath(); c.fill();
    for (const cx of [-520, -180, 180, 520]) { c.fillStyle = wall; c.fillRect(cx - 30, -720, 60, 200); c.fillStyle = '#2a2020'; c.fillRect(cx - 36, -730, 72, 16) }
    c.fillStyle = '#e8e2d4'; c.fillRect(-710, -430, 1420, 16); c.fillRect(-120, -260, 240, 260);
    c.beginPath(); c.moveTo(-150, -260); c.lineTo(0, -340); c.lineTo(150, -260); c.closePath(); c.fill();
    for (let r = 0; r < 2; r++) for (let i = 0; i < 10; i++) { if (i === 4 || i === 5) continue; const wx = -640 + i * 132, wy = -390 + r * 190; c.fillStyle = night ? (rnd(i + r * 10) > .3 ? '#ffcf7a' : '#2a2420') : '#2a3440'; c.fillRect(wx, wy, 64, 120); c.strokeStyle = '#e8e2d4'; c.lineWidth = 6; c.strokeRect(wx, wy, 64, 120); c.beginPath(); c.moveTo(wx + 32, wy); c.lineTo(wx + 32, wy + 120); c.moveTo(wx, wy + 60); c.lineTo(wx + 64, wy + 60); c.stroke() }
    c.fillStyle = night ? '#ffcf7a' : '#3a2a20'; c.fillRect(-50, -200, 100, 200);
    if (night) { c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,190,100,.08)'; c.fillRect(-700, -420, 1400, 420); c.globalCompositeOperation = 'source-over' }
    c.restore();
  };
  // a hotel front: a tall facade, canopy over the door, the name in gold letters. p.name, p.kind: 'palace' (stone, gothic) | 'tower' | 'beach' (Florida, pastel)
  PARTS.hotelfront = (c, W, H, u, p) => {
    const s = (p.s || 1) * H / 1080, x = W * (p.x || .5), y = H * (p.y || .9), k = p.kind || 'tower', night = p.night; c.save(); c.translate(x, y); c.scale(s, s);
    const col = k === 'beach' ? '#e8d8c0' : k === 'palace' ? '#8a8070' : '#6a6a70'; c.fillStyle = night ? '#2a2a32' : col;
    const w = k === 'beach' ? 1300 : 900, h = k === 'beach' ? 520 : 1300; c.fillRect(-w / 2, -h, w, h);
    if (k === 'palace') { c.beginPath(); c.moveTo(-w / 2, -h); c.lineTo(-w / 2 + 80, -h - 160); c.lineTo(-w / 2 + 160, -h); c.moveTo(w / 2 - 160, -h); c.lineTo(w / 2 - 80, -h - 160); c.lineTo(w / 2, -h); c.fill() }
    const cols = k === 'beach' ? 12 : 8, rows = k === 'beach' ? 4 : 16;
    for (let r = 0; r < rows; r++) for (let i = 0; i < cols; i++) { const wx = -w / 2 + 50 + i * ((w - 100) / cols), wy = -h + 60 + r * ((h - 300) / rows); c.fillStyle = night ? (rnd(i * 31 + r) > .45 ? '#ffd690' : '#1a1a22') : (k === 'beach' ? '#7ab8c8' : '#2a3442'); c.fillRect(wx, wy, (w - 100) / cols - 22, (h - 300) / rows - 22) }
    if (k === 'beach') { c.fillStyle = '#5aa0b0'; c.fillRect(-w / 2, -h - 14, w, 22) }
    c.fillStyle = '#7a1424'; c.beginPath(); c.moveTo(-200, -230); c.lineTo(200, -230); c.lineTo(240, -170); c.lineTo(-240, -170); c.closePath(); c.fill();
    c.fillStyle = '#1a1210'; c.fillRect(-110, -170, 220, 170); c.fillStyle = 'rgba(255,210,140,.5)'; c.fillRect(-100, -160, 95, 160); c.fillRect(5, -160, 95, 160);
    c.fillStyle = GOLD; c.font = `700 44px ${SERIF}`; c.textAlign = 'center'; c.letterSpacing = '8px'; c.fillText(p.name || 'HOTEL', 0, -250); c.letterSpacing = '0px';
    c.restore();
  };
  // a ballroom: chandeliers, a shining dance floor that reflects them. p.empty: no one; p.gold
  PARTS.ballroom = (c, W, H, u, p) => {
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2a1c14'); g.addColorStop(.55, '#4a3220'); g.addColorStop(.56, '#6a4a2a'); g.addColorStop(1, '#1a120a'); c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600);
    for (let i = 0; i < 12; i++) { const fx = (i + .5) * W / 12; c.fillStyle = i % 2 ? 'rgba(255,220,160,.05)' : 'rgba(0,0,0,.08)'; c.beginPath(); c.moveTo(fx - W / 24, H * .56); c.lineTo(fx + W / 24, H * .56); c.lineTo(fx * 1.6 - W * .3 + W / 14, H); c.lineTo(fx * 1.6 - W * .3 - W / 14, H); c.closePath(); c.fill() }
    const lay = [[.25, .5, .75], [.18, .42, .66, .9], [.35, .65], [.12, .5, .88]][(p.seed || 0) % 4]; for (const cx of lay) { const X = W * cx, Y = H * (.14 + ((p.seed || 0) % 3) * .03); c.strokeStyle = '#8a7a5a'; c.lineWidth = 3; c.beginPath(); c.moveTo(X, 0); c.lineTo(X, Y - 40); c.stroke();
      glow(c, X, Y, 220, '255,210,140', .35); for (let j = 0; j < 9; j++) { const a = j / 9 * Math.PI * 2, rx = X + Math.cos(a) * 80, ry = Y + Math.sin(a) * 22; c.fillStyle = '#fff2d0'; c.beginPath(); c.arc(rx, ry, 6 + Math.sin(u * 3 + j) * 1.5, 0, 7); c.fill() }
      glow(c, X, H * .8, 160, '255,210,140', .18) }
    c.fillStyle = 'rgba(255,240,210,.08)'; c.fillRect(-300, H * .56, W + 600, 6);
  };
  // a federal prison: a long low wall, wire on top, a guard tower, floodlights
  PARTS.prison = (c, W, H, u, p) => {
    const y = H * (p.y || .74); c.fillStyle = '#6a6a66'; c.fillRect(-300, y - 160, W + 600, 160); c.fillStyle = '#8a8a84'; c.fillRect(-300, y - 170, W + 600, 14);
    c.strokeStyle = '#2a2a2a'; c.lineWidth = 3; for (let x = -300; x < W + 300; x += 26) { c.beginPath(); c.arc(x, y - 190, 16, 0, 7); c.stroke() }
    const tx = W * (p.tower || .78); c.fillStyle = '#5a5a56'; c.fillRect(tx - 40, y - 520, 80, 360); c.fillStyle = '#3a3a38'; c.fillRect(tx - 90, y - 600, 180, 90); c.fillStyle = 'rgba(255,240,190,.75)'; c.fillRect(tx - 70, y - 585, 140, 40);
    c.fillStyle = '#2a2a2a'; c.beginPath(); c.moveTo(tx - 110, y - 600); c.lineTo(tx, y - 650); c.lineTo(tx + 110, y - 600); c.closePath(); c.fill();
    if (p.night) { c.save(); c.globalCompositeOperation = 'lighter'; const a = Math.sin(u * .6) * .5; c.fillStyle = 'rgba(255,240,200,.08)'; c.beginPath(); c.moveTo(tx, y - 570); c.lineTo(tx - 600 + a * 300, y + 200); c.lineTo(tx - 300 + a * 300, y + 200); c.closePath(); c.fill(); c.restore() }
    c.fillStyle = '#3a3a3a'; c.fillRect(W * .3 - 110, y - 150, 220, 150); c.strokeStyle = '#1a1a1a'; c.lineWidth = 6; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(W * .3 - 100 + i * 25, y - 150); c.lineTo(W * .3 - 100 + i * 25, y); c.stroke() }
  };
  // a research lab: white benches, microscopes, glassware, a window of light
  PARTS.lab = (c, W, H, u, p) => {
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#dfe8ee'); g.addColorStop(1, '#9fb2be'); c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600);
    c.fillStyle = 'rgba(255,255,255,.6)'; c.fillRect(W * .62, H * .08, W * .3, H * .38); c.strokeStyle = '#8a9aa6'; c.lineWidth = 8; c.strokeRect(W * .62, H * .08, W * .3, H * .38); c.beginPath(); c.moveTo(W * .77, H * .08); c.lineTo(W * .77, H * .46); c.stroke();
    for (let i = 0; i < 4; i++) { c.fillStyle = '#c8d4dc'; c.fillRect(i * W / 4 + 20, H * .3, W / 4 - 40, 14); for (let j = 0; j < 5; j++) { const fx = i * W / 4 + 50 + j * 70; c.fillStyle = ['rgba(90,170,220,.6)', 'rgba(220,120,140,.6)', 'rgba(140,200,120,.6)'][(i + j) % 3]; c.fillRect(fx, H * .3 - 50, 26, 50); c.strokeStyle = '#7a8a96'; c.lineWidth = 2; c.strokeRect(fx, H * .3 - 50, 26, 50) } }
    const by = H * (p.y || .74); c.fillStyle = '#f2f6f8'; c.fillRect(-300, by, W + 600, 30); c.fillStyle = '#5a6a76'; c.fillRect(-300, by + 30, W + 600, H);
    for (const mx of [.2, .48]) { const X = W * mx; c.fillStyle = '#2a3440'; c.fillRect(X - 50, by - 20, 100, 20); c.fillRect(X + 10, by - 170, 24, 150); c.save(); c.translate(X + 20, by - 170); c.rotate(-.5); c.fillRect(-14, -100, 28, 110); c.restore(); c.fillStyle = '#9ab0c0'; c.fillRect(X - 40, by - 70, 80, 10) }
  };
  // a small rural hospital on the open plains, a wide sky, an ambulance at the door
  PARTS.clinic = (c, W, H, u, p) => {
    const y = H * (p.y || .74), sd = p.seed || 0; if (sd % 2) { const sg = c.createLinearGradient(0, 0, 0, y); sg.addColorStop(0, sd % 4 === 1 ? '#e8a86a' : '#7aa6c8'); sg.addColorStop(1, '#f2e2c0'); c.fillStyle = sg; c.fillRect(-300, -300, W + 600, y + 300) } c.fillStyle = sd % 3 === 2 ? '#8aa064' : '#b8a068'; c.fillRect(-300, y, W + 600, H); c.fillStyle = '#a08a54'; for (let i = 0; i < 40; i++) c.fillRect(rnd(i) * W, y + rnd(i + 3) * (H - y), 120, 4);
    const x = W * (p.x || [.55, .4, .62, .48][sd % 4]); c.fillStyle = '#eae6dc'; c.fillRect(x - 380, y - 240, 760, 240); c.fillStyle = '#c8c2b4'; c.fillRect(x - 400, y - 256, 800, 20);
    for (let i = 0; i < 9; i++) { c.fillStyle = '#3a5a72'; c.fillRect(x - 350 + i * 80, y - 200, 50, 70) }
    c.fillStyle = '#b3161c'; c.fillRect(x - 20, y - 330, 40, 110); c.fillRect(x - 55, y - 295, 110, 40);
    c.fillStyle = '#2a2a2a'; c.font = `700 30px ${BODY}`; c.textAlign = 'center'; c.fillText(p.name || 'COUNTY HOSPITAL', x, y - 100);
    c.fillStyle = '#f2f2f0'; c.fillRect(x + 420, y - 110, 230, 100); c.fillStyle = '#b3161c'; c.fillRect(x + 420, y - 70, 230, 14); c.fillStyle = '#1a1a1a'; c.beginPath(); c.arc(x + 470, y - 8, 20, 0, 7); c.arc(x + 600, y - 8, 20, 0, 7); c.fill();
    c.fillStyle = '#4a4a44'; c.fillRect(W * .1, y - 260, 6, 260); c.strokeStyle = '#4a4a44'; c.lineWidth = 2; c.beginPath(); c.moveTo(W * .1, y - 240); c.lineTo(W * .95, y - 250); c.stroke();
  };
})(window);
