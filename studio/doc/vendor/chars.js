// Smoke & Borders characters: bold-outlined cartoon busts (no countryballs).
// drawChar(ctx, x, y, H, spec, t)  draws a bust whose bottom centre is (x, y) and height is H.
// spec: {coat, coat2 (lapels/facings), skin, hair, hairStyle (bald|short|wig|franklin|long|none), hat (none|tricorn|bicorne|crown|helmet|roman|tophat|kepi|fur|mitre|turban),
//        hatCol, trim, beard (none|mustache|full|stubble), glasses, mood (neutral|angry|shock|sad|smug|happy|grim), facing (-1 left, 1 right), medal, sash, epaulettes}
(function (G) {
  const INK = '#1b120c';
  const shade = (hex, k) => { const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
    const f = v => Math.max(0, Math.min(255, Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k))); return '#' + [f(r), f(g), f(b)].map(v => v.toString(16).padStart(2, '0')).join('') };
  function outline(c, w) { c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = INK; c.lineWidth = w; c.stroke() }
  function ell(c, x, y, rx, ry, r = 0) { c.beginPath(); c.ellipse(x, y, rx, ry, r, 0, Math.PI * 2) }
  G.drawChar = function (c, x, y, H, s, t = 0) {
    s = Object.assign({ coat: '#2f4a7a', coat2: '#e9e2d0', skin: '#f2c9a0', hair: '#6b4a2b', hairStyle: 'short', hat: 'none', hatCol: '#1c1c1c', trim: '#d4a72c',
      beard: 'none', mood: 'neutral', facing: 1 }, s || {});
    const R = H * 0.235, hx = x + s.facing * R * 0.05, hy = y - H * 0.6, lw = Math.max(2, R * 0.085), f = s.facing;
    c.save();
    // ---------- coat / bust ----------
    const sw = H * 0.5, top = y - H * 0.33;
    c.beginPath(); c.moveTo(x - sw, y); c.bezierCurveTo(x - sw, top + H * .05, x - sw * .7, top - H * .02, x - R * .55, top - H * .03);
    c.lineTo(x + R * .55, top - H * .03); c.bezierCurveTo(x + sw * .7, top - H * .02, x + sw, top + H * .05, x + sw, y); c.closePath();
    c.fillStyle = s.coat; c.fill();
    const coatPath = () => { c.beginPath(); c.moveTo(x - sw, y); c.bezierCurveTo(x - sw, top + H * .05, x - sw * .7, top - H * .02, x - R * .55, top - H * .03);
      c.lineTo(x + R * .55, top - H * .03); c.bezierCurveTo(x + sw * .7, top - H * .02, x + sw, top + H * .05, x + sw, y); c.closePath() };
    c.save(); coatPath(); c.clip(); c.fillStyle = shade(s.coat, -.28); c.beginPath(); c.moveTo(x + f * R * .1, top - H * .1); c.lineTo(x + f * sw * 1.1, top); c.lineTo(x + f * sw * 1.1, y + 5); c.lineTo(x + f * R * .4, y + 5); c.fill(); c.restore();
    coatPath(); outline(c, lw);
    // facings / lapels
    c.fillStyle = s.coat2; c.beginPath(); c.moveTo(x - R * .55, top - H * .03); c.lineTo(x - R * .05, y); c.lineTo(x - R * .95, y); c.lineTo(x - R * 1.0, top + H * .06); c.closePath(); c.fill(); outline(c, lw * .7);
    c.beginPath(); c.moveTo(x + R * .55, top - H * .03); c.lineTo(x + R * .05, y); c.lineTo(x + R * .95, y); c.lineTo(x + R * 1.0, top + H * .06); c.closePath(); c.fill(); outline(c, lw * .7);
    // cravat / shirt
    c.fillStyle = '#fbf6ea'; c.beginPath(); c.moveTo(x - R * .42, top - H * .03); c.quadraticCurveTo(x, top + H * .16, x + R * .42, top - H * .03); c.quadraticCurveTo(x, top + H * .05, x - R * .42, top - H * .03); c.fill(); outline(c, lw * .6);
    if (s.sash) { c.save(); c.beginPath(); c.moveTo(x - sw * .8, top + H * .05); c.lineTo(x - sw * .6, top - H * .0); c.lineTo(x + sw * .9, y); c.lineTo(x + sw * .55, y); c.closePath(); c.fillStyle = s.sash; c.fill(); outline(c, lw * .6); c.restore() }
    if (s.epaulettes) for (const k of [-1, 1]) { ell(c, x + k * sw * .72, top + H * .03, R * .42, R * .16, k * .25); c.fillStyle = s.trim; c.fill(); outline(c, lw * .6) }
    if (s.medal) { ell(c, x - f * R * .9, top + H * .17, R * .13, R * .13); c.fillStyle = s.trim; c.fill(); outline(c, lw * .5) }
    // buttons
    c.fillStyle = s.trim; for (let i = 0; i < 3; i++) { ell(c, x + R * .78 * (i % 2 ? 1 : -1) * 0 - R * .72, top + H * (.12 + i * .07), R * .055, R * .055); c.fill(); ell(c, x + R * .72, top + H * (.12 + i * .07), R * .055, R * .055); c.fill() }
    // ---------- neck ----------
    c.fillStyle = shade(s.skin, -.12); c.fillRect(hx - R * .32, hy + R * .6, R * .64, R * .55);
    // ---------- hair behind the head ----------
    const hairCol = s.hair;
    if (s.hairStyle === 'wig') { for (const k of [-1, 1]) { ell(c, hx + k * R * 1.0, hy + R * .25, R * .32, R * .5); c.fillStyle = hairCol; c.fill(); outline(c, lw * .8) } ell(c, hx - f * R * .8, hy + R * .55, R * .22, R * .35); c.fillStyle = hairCol; c.fill(); outline(c, lw * .7) }
    if (s.hairStyle === 'franklin' || s.hairStyle === 'long') { c.beginPath(); c.moveTo(hx - R * 1.02, hy - R * .1); c.quadraticCurveTo(hx - R * 1.25, hy + R * 1.0, hx - R * .7, hy + R * 1.15); c.lineTo(hx + R * .7, hy + R * 1.15); c.quadraticCurveTo(hx + R * 1.25, hy + R * 1.0, hx + R * 1.02, hy - R * .1); c.closePath(); c.fillStyle = hairCol; c.fill(); outline(c, lw * .8) }
    if (s.hairStyle === 'flowing') {   // long hair falling past the shoulders (women)
      c.beginPath(); c.moveTo(hx - R * 1.05, hy - R * .3); c.bezierCurveTo(hx - R * 1.45, hy + R * .6, hx - R * 1.35, hy + R * 1.6, hx - R * 1.05, hy + R * 1.95);
      c.lineTo(hx + R * 1.05, hy + R * 1.95); c.bezierCurveTo(hx + R * 1.35, hy + R * 1.6, hx + R * 1.45, hy + R * .6, hx + R * 1.05, hy - R * .3); c.closePath();
      c.fillStyle = hairCol; c.fill(); outline(c, lw * .8) }
    // ---------- head ----------
    if (s.hairStyle !== 'flowing') {
    ell(c, hx - R * 1.0, hy + R * .1, R * .17, R * .24); c.fillStyle = s.skin; c.fill(); outline(c, lw * .7);
    ell(c, hx + R * 1.0, hy + R * .1, R * .17, R * .24); c.fill(); outline(c, lw * .7); }
    c.beginPath(); c.moveTo(hx - R * .98, hy - R * .25); c.bezierCurveTo(hx - R * 1.02, hy - R * 1.15, hx + R * 1.02, hy - R * 1.15, hx + R * .98, hy - R * .25);
    c.bezierCurveTo(hx + R * .98, hy + R * .55, hx + R * .55, hy + R * 1.0, hx, hy + R * 1.02); c.bezierCurveTo(hx - R * .55, hy + R * 1.0, hx - R * .98, hy + R * .55, hx - R * .98, hy - R * .25); c.closePath();
    c.fillStyle = s.skin; c.fill(); c.save(); c.clip(); c.fillStyle = shade(s.skin, -.13); ell(c, hx + f * R * .95, hy + R * .2, R * .45, R * 1.3); c.fill();
    c.fillStyle = 'rgba(255,120,110,.18)'; ell(c, hx - R * .5, hy + R * .38, R * .2, R * .12); c.fill(); ell(c, hx + R * .5, hy + R * .38, R * .2, R * .12); c.fill(); c.restore();
    c.beginPath(); c.moveTo(hx - R * .98, hy - R * .25); c.bezierCurveTo(hx - R * 1.02, hy - R * 1.15, hx + R * 1.02, hy - R * 1.15, hx + R * .98, hy - R * .25);
    c.bezierCurveTo(hx + R * .98, hy + R * .55, hx + R * .55, hy + R * 1.0, hx, hy + R * 1.02); c.bezierCurveTo(hx - R * .55, hy + R * 1.0, hx - R * .98, hy + R * .55, hx - R * .98, hy - R * .25); outline(c, lw);
    // ---------- face ----------
    const m = s.mood, ey = hy + R * .02, ex = R * .38, blink = ((t * 1.0 + x * .001) % 4.2) < .1;
    for (const k of [-1, 1]) {
      const cx = hx + k * ex + f * R * .06, wide = m === 'shock' ? 1.25 : 1, lid = m === 'smug' ? .5 : m === 'grim' ? .7 : 1;
      ell(c, cx, ey, R * .17 * wide, R * .2 * wide * (blink ? .12 : lid)); c.fillStyle = '#fff'; c.fill(); outline(c, lw * .55);
      if (!blink) { ell(c, cx + f * R * .05, ey + R * .02, R * (m === 'shock' ? .06 : .085), R * (m === 'shock' ? .06 : .1) * lid); c.fillStyle = INK; c.fill() }
      if (m === 'smug' || m === 'grim') { c.beginPath(); c.moveTo(cx - R * .19, ey - R * .2 * lid + R * .02); c.lineTo(cx + R * .19, ey - R * .2 * lid + R * .02); outline(c, lw * .6) }
      // brows
      c.beginPath(); const by = ey - R * .32;
      if (m === 'angry' || m === 'grim') { c.moveTo(cx + k * R * .2, by - R * .1); c.lineTo(cx - k * R * .16, by + R * .07) }
      else if (m === 'sad') { c.moveTo(cx + k * R * .2, by + R * .05); c.lineTo(cx - k * R * .16, by - R * .1) }
      else if (m === 'shock') { c.moveTo(cx - R * .18, by - R * .1); c.quadraticCurveTo(cx, by - R * .22, cx + R * .18, by - R * .1) }
      else if (m === 'smug' && k === f) { c.moveTo(cx - R * .18, by - R * .14); c.quadraticCurveTo(cx, by - R * .26, cx + R * .18, by - R * .12) }
      else { c.moveTo(cx - R * .18, by - R * .02); c.quadraticCurveTo(cx, by - R * .1, cx + R * .18, by - R * .02) }
      c.lineWidth = R * .1; c.strokeStyle = s.hairStyle === 'wig' || s.hair === '#efeae0' ? '#6d665d' : shade(hairCol, -.35); c.lineCap = 'round'; c.stroke()
    }
    if (s.glasses) for (const k of [-1, 1]) { ell(c, hx + k * ex + f * R * .06, ey, R * .21, R * .17); c.strokeStyle = INK; c.lineWidth = lw * .5; c.stroke() }
    // nose
    c.beginPath(); c.moveTo(hx + f * R * .1, ey + R * .05); c.quadraticCurveTo(hx + f * R * .28, ey + R * .32, hx + f * R * .02, ey + R * .36); outline(c, lw * .6);
    // mouth
    const my = hy + R * .62; c.beginPath();
    if (s.talk > 0) { ell(c, hx, my + R * .03, R * (.12 + .05 * s.talk), R * (.025 + .15 * s.talk)); c.fillStyle = '#5a1d14'; c.fill(); outline(c, lw * .6) }   // speaking: only the mouth moves
    else if (m === 'shock') { ell(c, hx, my + R * .02, R * .13, R * .17); c.fillStyle = '#5a1d14'; c.fill(); outline(c, lw * .6) }
    else if (m === 'happy') { c.moveTo(hx - R * .25, my - R * .04); c.quadraticCurveTo(hx, my + R * .2, hx + R * .25, my - R * .04); c.closePath(); c.fillStyle = '#5a1d14'; c.fill(); outline(c, lw * .6) }
    else if (m === 'smug') { c.moveTo(hx - R * .18, my + R * .02); c.quadraticCurveTo(hx + R * .05, my + R * .06, hx + f * R * .26, my - R * .08); outline(c, lw * .65) }
    else if (m === 'angry') { c.moveTo(hx - R * .24, my + R * .08); c.quadraticCurveTo(hx, my - R * .08, hx + R * .24, my + R * .08); outline(c, lw * .7) }
    else if (m === 'sad') { c.moveTo(hx - R * .2, my + R * .08); c.quadraticCurveTo(hx, my - R * .04, hx + R * .2, my + R * .08); outline(c, lw * .6);
      c.beginPath(); c.moveTo(hx - ex, ey + R * .22); c.quadraticCurveTo(hx - ex - R * .06, ey + R * .38, hx - ex, ey + R * .42); c.quadraticCurveTo(hx - ex + R * .06, ey + R * .38, hx - ex, ey + R * .22); c.fillStyle = '#7fd3ff'; c.fill() }
    else { c.moveTo(hx - R * .18, my); c.lineTo(hx + R * .18, my); outline(c, lw * .6) }
    // facial hair
    if (s.beard === 'toothbrush') { c.fillStyle = s.hair; c.fillRect(hx + f * R * .06 - R * .13, my - R * .2, R * .26, R * .13); outline(c, lw * .35) }
    if (s.beard === 'mustache' || s.beard === 'full') { c.beginPath(); c.moveTo(hx, my - R * .14); c.quadraticCurveTo(hx - R * .3, my - R * .2, hx - R * .36, my - R * .02); c.quadraticCurveTo(hx - R * .15, my - R * .08, hx, my - R * .07);
      c.quadraticCurveTo(hx + R * .15, my - R * .08, hx + R * .36, my - R * .02); c.quadraticCurveTo(hx + R * .3, my - R * .2, hx, my - R * .14); c.fillStyle = hairCol; c.fill(); outline(c, lw * .5) }
    if (s.beard === 'full') { c.beginPath(); c.moveTo(hx - R * .9, hy + R * .1); c.quadraticCurveTo(hx - R * .9, hy + R * 1.35, hx, hy + R * 1.45); c.quadraticCurveTo(hx + R * .9, hy + R * 1.35, hx + R * .9, hy + R * .1);
      c.quadraticCurveTo(hx + R * .6, hy + R * .8, hx + R * .3, my + R * .12); c.lineTo(hx - R * .3, my + R * .12); c.quadraticCurveTo(hx - R * .6, hy + R * .8, hx - R * .9, hy + R * .1); c.fillStyle = hairCol; c.fill(); outline(c, lw * .7) }
    // ---------- hair on top ----------
    if (s.hairStyle === 'flowing') {   // centre-parted fringe framing the face
      for (const k of [-1, 1]) { c.beginPath(); c.moveTo(hx, hy - R * 1.02); c.bezierCurveTo(hx + k * R * .7, hy - R * 1.1, hx + k * R * 1.12, hy - R * .7, hx + k * R * 1.02, hy + R * .25);
        c.quadraticCurveTo(hx + k * R * .92, hy - R * .45, hx + k * R * .25, hy - R * .72); c.closePath(); c.fillStyle = hairCol; c.fill(); outline(c, lw * .7) } }
    if (s.female) {
      for (const k of [-1, 1]) { const cx = hx + k * R * .38 + f * R * .06; c.beginPath(); c.moveTo(cx + k * R * .14, ey - R * .12); c.lineTo(cx + k * R * .27, ey - R * .22); c.lineWidth = lw * .5; c.strokeStyle = INK; c.lineCap = 'round'; c.stroke();
        ell(c, hx + k * R * 1.0, hy + R * .48, R * .07, R * .07); c.fillStyle = s.trim; c.fill(); outline(c, lw * .35) } }
    if (s.hat === 'sailor') { c.beginPath(); c.moveTo(hx - R * .95, hy - R * .55); c.quadraticCurveTo(hx, hy - R * 1.55, hx + R * .95, hy - R * .55); c.closePath(); c.fillStyle = '#f7f7f2'; c.fill(); outline(c, lw * .7);
      ell(c, hx, hy - R * .55, R * 1.08, R * .2); c.fillStyle = '#f7f7f2'; c.fill(); outline(c, lw * .7) }
    if (s.hat === 'diadem') { c.beginPath(); c.moveTo(hx - R * .9, hy - R * .62); c.quadraticCurveTo(hx, hy - R * 1.02, hx + R * .9, hy - R * .62); c.lineWidth = R * .13; c.strokeStyle = s.hatCol; c.lineCap = 'round'; c.stroke();
      ell(c, hx, hy - R * .84, R * .1, R * .12); c.fillStyle = s.trim2 || '#c0392b'; c.fill(); outline(c, lw * .45) }
    if (s.hairStyle === 'short') { c.beginPath(); c.moveTo(hx - R * .99, hy - R * .1); c.bezierCurveTo(hx - R * 1.05, hy - R * 1.25, hx + R * 1.05, hy - R * 1.25, hx + R * .99, hy - R * .1); c.quadraticCurveTo(hx + R * .7, hy - R * .6, hx + R * .1, hy - R * .55); c.quadraticCurveTo(hx - R * .6, hy - R * .55, hx - R * .99, hy - R * .1); c.fillStyle = hairCol; c.fill(); outline(c, lw * .8) }
    if (s.hairStyle === 'wig') { c.beginPath(); c.moveTo(hx - R * .99, hy - R * .05); c.bezierCurveTo(hx - R * 1.1, hy - R * 1.3, hx + R * 1.1, hy - R * 1.3, hx + R * .99, hy - R * .05); c.quadraticCurveTo(hx + R * .8, hy - R * .55, hx, hy - R * .62); c.quadraticCurveTo(hx - R * .8, hy - R * .55, hx - R * .99, hy - R * .05); c.fillStyle = hairCol; c.fill(); outline(c, lw * .8);
      for (const k of [-1, 1]) for (let i = 0; i < 2; i++) { ell(c, hx + k * R * .98, hy - R * .05 + i * R * .32, R * .2, R * .14); c.fillStyle = hairCol; c.fill(); outline(c, lw * .55) } }
    if (s.hairStyle === 'franklin') { c.beginPath(); c.moveTo(hx - R * 1.0, hy - R * .15); c.quadraticCurveTo(hx - R * .95, hy - R * .55, hx - R * .6, hy - R * .6); c.quadraticCurveTo(hx - R * .7, hy - R * .25, hx - R * .82, hy + R * .2); c.closePath(); c.fillStyle = hairCol; c.fill(); outline(c, lw * .6);
      c.beginPath(); c.moveTo(hx + R * 1.0, hy - R * .15); c.quadraticCurveTo(hx + R * .95, hy - R * .55, hx + R * .6, hy - R * .6); c.quadraticCurveTo(hx + R * .7, hy - R * .25, hx + R * .82, hy + R * .2); c.closePath(); c.fill(); outline(c, lw * .6) }
    // ---------- hats ----------
    const hc = s.hatCol, ht = hy - R * .72;
    if (s.hat === 'tricorn') { c.beginPath(); c.moveTo(hx - R * 1.45, ht + R * .05); c.quadraticCurveTo(hx - R * .9, ht - R * .75, hx, ht - R * .55); c.quadraticCurveTo(hx + R * .9, ht - R * .75, hx + R * 1.45, ht + R * .05); c.quadraticCurveTo(hx, ht + R * .3, hx - R * 1.45, ht + R * .05); c.fillStyle = hc; c.fill(); outline(c, lw);
      c.beginPath(); c.moveTo(hx - R * 1.38, ht + R * .02); c.quadraticCurveTo(hx, ht + R * .24, hx + R * 1.38, ht + R * .02); c.strokeStyle = s.trim; c.lineWidth = R * .08; c.stroke() }
    if (s.hat === 'bicorne') { c.beginPath(); c.moveTo(hx - R * 1.55, ht + R * .1); c.quadraticCurveTo(hx, ht - R * 1.05, hx + R * 1.55, ht + R * .1); c.quadraticCurveTo(hx, ht + R * .1, hx - R * 1.55, ht + R * .1); c.fillStyle = hc; c.fill(); outline(c, lw); ell(c, hx, ht - R * .3, R * .14, R * .14); c.fillStyle = s.trim; c.fill(); outline(c, lw * .5) }
    if (s.hat === 'crown') { c.beginPath(); c.moveTo(hx - R * .78, ht + R * .12); c.lineTo(hx - R * .85, ht - R * .5); c.lineTo(hx - R * .42, ht - R * .15); c.lineTo(hx, ht - R * .65); c.lineTo(hx + R * .42, ht - R * .15); c.lineTo(hx + R * .85, ht - R * .5); c.lineTo(hx + R * .78, ht + R * .12); c.closePath();
      c.fillStyle = '#e8b931'; c.fill(); outline(c, lw); for (const k of [-.5, 0, .5]) { ell(c, hx + k * R, ht - R * .0, R * .09, R * .09); c.fillStyle = k ? '#c8102e' : '#1f4fa8'; c.fill() } c.fillStyle = '#8b1020'; c.fillRect(hx - R * .78, ht + R * .02, R * 1.56, R * .12) }
    if (s.hat === 'helmet') { c.beginPath(); c.moveTo(hx - R * 1.2, ht + R * .55); c.bezierCurveTo(hx - R * 1.15, ht - R * .75, hx + R * 1.15, ht - R * .75, hx + R * 1.2, ht + R * .55); c.lineTo(hx + R * .95, ht + R * .45); c.lineTo(hx - R * .95, ht + R * .45); c.closePath(); c.fillStyle = hc; c.fill(); outline(c, lw) }
    if (s.hat === 'roman') { c.beginPath(); c.moveTo(hx - R * 1.05, ht + R * .55); c.bezierCurveTo(hx - R * 1.1, ht - R * .7, hx + R * 1.1, ht - R * .7, hx + R * 1.05, ht + R * .55); c.closePath(); c.fillStyle = '#c9a85a'; c.fill(); outline(c, lw);
      c.beginPath(); c.moveTo(hx - R * .85, ht - R * .05); c.quadraticCurveTo(hx, ht - R * 1.15, hx + R * .85, ht - R * .05); c.quadraticCurveTo(hx, ht - R * .45, hx - R * .85, ht - R * .05); c.fillStyle = s.trim === '#d4a72c' ? '#c8102e' : s.trim; c.fill(); outline(c, lw * .8) }
    if (s.hat === 'tophat') { c.fillStyle = hc; c.beginPath(); c.roundRect(hx - R * .7, ht - R * 1.1, R * 1.4, R * 1.15, R * .1); c.fill(); outline(c, lw); ell(c, hx, ht + R * .08, R * 1.15, R * .2); c.fill(); outline(c, lw) }
    if (s.hat === 'kepi') { c.fillStyle = hc; c.beginPath(); c.moveTo(hx - R * .85, ht + R * .25); c.lineTo(hx - R * .75, ht - R * .55); c.lineTo(hx + R * .75, ht - R * .55); c.lineTo(hx + R * .85, ht + R * .25); c.closePath(); c.fill(); outline(c, lw); c.fillStyle = INK; c.beginPath(); c.ellipse(hx + f * R * .4, ht + R * .3, R * .7, R * .14, 0, 0, Math.PI * 2); c.fill() }
    if (s.hat === 'fur') { c.fillStyle = hc; c.beginPath(); c.roundRect(hx - R * 1.0, ht - R * .75, R * 2.0, R * 1.05, R * .4); c.fill(); outline(c, lw) }
    if (s.hat === 'mitre') { c.beginPath(); c.moveTo(hx - R * .85, ht + R * .3); c.lineTo(hx - R * .5, ht - R * 1.2); c.quadraticCurveTo(hx, ht - R * 1.45, hx + R * .5, ht - R * 1.2); c.lineTo(hx + R * .85, ht + R * .3); c.closePath(); c.fillStyle = hc; c.fill(); outline(c, lw);
      c.beginPath(); c.moveTo(hx - R * .5, ht - R * .1); c.lineTo(hx, ht - R * 1.05); c.lineTo(hx + R * .5, ht - R * .1); c.closePath(); c.fillStyle = s.trim; c.fill(); outline(c, lw * .6) }
    if (s.hat === 'fedora') { c.fillStyle = hc; ell(c, hx, ht + R * .12, R * 1.35, R * .28); c.fill(); outline(c, lw * .7); c.beginPath(); c.roundRect(hx - R * .72, ht - R * .78, R * 1.44, R * .95, R * .35); c.fill(); outline(c, lw * .7);
      c.fillStyle = s.trim || '#222'; c.fillRect(hx - R * .72, ht - R * .05, R * 1.44, R * .18) }
    // WW1 (Smoke & Borders, Western Front): British Brodie, German Pickelhaube (1914) and Stahlhelm (1916), French Adrian
    if (s.hat === 'brodie') { c.fillStyle = hc; ell(c, hx, ht + R * .2, R * 1.45, R * .2); c.fill(); outline(c, lw * .8); c.beginPath(); c.moveTo(hx - R * .85, ht + R * .18); c.bezierCurveTo(hx - R * .8, ht - R * .7, hx + R * .8, ht - R * .7, hx + R * .85, ht + R * .18); c.closePath(); c.fill(); outline(c, lw) }
    if (s.hat === 'pickelhaube') { c.fillStyle = hc; c.beginPath(); c.moveTo(hx - R * .95, ht + R * .35); c.bezierCurveTo(hx - R * .95, ht - R * .75, hx + R * .95, ht - R * .75, hx + R * .95, ht + R * .35); c.closePath(); c.fill(); outline(c, lw);
      c.beginPath(); c.moveTo(hx - R * .12, ht - R * .5); c.lineTo(hx, ht - R * 1.15); c.lineTo(hx + R * .12, ht - R * .5); c.closePath(); c.fillStyle = s.trim || '#c9a85a'; c.fill(); outline(c, lw * .6); c.fillStyle = INK; c.beginPath(); c.ellipse(hx + f * R * .5, ht + R * .38, R * .6, R * .12, 0, 0, Math.PI * 2); c.fill() }
    if (s.hat === 'stahlhelm') { c.fillStyle = hc; c.beginPath(); c.moveTo(hx - R * 1.15, ht + R * .75); c.lineTo(hx - R * 1.0, ht + R * .3); c.bezierCurveTo(hx - R * 1.05, ht - R * .8, hx + R * 1.05, ht - R * .8, hx + R * 1.0, ht + R * .3); c.lineTo(hx + R * 1.15, ht + R * .75); c.lineTo(hx + R * .85, ht + R * .55); c.lineTo(hx - R * .85, ht + R * .55); c.closePath(); c.fill(); outline(c, lw) }
    if (s.hat === 'adrian') { c.fillStyle = hc; ell(c, hx, ht + R * .3, R * 1.2, R * .18); c.fill(); outline(c, lw * .7); c.beginPath(); c.moveTo(hx - R * .9, ht + R * .3); c.bezierCurveTo(hx - R * .9, ht - R * .7, hx + R * .9, ht - R * .7, hx + R * .9, ht + R * .3); c.closePath(); c.fill(); outline(c, lw);
      c.beginPath(); c.moveTo(hx - R * .5, ht - R * .35); c.quadraticCurveTo(hx, ht - R * .95, hx + R * .5, ht - R * .35); c.lineWidth = R * .16; c.strokeStyle = shade(hc, .2); c.stroke() }
    // South Asia 1947 (Smoke & Borders, Ferozepur): the white Gandhi cap and Jinnah's karakul
    if (s.hat === 'gandhi') { c.fillStyle = hc; c.beginPath(); c.moveTo(hx - R * .92, ht + R * .3); c.lineTo(hx - R * .78, ht - R * .3); c.quadraticCurveTo(hx, ht - R * .5, hx + R * .78, ht - R * .3); c.lineTo(hx + R * .92, ht + R * .3); c.closePath(); c.fill(); outline(c, lw * .7); c.strokeStyle = shade(hc, .18); c.lineWidth = lw * .5; c.beginPath(); c.moveTo(hx - R * .8, ht - R * .1); c.lineTo(hx + R * .8, ht - R * .1); c.stroke() }
    if (s.hat === 'karakul') { c.fillStyle = hc; c.beginPath(); c.moveTo(hx - R * .82, ht + R * .3); c.lineTo(hx - R * .72, ht - R * .55); c.quadraticCurveTo(hx, ht - R * .72, hx + R * .72, ht - R * .55); c.lineTo(hx + R * .82, ht + R * .3); c.closePath(); c.fill(); outline(c, lw * .7);
      c.fillStyle = shade(hc, .25); for (let i = 0; i < 14; i++) { ell(c, hx - R * .6 + (i % 7) * R * .2, ht - R * .3 + Math.floor(i / 7) * R * .35, R * .07, R * .05); c.fill() } }
    if (s.hat === 'turban') { for (let i = 0; i < 3; i++) { ell(c, hx, ht + R * .05 - i * R * .3, R * (1.1 - i * .12), R * .4); c.fillStyle = i % 2 ? shade(hc, .15) : hc; c.fill(); outline(c, lw * .7) } }
    c.restore();
  };
  G.CHAR_PRESETS = {
    redcoat: { coat: '#b3202a', coat2: '#f1e6c8', hat: 'tricorn', hatCol: '#1c1a1a', trim: '#e9e2d0', hairStyle: 'wig', hair: '#efeae0' },
    continental: { coat: '#24407a', coat2: '#e7d7a8', hat: 'tricorn', hatCol: '#1c1a1a', trim: '#d4a72c', hairStyle: 'short', hair: '#5a3b22' },
    king_george: { coat: '#9e1b2a', coat2: '#e9d9a6', hat: 'crown', hairStyle: 'wig', hair: '#efeae0', sash: '#1f4fa8', medal: 1, epaulettes: 1 },
    franklin: { coat: '#6b4f33', coat2: '#8a6a47', hairStyle: 'franklin', hair: '#d8d3cb', glasses: 1, skin: '#efc49c' },
    governor: { coat: '#2a3f6b', coat2: '#e9e2d0', hairStyle: 'wig', hair: '#efeae0', trim: '#d4a72c' },
    washington: { coat: '#24407a', coat2: '#e7d7a8', hairStyle: 'wig', hair: '#efeae0', epaulettes: 1, trim: '#d4a72c' },
    hessian: { coat: '#1f3f7a', coat2: '#d21034', hat: 'mitre', hatCol: '#c9a227', trim: '#d21034', hairStyle: 'short', hair: '#3b2a1a', beard: 'mustache' },
    french_officer: { coat: '#eeeadf', coat2: '#1f3f8a', hat: 'tricorn', hatCol: '#1c1a1a', trim: '#d4a72c', hairStyle: 'wig', hair: '#efeae0' },
    lord_north: { coat: '#3a3a3a', coat2: '#d8d1c0', hairStyle: 'wig', hair: '#efeae0', medal: 1, sash: '#1f4fa8' },
    roman: { coat: '#9e1b2a', coat2: '#c9a85a', hat: 'roman', trim: '#c8102e', hairStyle: 'short', hair: '#3b2a1a' },
    hitler: { coat: '#7a6a45', coat2: '#5f5235', trim: '#3a3226', hairStyle: 'short', hair: '#2a1d12', beard: 'toothbrush', skin: '#efc6a0', sash: '#b3202a' },
    us_sailor: { coat: '#1d2f5a', coat2: '#f7f7f2', hat: 'sailor', trim: '#f7f7f2', hairStyle: 'short', hair: '#3b2a1a', skin: '#efc6a0' },
    carthaginian_woman: { coat: '#5b2a6e', coat2: '#d4a72c', hat: 'diadem', hatCol: '#d4a72c', trim: '#e8c35a', trim2: '#b3202a', hairStyle: 'flowing', hair: '#1f140c', skin: '#c99068', female: 1 },
    scipio: { coat: '#9e1b2a', coat2: '#e9d9a6', hat: 'roman', hatCol: '#b8b8b8', trim: '#d4a72c', hairStyle: 'short', hair: '#3b2a1a', skin: '#e8b98f' },
    carthaginian: { coat: '#5b2a6e', coat2: '#d4a72c', hat: 'helmet', hatCol: '#a9883e', hairStyle: 'short', hair: '#2b1d12', beard: 'full', skin: '#c99068' },
    us_officer: { coat: '#8a7d4a', coat2: '#6f6438', hat: 'kepi', hatCol: '#6f6438', trim: '#d4a72c', hairStyle: 'short', hair: '#5a3b22', medal: 1 },
    soviet_officer: { coat: '#5a6b3a', coat2: '#3f4c28', hat: 'kepi', hatCol: '#4a5a2e', trim: '#c8102e', hairStyle: 'short', hair: '#3b2a1a', epaulettes: 1, medal: 1 },
    // 1859 Pig War (Smoke & Borders): US Army in dark blue with kepis, Royal Navy in navy and gold, settler, HBC trader, governor
    us_army_1859: { coat: '#1f2f5a', coat2: '#2c3f73', hat: 'kepi', hatCol: '#1a2647', trim: '#d4a72c', hairStyle: 'short', hair: '#5a3b22', beard: 'mustache' },
    pickett: { coat: '#1f2f5a', coat2: '#2c3f73', hat: 'kepi', hatCol: '#1a2647', trim: '#d4a72c', hairStyle: 'long', hair: '#6b4a2a', beard: 'mustache', epaulettes: 1 },
    rn_officer: { coat: '#141c3a', coat2: '#f1ede2', hat: 'bicorne', hatCol: '#111', trim: '#d4a72c', hairStyle: 'short', hair: '#3b2a1a', epaulettes: 1 },
    civilian: { coat: '#3b3a3f', coat2: '#d8d2c4', trim: '#6a6458', hairStyle: 'short', hair: '#4a3626' },   // an ordinary 19th-century man: the default for people without a role (no wig)
    clerk: { coat: '#2f3b33', coat2: '#e3dccb', trim: '#8a7a5a', hairStyle: 'short', hair: '#3b2a1a', glasses: 1 },
    worker: { coat: '#6a5a44', coat2: '#b8a888', trim: '#5a4a34', hairStyle: 'short', hair: '#2a1d12' },
    coast_salish: { coat: '#7a3b22', coat2: '#2a1a12', trim: '#c8462e', hairStyle: 'long', hair: '#141010', skin: '#c99068' },   // Coast Salish peoples: cedar-red blanket, long hair
    woman: { coat: '#5a3a4a', coat2: '#e8dccb', trim: '#a88a6a', hairStyle: 'flowing', hair: '#3a2416' },
    settler: { coat: '#6b4f33', coat2: '#c9b58a', hat: 'tophat', hatCol: '#4a3a2a', trim: '#8a6a47', hairStyle: 'short', hair: '#7a5230', beard: 'full' },
    hbc_man: { coat: '#2f4a3a', coat2: '#d8d1c0', hat: 'tophat', hatCol: '#222', trim: '#b3202a', hairStyle: 'short', hair: '#a0522d', beard: 'mustache' },
    douglas: { coat: '#2a2a33', coat2: '#e9e2d0', hairStyle: 'short', hair: '#d8d3cb', skin: '#c99068', medal: 1 },
    korean: { coat: '#f1ede2', coat2: '#c8102e', hairStyle: 'short', hair: '#1c1a1a', skin: '#efc49c' },
    rhee: { coat: '#2b2b33', coat2: '#e9e2d0', hairStyle: 'short', hair: '#d8d3cb', glasses: 1, skin: '#efc49c' },
    tuttle: { coat: '#2a2430', coat2: '#e8dccb', trim: '#8a6a5a', hairStyle: 'flowing', hair: '#5a4030', female: 1 },   // Julia Tuttle, 1890s
    flagler: { coat: '#2a2a30', coat2: '#e9e2d0', hairStyle: 'short', hair: '#e8e4dc', beard: 'mustache' },
    capone: { coat: '#4a4a52', coat2: '#e8e0d0', hat: 'fedora', hatCol: '#e8e2d4', trim: '#b3202a', hairStyle: 'short', hair: '#1c1a1a', skin: '#e8b890' },
    rumrunner: { coat: '#5a4a3a', coat2: '#c8b898', hat: 'fedora', hatCol: '#3a3028', trim: '#5a4a34', hairStyle: 'short', hair: '#3a2a1a', beard: 'mustache' },
    gangster: { coat: '#2a2a32', coat2: '#d8d0c0', hat: 'fedora', hatCol: '#1c1c22', trim: '#8a1a1a', hairStyle: 'short', hair: '#1c1a1a' },
    miami_cop: { coat: '#c8b88a', coat2: '#a89a6a', hat: 'kepi', hatCol: '#3a3a2a', trim: '#d4a72c', hairStyle: 'short', hair: '#5a3b22' },
    cuban_soldier: { coat: '#5a6340', coat2: '#4a5232', hat: 'kepi', hatCol: '#4a5232', trim: '#2a2a1a', hairStyle: 'short', hair: '#1c1a1a', skin: '#d8a070', beard: 'mustache' },
    castro: { coat: '#5a6340', coat2: '#4a5232', hat: 'kepi', hatCol: '#4a5232', trim: '#2a2a1a', hairStyle: 'short', hair: '#1c1a1a', skin: '#e0b088', beard: 'full' },
    refugee: { coat: '#d9d2c0', coat2: '#a8a090', trim: '#7a7060', hairStyle: 'short', hair: '#1c1a1a', skin: '#d8a070' },
    refugee_woman: { coat: '#7a9ab0', coat2: '#e8e0d0', trim: '#5a7080', hairStyle: 'flowing', hair: '#1c1a1a', skin: '#d8a070', female: 1 },
    dealer80s: { coat: '#ece8de', coat2: '#e88aa8', trim: '#c8c0b0', hairStyle: 'short', hair: '#1c1a1a', skin: '#d8a070', glasses: 1 },
    detective80s: { coat: '#a8d8d0', coat2: '#f4f0e6', trim: '#e8a0b8', hairStyle: 'short', hair: '#b88a4a' },
    reporter: { coat: '#7a3a3a', coat2: '#e8dccb', trim: '#a88a6a', hairStyle: 'flowing', hair: '#a0522d', female: 1, glasses: 1 },
    politician: { coat: '#2a2f3a', coat2: '#e9e2d0', trim: '#b3202a', hairStyle: 'short', hair: '#8a8478' },
    // The Last Word, episode 1 (Leona Helmsley), 5 Dec 2026
    leona_young: { coat: '#4a2a3a', coat2: '#efe4d2', trim: '#8a6a5a', hairStyle: 'flowing', hair: '#2a1a12', female: 1 },   // Lena Rosenthal, 1930s-40s
    leona_queen: { coat: '#7a1424', coat2: '#f3e6d6', trim: '#c9a24a', hairStyle: 'flowing', hair: '#2a1a12', female: 1, hat: 'diadem', hatCol: '#c9a24a' },   // the tiara ads, 1980s
    leona: { coat: '#1f2433', coat2: '#efe6d6', trim: '#c9a24a', hairStyle: 'flowing', hair: '#3a2418', female: 1 },   // the businesswoman, 1970s-80s
    leona_old: { coat: '#2a2a36', coat2: '#efe6d6', trim: '#d8d0c0', hairStyle: 'flowing', hair: '#4a3428', female: 1, skin: '#eec4a0' },   // 2000s
    harry: { coat: '#2a2f3a', coat2: '#e9e2d0', trim: '#7a7468', hairStyle: 'short', hair: '#c8c4bc', glasses: 1 },
    jay: { coat: '#3a4a5a', coat2: '#e9e2d0', trim: '#8a8478', hairStyle: 'short', hair: '#4a3020' },
    widow80s: { coat: '#5a4a6a', coat2: '#efe6d6', trim: '#8a7a8a', hairStyle: 'flowing', hair: '#6a4a30', female: 1 },
    lawyer: { coat: '#22262e', coat2: '#f0f0ee', trim: '#7a1424', hairStyle: 'short', hair: '#5a5650', glasses: 1 },
    prosecutor88: { coat: '#1e2230', coat2: '#eef0f2', trim: '#3a4a7a', hairStyle: 'short', hair: '#2a2420' },
    housekeeper: { coat: '#3a3a44', coat2: '#f2f2f0', trim: '#9a9aa4', hairStyle: 'flowing', hair: '#4a3a30', female: 1 },
    contractor: { coat: '#6a5a3a', coat2: '#d8d0c0', trim: '#3a3a3a', hairStyle: 'short', hair: '#3a2a20' },
    jeweller: { coat: '#2a2a30', coat2: '#e9e2d0', trim: '#c9a24a', hairStyle: 'short', hair: '#8a8478', glasses: 1 },
    judge_w: { coat: '#141414', coat2: '#f2f2f0', trim: '#2a2a2a', hairStyle: 'flowing', hair: '#a8a4a0', female: 1, glasses: 1 },
    judge_m: { coat: '#141414', coat2: '#f2f2f0', trim: '#2a2a2a', hairStyle: 'short', hair: '#3a3a3a' },
    hotel_manager: { coat: '#2a3a4a', coat2: '#f0eee8', trim: '#c9a24a', hairStyle: 'short', hair: '#3a2a20' },
    grandson: { coat: '#2e3440', coat2: '#e9eef2', trim: '#5a6a7a', hairStyle: 'short', hair: '#5a3a24' },
    grandson2: { coat: '#3a3a40', coat2: '#f0f0ee', trim: '#7a5a3a', hairStyle: 'short', hair: '#2a1c14' },
    granddaughter: { coat: '#5a3a4a', coat2: '#f2ece4', trim: '#9a6a7a', hairStyle: 'flowing', hair: '#6a4024', female: 1 },
    grandson_c: { coat: '#4a4a3a', coat2: '#ece6da', trim: '#7a7a5a', hairStyle: 'short', hair: '#4a2c1a' },
    guard: { coat: '#1a1a1e', coat2: '#e9e9ee', trim: '#3a3a44', hairStyle: 'short', hair: '#1a1410' },
    groomer: { coat: '#6a8aa0', coat2: '#f2f2f0', trim: '#4a6a80', hairStyle: 'flowing', hair: '#8a5a30', female: 1 },
    trustee: { coat: '#23272f', coat2: '#f0f0ee', trim: '#4a5a6a', hairStyle: 'short', hair: '#6a6660' },
    activist: { coat: '#3a5a3a', coat2: '#eef0e8', trim: '#c9a24a', hairStyle: 'flowing', hair: '#3a2a1a', female: 1 },
    nurse_today: { coat: '#4a8aa0', coat2: '#f2f6f8', trim: '#2a6a80', hairStyle: 'flowing', hair: '#2a1c14', female: 1 },
    scientist: { coat: '#f2f2f0', coat2: '#e0e6ea', trim: '#4a6a8a', hairStyle: 'short', hair: '#3a2a20', glasses: 1 },
    newyorker80: { coat: '#5a4a3a', coat2: '#e9e2d0', trim: '#8a6a4a', hairStyle: 'short', hair: '#3a2a20' },
    newyorker80w: { coat: '#7a4a4a', coat2: '#efe6d6', trim: '#a87a6a', hairStyle: 'flowing', hair: '#5a3424', female: 1 },
    tequesta: { coat: '#a0623a', coat2: '#c88a5a', hairStyle: 'long', hair: '#1c1a1a', skin: '#b87850', trim: '#e8c35a' },
    citizen80s: { coat: '#4a5a7a', coat2: '#e8e0d0', trim: '#6a6458', hairStyle: 'short', hair: '#2a1d12', skin: '#8a5a3a' },
    tommy: { coat: '#7a6a42', coat2: '#6a5a36', hat: 'brodie', hatCol: '#5e5a3a', trim: '#4a4028', hairStyle: 'short', hair: '#5a3b22' },   // British soldier, WW1 khaki
    tommy_officer: { coat: '#8a7a50', coat2: '#e9e2d0', hat: 'kepi', hatCol: '#7a6a42', trim: '#c9a85a', hairStyle: 'short', hair: '#3b2a1a', beard: 'mustache' },
    german_1914: { coat: '#6f7563', coat2: '#5a604e', hat: 'pickelhaube', hatCol: '#2a2a26', trim: '#b8b8b0', hairStyle: 'short', hair: '#6b4a2a' },
    german_ww1: { coat: '#6f7563', coat2: '#5a604e', hat: 'stahlhelm', hatCol: '#5c6252', trim: '#3a3e32', hairStyle: 'short', hair: '#6b4a2a' },
    german_officer_ww1: { coat: '#6f7563', coat2: '#d8d1c0', hat: 'kepi', hatCol: '#5c6252', trim: '#c8102e', hairStyle: 'short', hair: '#3b2a1a', beard: 'mustache' },
    poilu: { coat: '#7d93b0', coat2: '#6a7f9a', hat: 'adrian', hatCol: '#6f86a3', trim: '#3a4a5a', hairStyle: 'short', hair: '#2a1d12', beard: 'full' },   // French soldier, horizon blue
    doughboy: { coat: '#7a7044', coat2: '#6a6038', hat: 'brodie', hatCol: '#5e5a3a', trim: '#4a4028', hairStyle: 'short', hair: '#8a5a32' },
    nurse_ww1: { coat: '#e9e6df', coat2: '#2a3a6a', trim: '#c8102e', hairStyle: 'flowing', hair: '#5a3b22', female: 1 },
    // Berlin Wall (1 Dec 2026): East German border police 1961 (steel helmet), border troops and passport control (stone grey, peaked cap),
    // party officials in grey suits, Berliners of 1961 and 1989, a US soldier of 1961
    vopo61: { coat: '#5e6452', coat2: '#4e5444', hat: 'stahlhelm', hatCol: '#4e5446', trim: '#2a3a2a', hairStyle: 'short', hair: '#6b4a2a' },
    grenzer: { coat: '#6a6e5c', coat2: '#585c4a', hat: 'kepi', hatCol: '#5a5e4c', trim: '#2a6a3a', hairStyle: 'short', hair: '#4a3626' },
    passport_officer: { coat: '#5e6a5a', coat2: '#e3dccb', hat: 'kepi', hatCol: '#4e5a4a', trim: '#c8a24a', hairStyle: 'short', hair: '#5a4a3a', epaulettes: 1 },
    sed_official: { coat: '#4a4c50', coat2: '#e9e2d0', trim: '#7a2a2a', hairStyle: 'short', hair: '#bdb8ae' },
    berliner61: { coat: '#55524a', coat2: '#e3dccb', hat: 'fedora', hatCol: '#3a3a36', trim: '#5a5448', hairStyle: 'short', hair: '#3b2a1a' },
    berlinerin: { coat: '#7a4a4a', coat2: '#e8dccb', trim: '#a88a6a', hairStyle: 'flowing', hair: '#5a3b22', female: 1 },
    berliner89: { coat: '#4a6a9a', coat2: '#e8e0d0', trim: '#3a5a8a', hairStyle: 'long', hair: '#6b4a2a' },
    us_soldier61: { coat: '#5a6040', coat2: '#4a5034', hat: 'helmet', hatCol: '#4a5236', trim: '#3a3e2a', hairStyle: 'short', hair: '#8a5a32' },
    // Cuban Missile Crisis (3 Dec 2026): Soviet submariners (striped vest, navy cap), their officers, US Navy officers in khaki, a U-2 pilot,
    // Kremlin and White House men in suits, a Soviet missile soldier in civilian disguise (Anadyr), a Cuban militiaman
    // Punjab, August 1947 (Ferozepur episode)
    mountbatten47: { coat: '#eeece4', coat2: '#e2dfd4', hat: 'kepi', hatCol: '#1c2440', trim: '#d4a72c', hairStyle: 'short', hair: '#3b2a1a', epaulettes: 1, medal: 1 },
    radcliffe47: { coat: '#2e3036', coat2: '#f0ece2', trim: '#4a4a52', hairStyle: 'short', hair: '#7a6a58', glasses: 1 },
    beaumont47: { coat: '#5a5648', coat2: '#efe9dc', trim: '#6a6458', hairStyle: 'short', hair: '#8a6a3a' },
    raj_official: { coat: '#d8d0bc', coat2: '#f0ece2', trim: '#8a7a5a', hairStyle: 'short', hair: '#8a8478', beard: 'mustache' },
    british_general47: { coat: '#8a7a50', coat2: '#e9e2d0', hat: 'kepi', hatCol: '#7a6a42', trim: '#b3202a', hairStyle: 'short', hair: '#a8a49a', epaulettes: 1, medal: 1 },
    nehru47: { coat: '#e6dfcc', coat2: '#f2eee4', hat: 'gandhi', hatCol: '#f6f4ee', trim: '#b3202a', hairStyle: 'short', hair: '#6a6458', skin: '#dcae80' },
    patel47: { coat: '#f0ece0', coat2: '#e4ddcc', trim: '#a8a090', hairStyle: 'short', hair: '#e0dcd4', skin: '#c89060' },
    jinnah47: { coat: '#26262c', coat2: '#f0ece2', hat: 'karakul', hatCol: '#3a3836', trim: '#1f6a3a', hairStyle: 'short', hair: '#d8d3cb', skin: '#dcb490' },
    league_lawyer: { coat: '#2a2a30', coat2: '#f0ece2', hat: 'karakul', hatCol: '#2a2826', trim: '#1f6a3a', hairStyle: 'short', hair: '#2a2420', skin: '#c89868', glasses: 1 },
    congress_lawyer: { coat: '#e8e2d0', coat2: '#f2eee4', hat: 'gandhi', hatCol: '#f6f4ee', trim: '#d8822a', hairStyle: 'short', hair: '#6a6458', skin: '#c89060', glasses: 1 },
    judge47: { coat: '#1c1c22', coat2: '#f0ece2', trim: '#3a3a42', hairStyle: 'short', hair: '#c8c2b8', skin: '#c89060', glasses: 1 },
    sikh47: { coat: '#e8e2d0', coat2: '#d8d0bc', hat: 'turban', hatCol: '#2a4a8a', trim: '#7a7060', hairStyle: 'short', hair: '#1c1a1a', beard: 'full', skin: '#c89060' },
    sikh_farmer: { coat: '#d9d2c0', coat2: '#a8a090', hat: 'turban', hatCol: '#d8822a', trim: '#7a7060', hairStyle: 'short', hair: '#1c1a1a', beard: 'full', skin: '#b88050' },
    punjabi_muslim: { coat: '#d9d2c0', coat2: '#c8c0ac', hat: 'turban', hatCol: '#f0ece0', trim: '#4a6a3a', hairStyle: 'short', hair: '#1c1a1a', beard: 'full', skin: '#c08858' },
    punjabi_hindu: { coat: '#e0d8c4', coat2: '#c8c0ac', hat: 'gandhi', hatCol: '#f2f0e8', trim: '#8a6a3a', hairStyle: 'short', hair: '#2a2420', beard: 'mustache', skin: '#c89060' },
    punjabi_woman: { coat: '#8a3a5a', coat2: '#d8b8a0', trim: '#c8a040', hairStyle: 'long', hair: '#1c1a1a', female: 1, skin: '#c89060' },
    indian_sepoy: { coat: '#8a7a50', coat2: '#7a6a42', hat: 'turban', hatCol: '#7a6a42', trim: '#3a3226', hairStyle: 'short', hair: '#1c1a1a', beard: 'mustache', skin: '#b88050' },
    clerk47: { coat: '#e8e2d0', coat2: '#d8d0bc', hat: 'gandhi', hatCol: '#f4f2ea', trim: '#6a6458', hairStyle: 'short', hair: '#1c1a1a', skin: '#c08858', glasses: 1 },
    maharaja: { coat: '#c8a040', coat2: '#8a1a2a', hat: 'turban', hatCol: '#d8822a', trim: '#e8c860', hairStyle: 'short', hair: '#1c1a1a', beard: 'mustache', skin: '#c89060', medal: 1, sash: '#2a4a8a' },
    soviet_sub: { coat: '#1a1e2a', coat2: '#e8ecf2', hat: 'sailor', hatCol: '#1a1e2a', trim: '#2a4a9a', hairStyle: 'short', hair: '#4a3626' },
    sub_officer: { coat: '#161a24', coat2: '#e9e2d0', hat: 'kepi', hatCol: '#161a24', trim: '#d4a72c', hairStyle: 'short', hair: '#3b2a1a', epaulettes: 1 },
    us_navy62: { coat: '#b8a878', coat2: '#a89868', hat: 'kepi', hatCol: '#b8a878', trim: '#d4a72c', hairStyle: 'short', hair: '#6b4a2a' },
    us_pilot: { coat: '#6a7058', coat2: '#5a604a', hat: 'helmet', hatCol: '#d8d8d0', trim: '#c8102e', hairStyle: 'short', hair: '#3b2a1a' },
    kremlin62: { coat: '#3a3c40', coat2: '#e9e2d0', trim: '#5a1a1a', hairStyle: 'short', hair: '#d8d3cb' },
    whitehouse62: { coat: '#2a2f3a', coat2: '#f2efe6', trim: '#2a3a6a', hairStyle: 'short', hair: '#5a3b22' },
    soviet_civvy62: { coat: '#c8bca0', coat2: '#e8e0d0', trim: '#8a7a5a', hairStyle: 'short', hair: '#a07a4a' },
    cuban_militia: { coat: '#4a5a6a', coat2: '#3a4a5a', hat: 'kepi', hatCol: '#3a4a3a', trim: '#2a2a1a', hairStyle: 'short', hair: '#1c1a1a', skin: '#c89060' },
    kim: { coat: '#4a4a52', coat2: '#d8d1c0', hairStyle: 'short', hair: '#1c1a1a', skin: '#efc49c', hat: 'none' }
  };
})(typeof window !== 'undefined' ? window : globalThis);
