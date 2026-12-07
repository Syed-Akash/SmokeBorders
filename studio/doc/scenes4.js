// The Last Word, new look (owner, 5 Dec 2026: "no cartoon people ... use new style new techniques and advanced editing").
// One shot type, 'table': real objects filmed close on a lamp-lit surface. A world of 3200 x 1800 px holds the objects;
// a camera dollies across it, focus is shallow (the background melts into blur) and can rack from one object to another;
// documents get read with a highlighter, cheques write themselves, stamps land, red pen circles numbers, string links names.
//   S = {bg: 'walnut'|'felt'|'cork'|'leather'|'marble'|'linen', lamp: [x, y], items: [...], cam: [[x, y, z], [x, y, z]] (z = 1 shows
//        the whole table), focus: [x, y], focus2: [x, y], focusAt, dof: 0-1 (how shallow), strings: [[x1, y1, x2, y2, at]],
//        title: {text, sub, at}, big: {value, prefix, suffix, at, dur, word}, night, shaft (light beam with dust)}
// items (all x, y in table px; r = rotation in radians; every one can have 'at' = when it slides into frame):
//   paper {w, h, head, title, lines, font 'type'|'serif', size, hl: [line-groups], hlAt, rate, stamp, stampAt, stampOn, sign: {name, date, at}}
//   ledger {w, title, rows: [{who, note, amount, at, now, nowAt, word, hl}]}     photo {img, w, cap, polaroid, bw}
//   clip (newspaper clipping, no masthead) {w, head, sub, date}      card (index card) {w, text, sub, color}     cal {day, month, year, wd}
//   cheque {w, to, amount, words, memo, at, sign}   book (visitors' register) {w, title, rows, at}   note {text, at, size, col} (handwriting)
//   circle {rx, ry, at} (red pen)   collar {name}   tiara   gavel   key {tag}   pen   glasses   cash {n}   envelope {to}   rose   candle
(function (G) {
  const K = G.SCENE_KIT, { clamp, lerp, io, o3, rnd } = K, SH = G.SCENE_SHOTS, IMG = G.SCENE_IMG;
  const WW = 3200, WH = 1800, GOLD = '#c9a24a', RED = '#a8141c', INKC = '#1d2230';
  const F = { serif: '"EB Garamond", "Playfair Display", serif', type: '"Courier Prime", monospace', hand: 'Caveat, cursive', title: '"Cormorant Garamond", "Playfair Display", serif', disp: '"Playfair Display", serif' };
  const money = v => '$' + Math.round(v).toLocaleString('en-US');
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c };
  function wrap(c, text, maxW) { const out = []; for (const para of String(text).split('\n')) { let line = ''; for (const w of para.split(' ')) { const t = line ? line + ' ' + w : w; if (c.measureText(t).width > maxW && line) { out.push(line); line = w } else line = t } out.push(line) } return out }
  const shadow = (c, b = 26, y = 14, a = .55) => { c.shadowColor = `rgba(0,0,0,${a})`; c.shadowBlur = b; c.shadowOffsetX = y * .4; c.shadowOffsetY = y };
  const noshadow = c => { c.shadowColor = 'transparent'; c.shadowBlur = 0; c.shadowOffsetX = c.shadowOffsetY = 0 };

  // ---------- surfaces ----------
  function surface(c, bg, seed) {
    const R = i => rnd(i + seed * 131);
    if (bg === 'felt' || bg === 'leather') {
      const base = bg === 'felt' ? ['#1e3a2c', '#0c1a12'] : ['#4a1c16', '#1e0a08'], g = c.createRadialGradient(WW / 2, WH / 2, 200, WW / 2, WH / 2, WW * .7); g.addColorStop(0, base[0]); g.addColorStop(1, base[1]); c.fillStyle = g; c.fillRect(0, 0, WW, WH);
      for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(${R(i) > .5 ? '255,255,255' : '0,0,0'},${.03 + R(i + 5) * .04})`; c.fillRect(R(i + 1) * WW, R(i + 2) * WH, 2, 2) }
      if (bg === 'leather') { c.strokeStyle = 'rgba(201,162,74,.35)'; c.lineWidth = 4; c.setLineDash([14, 10]); c.strokeRect(120, 120, WW - 240, WH - 240); c.setLineDash([]) }
    } else if (bg === 'cork') {
      c.fillStyle = '#8a6440'; c.fillRect(0, 0, WW, WH);
      for (let i = 0; i < 26000; i++) { const v = R(i); c.fillStyle = v > .66 ? 'rgba(60,36,18,.35)' : v > .33 ? 'rgba(190,150,100,.3)' : 'rgba(110,76,44,.4)'; c.beginPath(); c.arc(R(i + 1) * WW, R(i + 2) * WH, 1.5 + R(i + 3) * 4, 0, 7); c.fill() }
    } else if (bg === 'marble') {
      c.fillStyle = '#d9d4cb'; c.fillRect(0, 0, WW, WH);
      for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(90,86,80,${.05 + R(i) * .12})`; c.lineWidth = 1 + R(i + 1) * 5; c.beginPath(); let x = R(i + 2) * WW, y = 0; c.moveTo(x, y); while (y < WH) { x += (R(i + y) - .5) * 160; y += 60 + R(i + y + 1) * 80; c.lineTo(x, y) } c.stroke() }
    } else if (bg === 'linen') {
      c.fillStyle = '#cfc6b4'; c.fillRect(0, 0, WW, WH); c.globalAlpha = .08; c.fillStyle = '#000';
      for (let x = 0; x < WW; x += 6) c.fillRect(x, 0, 2, WH); for (let y = 0; y < WH; y += 6) c.fillRect(0, y, WW, 2); c.globalAlpha = 1;
    } else {   // walnut
      const g = c.createLinearGradient(0, 0, WW, WH); g.addColorStop(0, '#3b2414'); g.addColorStop(1, '#1c0f07'); c.fillStyle = g; c.fillRect(0, 0, WW, WH);
      for (let i = 0; i < 260; i++) { const y = R(i) * WH, a = .03 + R(i + 9) * .08; c.strokeStyle = `rgba(${R(i + 2) > .5 ? '255,205,150' : '0,0,0'},${a})`; c.lineWidth = 1 + R(i + 4) * 4;
        c.beginPath(); c.moveTo(-40, y); for (let x = 0; x <= WW + 80; x += 80) c.lineTo(x, y + Math.sin(x / (220 + R(i) * 300) + i) * (8 + R(i + 7) * 20)); c.stroke() }
      c.fillStyle = 'rgba(0,0,0,.25)'; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(R(i + 50) * WW, R(i + 60) * WH, 40 + R(i) * 60, 10 + R(i) * 14, R(i) * 3, 0, 7); c.fill() }   // knots
    }
  }
  function lampPool(c, lamp, night) {   // the pool of lamp light, baked into the table
    const [lx, ly] = lamp || [WW * .35, WH * .3], g = c.createRadialGradient(lx, ly, 80, lx, ly, WW * .85);
    g.addColorStop(0, night ? 'rgba(255,190,120,.10)' : 'rgba(255,215,160,.16)'); g.addColorStop(.45, 'rgba(0,0,0,0)'); g.addColorStop(1, night ? 'rgba(0,0,0,.82)' : 'rgba(0,0,0,.6)');
    c.fillStyle = g; c.fillRect(0, 0, WW, WH) }

  // ---------- objects (drawn at the item's origin, already rotated) ----------
  function paperBase(c, w, h, aged) {
    shadow(c); c.fillStyle = aged ? '#efe4cb' : '#f3eee2'; c.fillRect(-w / 2, -h / 2, w, h); noshadow(c);
    const g = c.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, 'rgba(255,255,255,.22)'); g.addColorStop(1, 'rgba(140,110,70,.16)'); c.fillStyle = g; c.fillRect(-w / 2, -h / 2, w, h);
    for (let i = 0; i < 6; i++) { const gx = (rnd(i + w) - .5) * w * .9, gy = (rnd(i + h) - .5) * h * .9, rr = 60 + rnd(i) * 160, g2 = c.createRadialGradient(gx, gy, 0, gx, gy, rr); g2.addColorStop(0, 'rgba(150,110,60,.07)'); g2.addColorStop(1, 'rgba(150,110,60,0)'); c.fillStyle = g2; c.fillRect(gx - rr, gy - rr, rr * 2, rr * 2) } }
  const OBJ = {};
  OBJ.paper = (c, it, L) => {
    const chars = (it.lines || []).join(' ').length, w = it.w || 1100, fs = it.size || (chars < 160 && !it.head ? 46 : chars < 320 && !it.head ? 40 : 34), font = it.font === 'serif' ? `400 ${fs + 4}px ${F.serif}` : `400 ${fs}px ${F.type}`, lh = fs * 1.5, m = 110;
    c.font = font; const paras = (it.lines || []).map(p => ({ p, L: p === '[...]' ? ['[ . . . ]'] : wrap(c, p, w - m * 2) }));
    let y0 = 120 + (it.head ? 230 : 0) + (it.title ? 90 : 0); const lines = []; let y = y0;
    paras.forEach((q, pi) => { q.L.forEach(l => { lines.push({ pi, t: l, y, x: m, w: c.measureText(l).width }); y += lh }); y += lh * .45 });
    const h = it.h || Math.max(y + (it.sign ? 260 : 90), w * (it.head || it.sign ? .7 : .42));   // short notes are short sheets
    c.save(); c.translate(0, 0); paperBase(c, w, h, it.aged); c.translate(-w / 2, -h / 2);
    c.strokeStyle = 'rgba(170,40,40,.45)'; c.lineWidth = 2; for (const dx of [m - 34, m - 26]) { c.beginPath(); c.moveTo(dx, 0); c.lineTo(dx, h); c.stroke() }
    c.fillStyle = INKC; c.textBaseline = 'alphabetic';
    if (it.head) { c.textAlign = 'center'; c.font = `600 44px ${F.title}`; c.letterSpacing = '8px'; c.fillText('LAST WILL AND TESTAMENT', w / 2, 150); c.font = `italic 400 30px ${F.serif}`; c.letterSpacing = '0px'; c.fillText('of', w / 2, 200);
      c.font = `600 54px ${F.title}`; c.letterSpacing = '6px'; c.fillText(it.testator || 'LEONA M. HELMSLEY', w / 2, 270); c.letterSpacing = '0px'; c.fillRect(w / 2 - 180, 300, 360, 2) }
    if (it.title) { c.textAlign = 'center'; c.font = `700 ${fs}px ${it.font === 'serif' ? F.serif : F.type}`; c.letterSpacing = '5px'; c.fillText(it.title, w / 2, y0 - 50); c.letterSpacing = '0px' }
    c.textAlign = 'left'; c.font = font; for (const l of lines) { c.fillStyle = l.t === '[ . . . ]' ? 'rgba(29,34,48,.38)' : INKC; c.fillText(l.t, l.x, l.y) }
    if (it.sign) { c.strokeStyle = INKC; c.lineWidth = 2; c.beginPath(); c.moveTo(w - 620, y + 150); c.lineTo(w - 110, y + 150); c.stroke(); c.font = `400 24px ${F.type}`; c.fillText(it.sign.date || '', w - 620, y + 190) }
    c.restore();
    L.lines = lines; L.w = w; L.h = h; L.signY = y + 150; L.fs = fs; L.lh = lh;
  };
  OBJ.ledger = (c, it, L) => {
    const w = it.w || 1500, rows = it.rows || [], h = 220 + rows.length * 120 + 60; L.w = w; L.h = h;
    c.save(); shadow(c); c.fillStyle = '#eef0e2'; c.fillRect(-w / 2, -h / 2, w, h); noshadow(c); c.translate(-w / 2, -h / 2);
    c.strokeStyle = 'rgba(60,120,90,.3)'; c.lineWidth = 2; for (let y = 170; y < h - 20; y += 60) { c.beginPath(); c.moveTo(20, y); c.lineTo(w - 20, y); c.stroke() }
    c.strokeStyle = 'rgba(190,50,50,.45)'; for (const x of [100, w - 460]) { c.beginPath(); c.moveTo(x, 20); c.lineTo(x, h - 20); c.stroke() }
    c.fillStyle = '#1e2a22'; c.textAlign = 'center'; c.font = `600 50px ${F.title}`; c.letterSpacing = '8px'; c.fillText(it.title || 'WHO GETS WHAT', w / 2, 100); c.letterSpacing = '0px';
    rows.forEach((r, i) => { const y = 230 + i * 120; c.textAlign = 'left'; c.fillStyle = '#1e2a22'; c.font = `600 44px ${F.serif}`; c.fillText(r.who, 130, y); if (r.note) { c.font = `italic 400 28px ${F.serif}`; c.fillStyle = '#5a6a5e'; c.fillText(r.note, 130, y + 36) } });
    c.restore();
  };
  OBJ.photo = (c, it, L) => {
    const im = IMG[`photos/${G.SCENE_STORY}/${it.img}.jpg`], w = it.w || 900, iw = w - (it.polaroid ? 60 : 50), ih = im ? iw * im.height / im.width : iw * .7, h = ih + (it.polaroid ? 200 : 50); L.w = w; L.h = h;
    c.save(); shadow(c, 30, 16, .6); c.fillStyle = '#f2efe8'; c.fillRect(-w / 2, -h / 2, w, h); noshadow(c);
    const x0 = -iw / 2, y0 = -h / 2 + (it.polaroid ? 30 : 25);
    if (im) { c.save(); if (it.bw !== false) c.filter = 'grayscale(1) sepia(.25) contrast(1.08)'; c.drawImage(im, x0, y0, iw, ih); c.restore() } else { c.fillStyle = '#3a3430'; c.fillRect(x0, y0, iw, ih) }
    const g = c.createLinearGradient(x0, y0, x0 + iw, y0 + ih); g.addColorStop(0, 'rgba(255,255,255,.12)'); g.addColorStop(.5, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(0,0,0,.12)'); c.fillStyle = g; c.fillRect(x0, y0, iw, ih);
    if (it.cap) { c.fillStyle = '#2a2a3a'; c.font = `600 ${it.polaroid ? 58 : 40}px ${F.hand}`; c.textAlign = 'center'; c.fillText(it.cap, 0, h / 2 - (it.polaroid ? 70 : 8) + (it.polaroid ? 0 : 60)) }
    if (it.tape) { c.fillStyle = 'rgba(230,220,190,.75)'; c.save(); c.translate(0, -h / 2); c.rotate(-.05); c.fillRect(-90, -24, 180, 48); c.restore() }
    if (it.pin) { c.fillStyle = RED; c.beginPath(); c.arc(0, -h / 2 + 30, 16, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.arc(-5, -h / 2 + 25, 5, 0, 7); c.fill() }
    c.restore();
  };
  OBJ.clip = (c, it, L) => {
    const w = it.w || 1000; c.font = `700 72px ${F.disp}`; const hl = wrap(c, it.head || '', w - 120), h = 190 + hl.length * 84 + 360; L.w = w; L.h = h;
    c.save(); shadow(c); c.fillStyle = '#e6dfcc'; c.beginPath(); c.moveTo(-w / 2, -h / 2); for (let x = -w / 2; x <= w / 2; x += 30) c.lineTo(x, -h / 2 + (rnd(x) - .5) * 10); for (let y = -h / 2; y <= h / 2; y += 30) c.lineTo(w / 2 + (rnd(y) - .5) * 10, y); for (let x = w / 2; x >= -w / 2; x -= 30) c.lineTo(x, h / 2 + (rnd(x + 1) - .5) * 10); c.closePath(); c.fill(); noshadow(c);
    c.translate(-w / 2, -h / 2); c.fillStyle = '#16140f'; c.textAlign = 'left'; if (it.date) { c.font = `400 26px ${F.serif}`; c.fillText(it.date, 60, 70); c.fillRect(60, 90, w - 120, 2) }
    c.font = `700 72px ${F.disp}`; hl.forEach((l, i) => c.fillText(l, 60, 180 + i * 84)); let y = 180 + hl.length * 84;
    if (it.sub) { c.font = `italic 400 36px ${F.serif}`; c.fillText(it.sub, 60, y + 10); y += 40 }
    c.fillStyle = 'rgba(22,20,15,.45)'; for (let col = 0; col < 3; col++) for (let r = 0; r < 9; r++) c.fillRect(60 + col * ((w - 120) / 3), y + 50 + r * 30, (w - 120) / 3 - 30 - (rnd(r + col * 9) * 60), 12);
    c.restore();
  };
  OBJ.card = (c, it, L) => {
    const w = it.w || 560, h = w * .6; L.w = w; L.h = h; c.save(); shadow(c, 20, 10); c.fillStyle = it.color || '#f4efe0'; c.fillRect(-w / 2, -h / 2, w, h); noshadow(c);
    c.strokeStyle = 'rgba(80,120,170,.35)'; c.lineWidth = 2; for (let y = -h / 2 + 90; y < h / 2; y += 44) { c.beginPath(); c.moveTo(-w / 2, y); c.lineTo(w / 2, y); c.stroke() } c.strokeStyle = 'rgba(190,60,60,.5)'; c.beginPath(); c.moveTo(-w / 2, -h / 2 + 70); c.lineTo(w / 2, -h / 2 + 70); c.stroke();
    c.fillStyle = INKC; c.textAlign = 'center'; c.font = `600 ${it.size || 52}px ${F.title}`; c.letterSpacing = '3px'; c.fillText(it.text || '', 0, -6); c.letterSpacing = '0px'; if (it.sub) { c.font = `italic 400 32px ${F.serif}`; c.fillStyle = '#5a4a3a'; c.fillText(it.sub, 0, 52) }
    c.restore();
  };
  OBJ.cal = (c, it, L) => {
    const w = 520, h = 600; L.w = w; L.h = h; c.save(); shadow(c); c.fillStyle = '#f5f1e8'; c.fillRect(-w / 2, -h / 2, w, h); noshadow(c);
    c.fillStyle = '#9a1a1a'; c.fillRect(-w / 2, -h / 2, w, 130); c.fillStyle = '#f5f1e8'; c.textAlign = 'center'; c.font = `600 60px ${F.title}`; c.letterSpacing = '10px'; c.fillText((it.month || '').toUpperCase(), 0, -h / 2 + 90); c.letterSpacing = '0px';
    c.fillStyle = '#1a1a1a'; c.font = `700 280px ${F.disp}`; c.fillText(String(it.day || ''), 0, 120); c.font = `italic 400 44px ${F.serif}`; c.fillStyle = '#4a4040'; c.fillText(`${it.wd ? it.wd + ', ' : ''}${it.year || ''}`, 0, 230);
    c.fillStyle = '#333'; for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(-w / 2 + 70 + i * 76, -h / 2 + 16, 9, 0, 7); c.fill() } c.restore();
  };
  OBJ.cheque = (c, it, L) => {
    const w = it.w || 1500, h = w * .42; L.w = w; L.h = h; c.save(); shadow(c); const g = c.createLinearGradient(-w / 2, 0, w / 2, 0); g.addColorStop(0, '#dfe9df'); g.addColorStop(1, '#cfe0d6'); c.fillStyle = g; c.fillRect(-w / 2, -h / 2, w, h); noshadow(c);
    c.strokeStyle = 'rgba(40,90,70,.12)'; c.lineWidth = 1.5; for (let i = -h; i < w; i += 14) { c.beginPath(); c.moveTo(-w / 2 + i, -h / 2); c.lineTo(-w / 2 + i + h, h / 2); c.stroke() }
    c.translate(-w / 2, -h / 2); c.fillStyle = '#1f3a30'; c.font = `600 34px ${F.title}`; c.textAlign = 'left'; c.letterSpacing = '4px'; c.fillText(it.bank || 'TRUST ACCOUNT', 60, 70); c.letterSpacing = '0px';
    c.font = `400 26px ${F.serif}`; c.fillText('PAY TO THE ORDER OF', 60, h * .42); c.fillRect(380, h * .42 + 6, w - 860, 2); c.strokeRect(w - 430, h * .42 - 52, 370, 74);
    c.fillText('DOLLARS', w - 190, h * .64); c.fillRect(60, h * .64 + 6, w - 270, 2); c.fillText('MEMO', 60, h * .88); c.fillRect(160, h * .88 + 6, 520, 2); c.fillRect(w - 620, h * .88 + 6, 560, 2);
    c.font = `400 22px ${F.type}`; c.fillStyle = 'rgba(31,58,48,.6)'; c.fillText('⑈0001⑈ ⑆021000000⑆ 0000000', 60, h - 24); c.restore();
    L.h = h;
  };
  OBJ.book = (c, it, L) => {
    const w = it.w || 1700, h = w * .62; L.w = w; L.h = h; c.save(); shadow(c, 34, 18); c.fillStyle = '#3a1410'; c.fillRect(-w / 2 - 30, -h / 2 - 24, w + 60, h + 48); noshadow(c);
    for (const s of [-1, 1]) { const g = c.createLinearGradient(0, 0, s * w / 2, 0); g.addColorStop(0, '#cfc4a8'); g.addColorStop(.08, '#efe6cf'); g.addColorStop(1, '#f3ebd6'); c.fillStyle = g; c.fillRect(s < 0 ? -w / 2 : 0, -h / 2, w / 2, h) }
    c.fillStyle = '#3a3020'; c.textAlign = 'center'; c.font = `600 44px ${F.title}`; c.letterSpacing = '6px'; c.fillText(it.title || 'VISITORS', -w / 4, -h / 2 + 90); c.letterSpacing = '0px';
    c.strokeStyle = 'rgba(60,50,30,.35)'; c.lineWidth = 2; for (const s of [-1, 1]) for (let y = -h / 2 + 150; y < h / 2 - 40; y += 70) { c.beginPath(); c.moveTo(s < 0 ? -w / 2 + 60 : 60, y); c.lineTo(s < 0 ? -60 : w / 2 - 60, y); c.stroke() }
    c.font = `400 24px ${F.serif}`; c.fillStyle = 'rgba(60,50,30,.7)'; c.textAlign = 'left'; c.fillText('DATE', -w / 2 + 70, -h / 2 + 140); c.fillText('NAME', -w / 2 + 300, -h / 2 + 140); c.restore();
  };
  OBJ.collar = (c, it) => { c.save(); shadow(c, 18, 10); c.strokeStyle = '#a8141c'; c.lineWidth = 46; c.beginPath(); c.ellipse(0, 0, 260, 170, 0, .3, Math.PI * 2 - .3); c.stroke(); noshadow(c);
    c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 6; c.beginPath(); c.ellipse(0, -10, 260, 170, 0, .5, 2.6); c.stroke(); c.fillStyle = '#c9a24a'; c.fillRect(230, -40, 60, 80); c.fillStyle = '#8a6a2a'; c.fillRect(246, -20, 28, 40);
    c.translate(40, 230); shadow(c, 12, 8); const g = c.createRadialGradient(-30, -30, 10, 0, 0, 120); g.addColorStop(0, '#f6dc8a'); g.addColorStop(1, '#a8802a'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 110, 0, 7); c.fill(); noshadow(c);
    c.strokeStyle = 'rgba(80,60,20,.6)'; c.lineWidth = 4; c.beginPath(); c.arc(0, 0, 96, 0, 7); c.stroke(); c.fillStyle = '#5a4012'; c.textAlign = 'center'; c.font = `600 36px ${F.title}`; c.fillText(it.name || 'TROUBLE', 0, 13);
    c.strokeStyle = '#a8802a'; c.lineWidth = 10; c.beginPath(); c.arc(0, -126, 22, 0, 7); c.stroke(); c.restore() };
  OBJ.tiara = (c, it) => { c.save(); shadow(c, 20, 10); c.strokeStyle = '#d8d0c0'; c.lineWidth = 16; c.beginPath(); c.ellipse(0, 60, 330, 120, 0, Math.PI * 1.05, Math.PI * 1.95); c.stroke(); noshadow(c);
    for (let i = -6; i <= 6; i++) { const a = Math.PI * 1.5 + i * .075, x = Math.cos(a) * 330, y = 60 + Math.sin(a) * 120, hh = 80 + (6 - Math.abs(i)) * 22;
      c.strokeStyle = '#e8e2d6'; c.lineWidth = 7; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 18, y - hh * .6, x, y - hh); c.stroke();
      const g = c.createRadialGradient(x - 4, y - hh - 4, 2, x, y - hh, 20); g.addColorStop(0, '#fff'); g.addColorStop(.4, '#cfe8ff'); g.addColorStop(1, 'rgba(120,160,220,.2)'); c.fillStyle = g; c.beginPath(); c.arc(x, y - hh, 18, 0, 7); c.fill() }
    c.fillStyle = '#b3161c'; c.beginPath(); c.arc(0, -150, 30, 0, 7); c.fill(); c.restore() };
  OBJ.gavel = (c, it) => { c.save(); shadow(c, 24, 14); c.fillStyle = '#5a3014'; c.beginPath(); c.ellipse(0, 110, 230, 60, 0, 0, 7); c.fill(); c.fillStyle = '#3a1e0c'; c.fillRect(-230, 110, 460, 40); noshadow(c);
    c.save(); c.rotate(-.5); const g = c.createLinearGradient(0, -60, 0, 60); g.addColorStop(0, '#7a4420'); g.addColorStop(.5, '#a86232'); g.addColorStop(1, '#4a2410'); c.fillStyle = g; c.fillRect(-170, -70, 220, 140); c.fillStyle = '#c9a24a'; c.fillRect(-120, -72, 16, 144); c.fillRect(0, -72, 16, 144);
    c.fillStyle = '#6a3818'; c.fillRect(-40, 60, 34, 460); c.restore(); c.restore() };
  OBJ.key = (c, it) => { c.save(); shadow(c, 14, 8); c.fillStyle = '#c9a24a'; c.beginPath(); c.arc(0, 0, 60, 0, 7); c.fill(); c.fillRect(40, -14, 260, 28); c.fillRect(250, 10, 22, 40); c.fillRect(210, 10, 22, 30); noshadow(c);
    c.fillStyle = '#1c0f07'; c.beginPath(); c.arc(0, 0, 24, 0, 7); c.fill(); c.strokeStyle = '#c9a24a'; c.lineWidth = 6; c.beginPath(); c.moveTo(-40, -40); c.lineTo(-180, -170); c.stroke();
    c.save(); c.translate(-250, -250); c.rotate(-.7); shadow(c, 14, 8); c.fillStyle = '#7a1424'; c.beginPath(); c.roundRect(-110, -60, 220, 120, 20); c.fill(); noshadow(c); c.fillStyle = '#f0d890'; c.textAlign = 'center'; c.font = `600 34px ${F.title}`; c.fillText(it.tag || 'ROOM 1', 0, 12); c.restore(); c.restore() };
  OBJ.pen = (c) => { c.save(); shadow(c, 14, 10); const g = c.createLinearGradient(0, -20, 0, 20); g.addColorStop(0, '#2b2b2b'); g.addColorStop(.5, '#0c0c0c'); g.addColorStop(1, '#1d1d1d'); c.fillStyle = g; c.beginPath(); c.roundRect(-300, -20, 460, 40, 20); c.fill(); noshadow(c);
    c.fillStyle = GOLD; c.fillRect(80, -20, 12, 40); c.fillRect(-220, -20, 8, 40); c.fillStyle = '#d8c48a'; c.beginPath(); c.moveTo(160, -15); c.lineTo(320, 0); c.lineTo(160, 15); c.closePath(); c.fill(); c.restore() };
  OBJ.glasses = (c) => { c.save(); shadow(c, 12, 8); c.strokeStyle = '#2a1a10'; c.lineWidth = 12; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 130, 0, 110, 80, 0, 0, 7); c.stroke() } c.beginPath(); c.moveTo(-25, -10); c.quadraticCurveTo(0, -40, 25, -10); c.stroke(); noshadow(c);
    c.fillStyle = 'rgba(200,220,240,.12)'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 130, 0, 104, 74, 0, 0, 7); c.fill() } c.restore() };
  OBJ.cash = (c, it) => { const n = it.n || 5; c.save(); for (let i = 0; i < n; i++) { c.save(); c.translate((i % 3) * 230 - 230, Math.floor(i / 3) * 140 - 60 - i * 8); c.rotate((rnd(i) - .5) * .2); shadow(c, 14, 8);
      c.fillStyle = '#c8d4bc'; c.fillRect(-200, -90, 400, 180); noshadow(c); c.strokeStyle = '#4a6a4a'; c.lineWidth = 4; c.strokeRect(-186, -76, 372, 152); c.fillStyle = '#7a8a6a'; c.fillRect(-200, -14, 400, 28); c.fillStyle = '#c9b88a'; c.fillRect(-30, -90, 60, 180);
      c.fillStyle = '#3a5a3a'; c.font = `700 40px ${F.serif}`; c.textAlign = 'center'; c.fillText('100', -140, -36); c.fillText('100', 140, 60); c.restore() } c.restore() };
  OBJ.envelope = (c, it) => { const w = 1000, h = 560; c.save(); shadow(c); c.fillStyle = '#e8dcc0'; c.fillRect(-w / 2, -h / 2, w, h); noshadow(c); c.strokeStyle = 'rgba(120,100,70,.4)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-w / 2, -h / 2); c.lineTo(0, 40); c.lineTo(w / 2, -h / 2); c.stroke();
    c.fillStyle = '#2a2a3a'; c.font = `600 56px ${F.hand}`; c.textAlign = 'center'; c.fillText(it.to || '', 0, 170); c.restore() };
  OBJ.rose = (c) => { c.save(); c.strokeStyle = '#2a4a1a'; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(140, 40, 420, 20); c.stroke(); shadow(c, 16, 8);
    for (let i = 0; i < 7; i++) { c.fillStyle = ['#7a0c14', '#9a1420', '#5a0810'][i % 3]; c.beginPath(); c.ellipse(-30 + Math.cos(i) * 24, Math.sin(i * 2) * 24, 70 - i * 6, 50 - i * 4, i, 0, 7); c.fill() } noshadow(c);
    c.fillStyle = '#2a5a1a'; c.beginPath(); c.ellipse(220, 60, 70, 28, .5, 0, 7); c.fill(); c.restore() };
  OBJ.candle = (c) => { c.save(); shadow(c, 16, 10); c.fillStyle = '#efe8d8'; c.fillRect(-50, -260, 100, 300); noshadow(c); c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(20, -260, 30, 300); c.fillStyle = '#c9a24a'; c.beginPath(); c.ellipse(0, 40, 120, 30, 0, 0, 7); c.fill(); c.restore() };

  // ---------- animated layer (drawn sharp, every frame, over the cached table) ----------
  function itemT(c, it) { c.translate(it.x, it.y); c.rotate(it.r || 0); c.scale(it.s || 1, it.s || 1) }
  function anim(c, S, it, L, u) {
    if (it.k === 'paper' && L.lines) {
      const hls = it.hl || []; let t0 = it.hlAt == null ? .6 : it.hlAt; const rate = it.rate || 2.6;
      for (const pi of hls) { const ls = L.lines.filter(l => l.pi === pi), chars = ls.reduce((a, l) => a + l.t.length, 0), words = ls.reduce((a, l) => a + l.t.split(' ').length, 0), d = words / rate; let done = clamp((u - t0) / d) * chars;
        for (const l of ls) { const p = clamp(done / Math.max(1, l.t.length)); done -= l.t.length; if (p <= 0) continue; c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(255,212,80,.85)';
          c.beginPath(); c.moveTo(-L.w / 2 + l.x - 8, -L.h / 2 + l.y - L.fs * .95); c.lineTo(-L.w / 2 + l.x + (l.w + 16) * p, -L.h / 2 + l.y - L.fs * .9); c.lineTo(-L.w / 2 + l.x + (l.w + 16) * p, -L.h / 2 + l.y + L.fs * .3); c.lineTo(-L.w / 2 + l.x - 8, -L.h / 2 + l.y + L.fs * .32); c.closePath(); c.fill(); c.restore() }
        t0 += d + .3 }
      if (it.sign) { const k = clamp((u - (it.sign.at || 1)) / 2.4); if (k > 0) { c.save(); c.beginPath(); c.rect(L.w / 2 - 620, -L.h / 2 + L.signY - 140, 520 * k, 170); c.clip(); c.fillStyle = '#1a2a6a'; c.font = `600 96px ${F.hand}`; c.textAlign = 'left'; c.fillText(it.sign.name || '', L.w / 2 - 600, -L.h / 2 + L.signY - 14); c.restore() } }
      if (it.stamp) stamp(c, it.stamp, -L.w * .1, (L.lines.find(l => l.pi === (it.stampOn || 0)) || { y: L.h * .4 }).y - L.h / 2, u - (it.stampAt || 2), it.stampCol);
    }
    if (it.k === 'ledger') { (it.rows || []).forEach((r, i) => { const y = -L.h / 2 + 230 + i * 120, x = L.w / 2 - 70, k = io(clamp((u - (r.at || 0)) / 1.2)); if (u < (r.at || 0)) return;
      if (r.hl) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(255,212,80,.7)'; c.fillRect(-L.w / 2 + 110, y - 50, (L.w - 180) * io(clamp((u - r.at - .3) / .7)), 100); c.restore() }
      c.textAlign = 'right'; c.font = `400 56px ${F.type}`;
      if (r.word) { c.fillStyle = RED; c.globalAlpha = k; c.fillText(r.word, x, y + 8); c.globalAlpha = 1; return }
      c.fillStyle = '#1e2a22'; c.fillText(money((r.amount || 0) * k), x, y + 8);
      if (r.now != null) { const sk = clamp((u - (r.nowAt == null ? 3 : r.nowAt)) / .4); if (sk > 0) { c.font = `400 56px ${F.type}`; const w = c.measureText(money(r.amount || 0)).width; c.strokeStyle = RED; c.lineWidth = 7; c.beginPath(); c.moveTo(x, y - 8); c.lineTo(x - w * sk, y - 14); c.stroke();
        const nk = o3(clamp((u - (r.nowAt == null ? 3 : r.nowAt) - .4) / .5)); c.globalAlpha = nk; c.fillStyle = RED; c.font = `600 76px ${F.hand}`; c.fillText(r.nowWord || money(r.now), x - w - 40, y + 4); c.globalAlpha = 1 } } }) }
    if (it.k === 'cheque') { const at = it.at || .5, h = L.h, w = L.w; c.save(); c.translate(-w / 2, -h / 2); c.fillStyle = '#1a2a6a'; c.textAlign = 'left';
      const wr = (txt, x, y, t, size) => { const k = clamp((u - t) / Math.max(.5, txt.length * .05)); if (k <= 0) return; c.save(); c.font = `600 ${size}px ${F.hand}`; const tw = c.measureText(txt).width; c.beginPath(); c.rect(x - 10, y - size, (tw + 20) * k, size * 1.4); c.clip(); c.fillText(txt, x, y); c.restore() };
      wr(it.to || '', 400, h * .42 - 6, at, 64); wr(money(it.amount || 0).slice(1), w - 400, h * .42 - 2, at + 1.2, 58); wr(it.words || '', 80, h * .64 - 6, at + 2, 52); wr(it.memo || '', 180, h * .88 - 6, at + 3.2, 46); if (it.sign) wr(it.sign, w - 600, h * .88 - 6, at + 3.8, 60); c.restore() }
    if (it.k === 'book') { (it.rows || []).forEach((r, i) => { const t = (it.at || .5) + i * 1.2, k = clamp((u - t) / 1); if (k <= 0) return; const y = -L.h / 2 + 140 + (i + 1) * 70 - 10;
      c.save(); c.fillStyle = '#1a2a5a'; c.font = `600 50px ${F.hand}`; const txt = r; c.beginPath(); c.rect(-L.w / 2 + 60, y - 50, (L.w / 2 - 120) * k, 70); c.clip(); c.textAlign = 'left'; c.fillText(txt, -L.w / 2 + 70, y); c.restore() }) }
  }
  function stamp(c, text, x, y, t, col) { const k = clamp(t / .22); if (k <= 0) return; c.save(); c.translate(x, y); c.rotate(-.13); const s = 1.8 - .8 * o3(k); c.scale(s, s); c.globalAlpha = .88 * k; c.strokeStyle = col || RED; c.fillStyle = col || RED; c.lineWidth = 7;
    c.font = `700 70px ${F.title}`; c.letterSpacing = '6px'; const w = c.measureText(text).width + 60; c.strokeRect(-w / 2, -58, w, 100); c.strokeRect(-w / 2 + 10, -48, w - 20, 80); c.textAlign = 'center'; c.fillText(text, 0, 14); c.letterSpacing = '0px';
    c.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 70; i++) { c.beginPath(); c.arc((rnd(i) - .5) * w, (rnd(i + 3) - .5) * 100, 2 + rnd(i + 5) * 5, 0, 7); c.fill() } c.restore() }
  function overlayMarks(c, S, u) {   // handwriting, red circles, strings: these sit on top of everything
    for (const it of S.items || []) {
      if (it.k === 'note') { const t = it.at || 1, txt = it.text || '', k = clamp((u - t) / Math.max(.6, txt.length * .06)); if (k <= 0) continue; c.save(); itemT(c, it); c.font = `600 ${it.size || 80}px ${F.hand}`; c.fillStyle = it.col || RED; const tw = c.measureText(txt).width; c.beginPath(); c.rect(-20, -(it.size || 80), (tw + 40) * k, (it.size || 80) * 1.5); c.clip(); c.textAlign = 'left'; c.fillText(txt, 0, 0); c.restore() }
      if (it.k === 'circle') { const k = clamp((u - (it.at || 1)) / .8); if (k <= 0) continue; c.save(); itemT(c, it); c.strokeStyle = it.col || RED; c.lineWidth = it.lw || 9; c.lineCap = 'round'; c.beginPath(); const a0 = -2.2; for (let a = 0; a <= Math.PI * 2.15 * k; a += .05) { const rr = 1 + Math.sin(a * 3 + 1) * .03; const px = Math.cos(a0 + a) * it.rx * rr, py = Math.sin(a0 + a) * it.ry * rr; a ? c.lineTo(px, py) : c.moveTo(px, py) } c.stroke(); c.restore() }
      if (it.k === 'underline') { const k = clamp((u - (it.at || 1)) / .5); if (k <= 0) continue; c.save(); itemT(c, it); c.strokeStyle = it.col || RED; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(it.w * k * .5, 10, it.w * k, -4); c.stroke(); c.restore() }
    }
    for (const [x1, y1, x2, y2, at] of S.strings || []) { const k = io(clamp((u - (at || 0)) / .8)); if (k <= 0) continue; const ex = lerp(x1, x2, k), ey = lerp(y1, y2, k);
      c.save(); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 6; c.beginPath(); c.moveTo(x1 + 8, y1 + 14); c.quadraticCurveTo((x1 + ex) / 2 + 8, Math.max(y1, ey) + 50, ex + 8, ey + 14); c.stroke();
      c.strokeStyle = '#b3161c'; c.lineWidth = 5; c.beginPath(); c.moveTo(x1, y1); c.quadraticCurveTo((x1 + ex) / 2, Math.max(y1, ey) + 40, ex, ey); c.stroke(); for (const [px, py] of [[x1, y1], [ex, ey]]) { c.fillStyle = '#d8d0c0'; c.beginPath(); c.arc(px, py, 12, 0, 7); c.fill() } c.restore() }
  }

  // ---------- the cached table (sharp + blurred) ----------
  const CACHE = new Map();
  function build(S) {
    const key = S._tk || (S._tk = JSON.stringify([S.bg, S.lamp, S.night, S.seed, (S.items || []).map(i => Object.assign({}, i, { at: (i.at || 0) > 0 ? 1 : 0 }))]));
    if (CACHE.has(key)) return CACHE.get(key);
    const sharp = mk(WW, WH), c = sharp.getContext('2d'); surface(c, S.bg || 'walnut', S.seed || 0); const lays = [];
    for (const it of S.items || []) { const L = {}; lays.push(L); const f = OBJ[it.k]; if (!f) continue; if ((it.at || 0) > 0) continue;   // items that slide in later are drawn live
      c.save(); itemT(c, it); f(c, it, L); c.restore() }
    lampPool(c, S.lamp, S.night);
    const blur = mk(WW / 2, WH / 2), b = blur.getContext('2d'); b.filter = 'blur(9px)'; b.drawImage(sharp, 0, 0, WW / 2, WH / 2);
    // layouts of live items too (measured on a scratch canvas)
    const scratch = mk(10, 10).getContext('2d'); (S.items || []).forEach((it, i) => { if ((it.at || 0) > 0 && OBJ[it.k]) { const L = lays[i]; const tmp = mk(4000, 4000).getContext('2d'); tmp.translate(2000, 2000); OBJ[it.k](tmp, it, L) } });
    const e = { sharp, blur, lays }; CACHE.set(key, e); if (CACHE.size > 5) CACHE.delete(CACHE.keys().next().value); return e;
  }
  let TMP = null;
  SH['table'] = (c, W, H, S, t, env) => {
    G.SCENE_STORY = (env && env.story) || G.SCENE_STORY;
    const u = S.u, d = S.dur || 8, e = build(S), k = io(clamp(u / Math.max(1.2, d * .9)));
    const cm = S.cam || [[WW / 2, WH / 2, 1.15], [WW / 2, WH / 2, 1.3]], cx = lerp(cm[0][0], cm[1][0], k) + Math.sin(u * .7) * 6, cy = lerp(cm[0][1], cm[1][1], k) + Math.cos(u * .53) * 5, z = lerp(cm[0][2], cm[1][2], k), sc = W / WW * z;
    const T = ctx => { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.translate(W / 2, H / 2); ctx.scale(sc, sc); ctx.translate(-cx, -cy) };
    const fk = S.focus2 ? io(clamp((u - (S.focusAt || 2)) / 1.1)) : 0, fp = S.focus ? [lerp(S.focus[0], (S.focus2 || S.focus)[0], fk), lerp(S.focus[1], (S.focus2 || S.focus)[1], fk)] : [cx, cy];
    const rackBlur = S.focus2 ? Math.sin(fk * Math.PI) : 0;
    c.save(); T(c); c.drawImage(e.blur, 0, 0, WW, WH);
    if (!TMP || TMP.width !== W) TMP = mk(W, H); const tc = TMP.getContext('2d'); tc.setTransform(1, 0, 0, 1, 0, 0); tc.clearRect(0, 0, W, H); T(tc); tc.drawImage(e.sharp, 0, 0);
    // live items (sliding in) on the sharp layer
    (S.items || []).forEach((it, i) => { if (!((it.at || 0) > 0) || !OBJ[it.k]) return; const a = o3(clamp((u - it.at) / .6)); if (a <= 0) return; tc.save(); tc.translate((1 - a) * (it.from || [0, 300])[0], (1 - a) * (it.from || [0, 300])[1]); tc.globalAlpha = a; itemT(tc, it); OBJ[it.k](tc, it, e.lays[i]); tc.restore() });
    (S.items || []).forEach((it, i) => { if (it.k === 'paper' || it.k === 'ledger' || it.k === 'cheque' || it.k === 'book') { if ((it.at || 0) > u) return; tc.save(); itemT(tc, it); anim(tc, S, it, e.lays[i], u - (it.at || 0)); tc.restore() } });
    overlayMarks(tc, S, u);
    { const SZ = { collar: [640, 760], tiara: [700, 420], gavel: [520, 560], pen: [660, 70], glasses: [520, 200], cash: [720, 460], cal: [520, 600], rose: [520, 260], candle: [260, 420], key: [640, 560], envelope: [1000, 560] };
      (S.items || []).forEach((it, i) => { if (!OBJ[it.k] || it.bleed || (it.at || 0) > u) return; const L = e.lays[i] || {}, sz = SZ[it.k] || [L.w || 800, L.h || 600], s2 = it.s || 1, hw = sz[0] * s2 / 2, hh = sz[1] * s2 / 2;
        const X = v => W / 2 + (v - cx) * sc, Y = v => H / 2 + (v - cy) * sc; (G.__OBJ || (G.__OBJ = [])).push([it.k + (it.name ? ' ' + it.name : it.title ? ' ' + it.title : ''), X(it.x - hw), Y(it.y - hh), X(it.x + hw), Y(it.y + hh), u, d, 'table']) }) }
    // shallow focus: keep a soft ellipse around the focus point sharp
    tc.setTransform(1, 0, 0, 1, 0, 0); const sx = W / 2 + (fp[0] - cx) * sc, sy = H / 2 + (fp[1] - cy) * sc, r1 = W * (S.dof == null ? .42 : lerp(.9, .25, S.dof)) * (1 - rackBlur * .6);
    tc.globalCompositeOperation = 'destination-in'; const g = tc.createRadialGradient(sx, sy, r1 * .45, sx, sy, r1); g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,0)'); tc.fillStyle = g; tc.fillRect(0, 0, W, H); tc.globalCompositeOperation = 'source-over';
    c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(TMP, 0, 0);
    // light: a warm key from the lamp side, a beam with drifting dust, grade, grain, vignette
    if (S.shaft !== false) { c.save(); c.globalCompositeOperation = 'lighter'; const bx = W * .18; const gb = c.createLinearGradient(bx, 0, bx + W * .5, H); gb.addColorStop(0, 'rgba(255,214,160,.05)'); gb.addColorStop(1, 'rgba(255,214,160,0)'); c.fillStyle = gb;
      c.beginPath(); c.moveTo(bx - W * .05, -10); c.lineTo(bx + W * .12, -10); c.lineTo(bx + W * .62, H); c.lineTo(bx + W * .3, H); c.closePath(); c.fill();
      for (let i = 0; i < 46; i++) { const px = (rnd(i) * W * .55 + bx - W * .02 + Math.sin(u * .3 + i) * 30 + u * 6 * (rnd(i + 1) - .5)) % W, py = (rnd(i + 2) * H + u * (8 + rnd(i + 3) * 14)) % H, a = .25 + .35 * Math.sin(u * 1.3 + i); c.fillStyle = `rgba(255,230,190,${Math.max(0, a) * .5})`; c.beginPath(); c.arc(px, py, 1.5 + rnd(i + 4) * 2.5, 0, 7); c.fill() } c.restore() }
    finish(c, W, H, S);
    if ((S.tags || S.figs || S.spot || S.props2) && G.REF_OVERLAY) { c.save(); c.setTransform(1, 0, 0, 1, 0, 0); G.REF_OVERLAY(c, W, H, Object.assign({}, S, { props: S.props2 || [] }), u, (x, y) => [x * W, y * H], G.SCENE_STORY); c.restore() }
    // titles (screen space)
    if (S.title) { const a = o3(clamp((u - (S.title.at || .6)) / .7)); if (a > 0) { c.save(); c.globalAlpha = a; const tg = c.createLinearGradient(0, H - 330, 0, H); tg.addColorStop(0, 'rgba(0,0,0,0)'); tg.addColorStop(1, 'rgba(0,0,0,.75)'); c.fillStyle = tg; c.fillRect(0, H - 330, W, 330); c.textAlign = 'left'; c.shadowColor = 'rgba(0,0,0,.8)'; c.shadowBlur = 18; c.fillStyle = '#f3e7cf'; c.font = `600 64px ${F.title}`; c.letterSpacing = '4px'; c.fillText(S.title.text, 110 - (1 - a) * 30, H - 215); (G.__TXT || (G.__TXT = [])).push([S.title.text, 110, H - 265, 110 + c.measureText(S.title.text).width, H - 200]); c.letterSpacing = '0px';
      if (S.title.sub) { c.font = `italic 300 40px ${F.title}`; c.fillStyle = 'rgba(243,231,207,.8)'; c.fillText(S.title.sub, 112, H - 165) } c.fillStyle = GOLD; c.fillRect(110, H - 195, 260 * a, 3); c.restore() } }
    if (S.big) { const b = S.big, a = o3(clamp((u - (b.at || .4)) / .6)); if (a > 0) { const v = b.word || ((b.prefix || '') + (b.value != null ? Math.round(b.value * io(clamp((u - (b.at || .4)) / (b.dur || 1.6)))).toLocaleString('en-US') : '') + (b.suffix || ''));
      c.save(); c.globalAlpha = a; c.textAlign = 'center'; c.shadowColor = 'rgba(0,0,0,.85)'; c.shadowBlur = 30; c.fillStyle = '#f3e7cf'; c.font = `700 ${b.size || 150}px ${F.disp}`; c.fillText(v, W / 2, H * .5 + 50); if (b.sub) { c.font = `italic 300 50px ${F.title}`; c.fillStyle = GOLD; c.fillText(b.sub, W / 2, H * .5 + 130) } c.restore() } }
    c.restore();
  };
  // the shared finish for this channel: teal-amber grade, halation-like bloom on highlights, grain, vignette, thin letterbox
  let NZ = null;
  function finish(c, W, H, S) {
    c.save(); c.globalCompositeOperation = 'soft-light'; const g = c.createLinearGradient(0, 0, W, H); g.addColorStop(0, 'rgba(30,70,90,.35)'); g.addColorStop(1, 'rgba(255,170,90,.28)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
    const v = c.createRadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, W * .72); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.6)'); c.fillStyle = v; c.fillRect(0, 0, W, H);
    if (!NZ) { NZ = mk(256, 256); const k = NZ.getContext('2d'), d = k.createImageData(256, 256); for (let i = 0; i < d.data.length; i += 4) { const q = Math.random() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = q; d.data[i + 3] = 255 } k.putImageData(d, 0, 0) }
    c.save(); c.globalAlpha = .06; c.globalCompositeOperation = 'overlay'; const ox = (Math.random() * 256) | 0, oy = (Math.random() * 256) | 0; for (let x = -ox; x < W; x += 256) for (let y = -oy; y < H; y += 256) c.drawImage(NZ, x, y); c.restore();
  }

  // pop-ups (names, money, years) in this channel's style: no boxes, serif type between thin gold rules
  const POP0 = G.SCENE_POP;
  G.SCENE_POP = (c, W, H, P) => {
    if (!(typeof LW === 'function' && LW())) return POP0(c, W, H, P);
    const u = P.u, d = P.dur || 2.4, a = o3(clamp(u / .45)) * (1 - clamp((u - d + .4) / .4)); if (a <= 0) return;
    c.save(); c.globalAlpha = a; c.shadowColor = 'rgba(0,0,0,.9)'; c.shadowBlur = 22; c.textBaseline = 'alphabetic';
    if (P.kind === 'name') { const x = 110, y = 210 + (1 - a) * 14; c.fillStyle = GOLD; c.fillRect(x, y - 70, 70 * a, 3); c.font = `600 62px ${F.title}`; c.fillStyle = '#f3e7cf'; c.textAlign = 'left'; c.fillText(P.text, x, y);
      if (P.sub) { c.font = `italic 300 36px ${F.title}`; c.fillStyle = 'rgba(243,231,207,.85)'; c.fillText(P.sub, x + 2, y + 48) } c.restore(); return }
    if (P.kind !== 'big') { c.restore(); return }   // automatic money/year pop-ups: the documents on the table already show them
    const y = H * .2 + (1 - a) * 16, big = P.kind === 'year' ? 96 : 118; c.textAlign = 'center'; c.font = `700 ${big}px ${F.disp}`; c.fillStyle = '#f3e7cf'; c.fillText(P.text, W / 2, y);
    const tw = c.measureText(P.text).width; c.shadowBlur = 0; c.fillStyle = GOLD; const k = io(clamp((u - .15) / .6)); c.fillRect(W / 2 - tw / 2 - 40 - 140 * k, y - big * .33, 140 * k, 2); c.fillRect(W / 2 + tw / 2 + 40, y - big * .33, 140 * k, 2);
    if (P.label) { c.font = `italic 300 38px ${F.title}`; c.fillStyle = GOLD; c.fillText(P.label, W / 2, y + 54) }
    c.restore() };
  G.LW_FINISH = finish; G.LW_OBJ = OBJ;
})(window);
