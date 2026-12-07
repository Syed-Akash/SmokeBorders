// 'sat': the satellite-map look from the owner's reference video (7 Dec 2026), for Smoke & Borders and The Last Word.
// NASA Blue Marble imagery (make_doc.py prep_sat cuts the region), the camera flies and zooms, countries rise out of the
// map wearing their flags, dark tags name places and dates, routes draw themselves, a plane flies them, real people
// (cut out of archival photos) and props stand on the map with soft shadows, a spotlight can isolate one of them,
// clouds drift over and the camera can dive through them.
//   S = {cam: [[lon, lat, span], ...] (span = degrees of longitude across the screen; keys spread evenly, or give a 4th value t in s),
//        era: '1945' (which borders), hi: [{name, flag: 'PL', col, at, raise, label, fade}], dim (darken the rest), date: '1939 – 1945',
//        tags: [{lon, lat, text, at, kind: 'place'|'country'|'big'|'green'}], routes: [{from: [lon, lat], to: [lon, lat], at, dur, plane, col, dash}],
//        figs: [{img, lon, lat, h, at, label, dx}] (photo cut-outs: photos/<story>/<img>-fg.png), props: [{k, lon, lat, s, r, at, ...}] (scenes4 objects + coffin/house/rocket/plane/pin),
//        spot: {lon, lat, at} (spotlight), clouds: 0-1, cloudIn, cloudOut (dive through clouds at the start / end), night}
(function (G) {
  const K = G.SCENE_KIT, { clamp, lerp, io, o3, rnd } = K, SH = G.SCENE_SHOTS, IMG = G.SCENE_IMG;
  const MONT = 'Montserrat, "Barlow Semi Condensed", sans-serif';
  const merc = lat => Math.log(Math.tan(Math.PI / 4 + Math.max(-85, Math.min(85, lat)) * Math.PI / 360));
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c };
  function camAt(S, u) {
    const ks = S.cam || [[0, 20, 60]], n = ks.length; if (n === 1) return ks[0];
    const d = S.dur || 8, ts = ks.map((k, i) => k[3] != null ? k[3] : i / (n - 1) * d * .92);
    let i = 0; while (i < n - 2 && u > ts[i + 1]) i++; const k = io(clamp((u - ts[i]) / Math.max(.01, ts[i + 1] - ts[i])));
    const a = ks[i], b = ks[i + 1], sp = Math.exp(lerp(Math.log(a[2]), Math.log(b[2]), k));
    // a long move zooms out in the middle (a little "fly" arc), like the reference
    const dist = Math.hypot(b[0] - a[0], b[1] - a[1]), arc = Math.min(2.2, 1 + dist / Math.max(a[2], b[2]) * .5);
    return [lerp(a[0], b[0], k), lerp(a[1], b[1], k), sp * (1 + (arc - 1) * Math.sin(k * Math.PI))];
  }
  let CLOUD = null;
  function cloudTex() {   // a soft fractal cloud layer, made once
    if (CLOUD) return CLOUD; const w = 1024, h = 1024, c = mk(w, h), x = c.getContext('2d');
    for (let o = 0; o < 5; o++) { const n = 18 * (o + 1), r0 = 260 / (o + 1); for (let i = 0; i < n; i++) { const px = rnd(i + o * 97) * w, py = rnd(i + o * 97 + 1) * h, r = r0 * (.5 + rnd(i + o * 97 + 2));
      for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) { const g = x.createRadialGradient(px + dx, py + dy, 0, px + dx, py + dy, r); g.addColorStop(0, `rgba(255,255,255,${.22 / (o * .5 + 1)})`); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(px + dx - r, py + dy - r, r * 2, r * 2) } } }
    return (CLOUD = c) }
  function pill(c, x, y, text, kind, a) {
    const big = kind === 'big', CW = c.canvas.width, CH = c.canvas.height; let fsz = big ? 64 : kind === 'country' ? 30 : 26; const wt = big ? 900 : 800;
    c.font = `${wt} ${fsz}px ${MONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; let tw = c.measureText(text).width;
    if (tw > CW * .84) { fsz *= CW * .84 / tw; c.font = `${wt} ${fsz}px ${MONT}`; tw = c.measureText(text).width }   // never wider than the screen
    const SA = G.SAFE || { top: 28, bot: CH - 150 }, half = tw / 2 + (big ? 20 : 40), hh = big ? fsz * .62 + 6 : kind === 'country' ? fsz * .6 : 26;
    x = Math.max(half + 30, Math.min(CW - half - 30, x)); y = Math.max(SA.top + hh, Math.min(SA.bot - hh, y));   // inside the safe area: clear of the edges, bars and subtitles
    (G.__TXT || (G.__TXT = [])).push([text, x - half + (big ? 20 : 40) - (big ? 0 : 17), y - hh, x + half - (big ? 20 : 40) + (big ? 0 : 17), y + hh]);
    c.save(); c.globalAlpha = a; c.translate(x, y); c.scale(.8 + .2 * o3(a), .8 + .2 * o3(a));
    if (kind === 'country') { c.shadowColor = 'rgba(0,0,0,.9)'; c.shadowBlur = 10; c.fillStyle = '#fff'; c.fillText(text, 0, 0) }
    else if (big) { c.shadowColor = 'rgba(0,0,0,.8)'; c.shadowBlur = 16; c.lineWidth = 8; c.strokeStyle = 'rgba(10,14,26,.9)'; c.strokeText(text, 0, 0); c.fillStyle = '#ffd23f'; c.fillText(text, 0, 0) }
    else { const pw = tw + 34, ph = 46; c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 12; c.fillStyle = kind === 'green' ? '#0f7a3c' : 'rgba(14,20,40,.92)'; c.beginPath(); c.roundRect(-pw / 2, -ph / 2, pw, ph, 8); c.fill(); c.shadowBlur = 0;
      c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 2; c.stroke(); c.fillStyle = '#fff'; c.fillText(text, 0, 2) }
    c.restore() }
  // props the map needs beyond the table objects (scenes4): coffins, a house, a rocket, a plane, a map pin
  const MOBJ = {
    coffin: (c) => { c.save(); K.shadow ? 0 : 0; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 24; c.shadowOffsetY = 14; const g = c.createLinearGradient(0, -90, 0, 90); g.addColorStop(0, '#6a3218'); g.addColorStop(.5, '#4a200e'); g.addColorStop(1, '#2a1206'); c.fillStyle = g;
      c.beginPath(); c.moveTo(-260, -60); c.lineTo(180, -90); c.lineTo(260, -40); c.lineTo(260, 40); c.lineTo(180, 90); c.lineTo(-260, 60); c.closePath(); c.fill(); c.shadowColor = 'transparent'; c.strokeStyle = '#c9a24a'; c.lineWidth = 6; c.stroke();
      for (let i = 0; i < 9; i++) { c.fillStyle = ['#b3161c', '#e8e2d6', '#8a0c14'][i % 3]; c.beginPath(); c.arc(-60 + (rnd(i) - .5) * 220, (rnd(i + 3) - .5) * 70, 22 + rnd(i + 5) * 14, 0, 7); c.fill() } c.fillStyle = '#2a5a1a'; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(-60 + (rnd(i + 9) - .5) * 260, (rnd(i + 11) - .5) * 80, 26, 10, rnd(i) * 3, 0, 7); c.fill() } c.restore() },
    house: (c) => { c.save(); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 20; c.shadowOffsetY = 12; c.fillStyle = '#e9e2d4'; c.fillRect(-150, -120, 300, 180); c.fillStyle = '#7a2a1a'; c.beginPath(); c.moveTo(-180, -110); c.lineTo(0, -230); c.lineTo(180, -110); c.closePath(); c.fill(); c.shadowColor = 'transparent';
      c.fillStyle = '#3a2a20'; c.fillRect(-30, -10, 60, 70); c.fillStyle = '#5a7a9a'; c.fillRect(-120, -80, 60, 50); c.fillRect(60, -80, 60, 50); c.restore() },
    rocket: (c) => { c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 16; c.shadowOffsetY = 8; c.fillStyle = '#f2f2ee'; c.beginPath(); c.moveTo(0, -300); c.quadraticCurveTo(40, -220, 36, 0); c.lineTo(-36, 0); c.quadraticCurveTo(-40, -220, 0, -300); c.fill(); c.shadowColor = 'transparent';
      c.fillStyle = '#b3161c'; c.fillRect(-36, -130, 72, 22); c.beginPath(); c.moveTo(-36, -60); c.lineTo(-80, 20); c.lineTo(-36, 0); c.fill(); c.beginPath(); c.moveTo(36, -60); c.lineTo(80, 20); c.lineTo(36, 0); c.fill(); c.restore() },
    plane: (c, it) => { c.save(); c.rotate(it.dir || 0); c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 18; c.shadowOffsetX = 8; c.shadowOffsetY = 12; c.fillStyle = it.col || '#e8eaee';
      c.beginPath(); c.ellipse(0, 0, 150, 22, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(-10, 0); c.lineTo(-60, -150); c.lineTo(-20, -150); c.lineTo(50, 0); c.lineTo(-20, 150); c.lineTo(-60, 150); c.closePath(); c.fill();
      c.beginPath(); c.moveTo(-120, 0); c.lineTo(-150, -55); c.lineTo(-130, -55); c.lineTo(-95, 0); c.lineTo(-130, 55); c.lineTo(-150, 55); c.closePath(); c.fill(); c.shadowColor = 'transparent'; c.fillStyle = 'rgba(40,60,90,.6)'; c.fillRect(90, -10, 40, 20); c.restore() },
    pin: (c, it) => { c.save(); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 14; c.shadowOffsetY = 8; c.fillStyle = it.col || '#e8202a'; c.beginPath(); c.arc(0, -90, 50, Math.PI * .85, Math.PI * .15); c.lineTo(0, 0); c.closePath(); c.fill(); c.shadowColor = 'transparent'; c.fillStyle = '#fff'; c.beginPath(); c.arc(0, -92, 20, 0, 7); c.fill(); c.restore() },
  };
  const TRIM = new Map();   // the box around the person in a cut-out (cut-outs carry empty space)
  function trim(img) { if (TRIM.has(img)) return TRIM.get(img); const w = img.width, h = img.height, o = mk(w, h).getContext('2d'); o.drawImage(img, 0, 0); const d = o.getImageData(0, 0, w, h).data; let x0 = w, y0 = h, x1 = 0, y1 = 0;
    for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) if (d[(y * w + x) * 4 + 3] > 40) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y }
    const r = x1 > x0 ? { x: x0, y: y0, w: x1 - x0 + 1, h: y1 - y0 + 1 } : { x: 0, y: 0, w, h }; TRIM.set(img, r); return r }
  // the reference video's editing layer, on any backdrop: spotlight, people and props, clouds, tags, date
  function overlay(c, W, H, S, u, P, story) {
    // spotlight: everything darkens except a pool of light with a beam from above
    let spotA = 0; if (S.spot) { spotA = o3(clamp((u - (S.spot.at || 0)) / .6)); if (spotA > 0) { const [sx, sy] = P(S.spot.lon != null ? S.spot.lon : S.spot.x, S.spot.lon != null ? S.spot.lat : S.spot.y), r = S.spot.r || 170;
      c.save(); c.fillStyle = `rgba(0,0,0,${.62 * spotA})`; c.beginPath(); c.rect(0, 0, W, H); c.ellipse(sx, sy, r * 1.15, r * .42, 0, 0, Math.PI * 2, true); c.fill('evenodd');
      c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(sx, 0, sx, sy); g.addColorStop(0, `rgba(255,240,200,${.03 * spotA})`); g.addColorStop(1, `rgba(255,240,200,${.16 * spotA})`); c.fillStyle = g; c.beginPath(); c.moveTo(sx - r * .25, 0); c.lineTo(sx + r * .25, 0); c.lineTo(sx + r * 1.1, sy); c.lineTo(sx - r * 1.1, sy); c.closePath(); c.fill();
      const pg = c.createRadialGradient(sx, sy, 0, sx, sy, r * 1.1); pg.addColorStop(0, `rgba(255,236,190,${.28 * spotA})`); pg.addColorStop(1, 'rgba(255,236,190,0)'); c.fillStyle = pg; c.beginPath(); c.ellipse(sx, sy, r * 1.15, r * .42, 0, 0, 7); c.fill(); c.restore() } }
    // props and people standing on the map, sorted back to front
    const things = [].concat((S.props || []).map(p => ({ ...p, _t: 'p' })), (S.figs || []).map(f => ({ ...f, _t: 'f' }))).sort((a, b) => P(a.lon != null ? a.lon : a.x, a.lon != null ? a.lat : a.y)[1] + (a.dy || 0) - P(b.lon != null ? b.lon : b.x, b.lon != null ? b.lat : b.y)[1] - (b.dy || 0));
    for (const th of things) { const a = o3(clamp((u - (th.at || 0)) / .45)); if (a <= 0 || (th.out != null && u > th.out + .4)) continue; const fa = th.out != null ? 1 - clamp((u - th.out) / .4) : 1; let [x, y] = P(th.lon != null ? th.lon : th.x, th.lon != null ? th.lat : th.y); x += th.dx || 0; y += th.dy || 0;
      c.save(); c.globalAlpha = a * fa;
      { const SZ = { coffin: [540, 200], house: [380, 360], rocket: [180, 340], plane: [320, 320], pin: [110, 150], collar: [640, 760], tiara: [700, 420], gavel: [520, 560], cash: [720, 460], paper: [1100, 800], cal: [520, 600] }, s2 = th.s || .3, sz = SZ[th.k];
        if (th._t === 'p' && sz) (G.__OBJ || (G.__OBJ = [])).push([th.k, x - sz[0] * s2 / 2, y - sz[1] * s2 / 2, x + sz[0] * s2 / 2, y + sz[1] * s2 / 2, u, S.dur || 6, 'stage']) }
      if (th._t === 'f') { const img = IMG[`photos/${story}/${th.img}-fg.png`], h = (th.h || 220) * (.85 + .15 * a); c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.ellipse(x + h * .06, y, h * .18, h * .05, 0, 0, 7); c.fill();
        if (img) { const bb = trim(img), cr = th.crop || 1, sh = bb.h * cr, w = h * bb.w / sh; (G.__OBJ || (G.__OBJ = [])).push(['person ' + th.img, x - w / 2, y - h, x + w / 2, th.crop ? y - h * .3 : y, u, S.dur || 6, 'stage']); c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 10; c.filter = th.color ? 'none' : 'grayscale(.15) contrast(1.05)';
          if (cr < 1) { const o = mk(Math.ceil(w), Math.ceil(h)), ox = o.getContext('2d'); ox.drawImage(img, bb.x, bb.y, bb.w, sh, 0, 0, w, h); ox.globalCompositeOperation = 'destination-out'; const fg = ox.createLinearGradient(0, h * .7, 0, h); fg.addColorStop(0, 'rgba(0,0,0,0)'); fg.addColorStop(1, 'rgba(0,0,0,1)'); ox.fillStyle = fg; ox.fillRect(0, 0, w, h); c.drawImage(o, x - w / 2, y - h + (1 - a) * 20) } else c.drawImage(img, bb.x, bb.y, bb.w, bb.h, x - w / 2, y - h + (1 - a) * 20, w, h); c.restore() }
        if (th.label) pill(c, x, y - h - 34, th.label, th.kind || 'place', a) }
      else { const f = MOBJ[th.k] || (G.LW_OBJ && G.LW_OBJ[th.k]); if (f) { c.translate(x, y + (1 - a) * 24); c.rotate(th.r || 0); const s = (th.s || .3) * (.9 + .1 * a); c.scale(s, s); f(c, th, {}) } }
      c.restore() }
    // clouds drifting over; a dive through them at the start or the end
    const ca = Math.max(S.clouds || 0, S.cloudIn ? 1 - clamp(u / 1.1) : 0, S.cloudOut ? clamp((u - (S.dur || 8) + 1.1) / 1.1) : 0);
    if (ca > 0) { const tex = cloudTex(), sc = 1.4 + (S.cloudIn ? (1 - clamp(u / 1.1)) * 2 : 0), ox = (u * 18) % (1024 * sc), oy = (u * 6) % (1024 * sc);
      c.save(); c.globalAlpha = Math.min(1, ca); for (let xx = -ox; xx < W; xx += 1024 * sc) for (let yy = -oy; yy < H; yy += 1024 * sc) c.drawImage(tex, xx, yy, 1024 * sc, 1024 * sc);
      if (ca > .5) { c.fillStyle = `rgba(235,240,245,${(ca - .5) * 1.6})`; c.fillRect(0, 0, W, H) } c.restore() }
    // tags (screen space, above everything)
    for (const tg of S.tags || []) { const a = o3(clamp((u - (tg.at || 0)) / .35)) * (tg.out != null ? 1 - clamp((u - tg.out) / .3) : 1); if (a <= 0) continue; const [x, y] = tg.lon != null ? P(tg.lon, tg.lat) : [W * (tg.x || .5), H * (tg.y || .2)]; pill(c, x, y, tg.text, tg.kind || 'place', a) }
    if (S.date) { const a = o3(clamp((u - (S.dateAt || .2)) / .4)); if (a > 0) pill(c, W / 2, 120, S.date, 'place', a) }
  }
  G.REF_OVERLAY = overlay;
  // 'stage': the same editing on a non-map backdrop. bg: {img (a photo, blurred and darkened behind the action), dark: 0-1, blur} or none (a dark
  // studio floor). People, props, spot and tags use x, y as fractions of the screen; the camera pushes in slowly (push: 0-0.2).
  SH['stage'] = (c, W, H, S, t, env) => {
    const u = S.u, story = (env && env.story) || G.SCENE_STORY, d = S.dur || 6, z = 1 + (S.push == null ? .06 : S.push) * io(clamp(u / d)), bg = S.bg || {};
    const im = bg.img && IMG[`photos/${story}/${bg.img}.jpg`];
    c.save(); c.translate(W / 2, H * .55); c.scale(z, z); c.translate(-W / 2, -H * .55);
    if (im) { const sc = Math.max(W / im.width, H / im.height) * 1.05; c.save(); c.filter = `blur(${bg.blur == null ? 6 : bg.blur}px) saturate(${bg.sat == null ? .8 : bg.sat})`; c.drawImage(im, W / 2 - im.width * sc / 2, H / 2 - im.height * sc / 2, im.width * sc, im.height * sc); c.restore();
      c.fillStyle = `rgba(6,8,14,${bg.dark == null ? .45 : bg.dark})`; c.fillRect(0, 0, W, H) }
    else { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, bg.top || '#1a1d26'); g.addColorStop(.62, bg.mid || '#0d0f15'); g.addColorStop(.63, bg.floor || '#24211d'); g.addColorStop(1, '#0c0b09'); c.fillStyle = g; c.fillRect(0, 0, W, H) }
    const P = (x, y) => [x * W, y * H]; overlay(c, W, H, S, u, P, story); c.restore();
    const v = c.createRadialGradient(W / 2, H / 2, H * .4, W / 2, H / 2, W * .72); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.55)'); c.fillStyle = v; c.fillRect(0, 0, W, H);
  };
  SH['sat'] = (c, W, H, S, t, env) => {
    const u = S.u, story = (env && env.story) || G.SCENE_STORY; G.SCENE_STORY = story;
    const [clon, clat, span] = camAt(S, u), k = W / (span * Math.PI / 180), Xc = clon * Math.PI / 180, Yc = merc(clat);
    const P = (lon, lat) => [W / 2 + (lon * Math.PI / 180 - Xc) * k, H / 2 - (merc(lat) - Yc) * k];
    c.fillStyle = '#0a1c33'; c.fillRect(0, 0, W, H);
    const R = S.sat, im = R && IMG[`photos/${story}/${R.img}.jpg`];
    if (im) { const [x0, y0] = P(R.lon0, R.lat1), [x1, y1] = P(R.lon1, R.lat0); c.drawImage(im, x0, y0, x1 - x0, y1 - y0) }
    const proj = d3.geoMercator().scale(k).translate([W / 2 - Xc * k, H / 2 + Yc * k]), path = d3.geoPath(proj, c);
    const era = (typeof ERAS !== 'undefined' && ERAS[S.era || (typeof T !== 'undefined' && T && T.era)]) || (typeof ERA !== 'undefined' ? ERA : null);
    if (S.night) { c.fillStyle = 'rgba(4,10,30,.35)'; c.fillRect(0, 0, W, H) }
    // countries rising out of the map in their flags
    const his = (S.hi || []).filter(h => u >= (h.at || 0));
    if (S.dim && his.length) { const a = .45 * o3(clamp((u - Math.min(...his.map(h => h.at || 0))) / .6)); c.fillStyle = `rgba(0,0,0,${a})`; c.fillRect(0, 0, W, H) }
    for (const h of his) { const fs = era && era.byName[h.name]; if (!fs) continue; const a = o3(clamp((u - (h.at || 0)) / .5)) * (h.fade != null ? 1 - clamp((u - h.fade) / .5) : 1); if (a <= 0) continue;
      const lift = (h.raise === false ? 0 : 14) * a;
      c.save(); c.globalAlpha = a;
      for (const f of fs) { c.save(); c.translate(0, 0); c.beginPath(); path(f); c.fillStyle = 'rgba(0,0,0,.55)'; c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 26; c.shadowOffsetY = lift + 10; c.fill(); c.restore() }
      for (let d = Math.ceil(lift); d > 0; d -= 2) { c.save(); c.translate(0, -d + lift); for (const f of fs) { c.beginPath(); path(f); c.fillStyle = h.side || 'rgba(40,40,40,.9)'; c.fill() } c.restore() }
      c.save(); c.translate(0, -lift); c.beginPath(); for (const f of fs) path(f); c.clip();
      const b = [[1e9, 1e9], [-1e9, -1e9]]; let big = null, ba = -1; for (const f of fs) { const g = f.geometry, polys = g.type === 'MultiPolygon' ? g.coordinates.map(cc => ({ type: 'Polygon', coordinates: cc })) : [g]; for (const q of polys) { const ar = d3.geoArea(q); if (ar > ba) { ba = ar; big = q } } }
      for (const f of (big ? [big] : fs)) { const bb = path.bounds(f); b[0][0] = Math.min(b[0][0], bb[0][0]); b[0][1] = Math.min(b[0][1], bb[0][1]); b[1][0] = Math.max(b[1][0], bb[1][0]); b[1][1] = Math.max(b[1][1], bb[1][1]) }
      const fimg = h.flag && IMG[`flags/${h.flag.toLowerCase()}.svg`];
      if (fimg) { const bw = b[1][0] - b[0][0], bh = b[1][1] - b[0][1], fw = Math.max(bw, bh * 4 / 3), fh = fw * .75; c.drawImage(fimg, (b[0][0] + b[1][0]) / 2 - fw / 2, (b[0][1] + b[1][1]) / 2 - fh / 2, fw, fh) }
      else { c.fillStyle = h.col || '#2fbf4f'; c.globalAlpha = a * (h.opacity || .82); c.fillRect(b[0][0], b[0][1], b[1][0] - b[0][0], b[1][1] - b[0][1]) }
      const sh = c.createLinearGradient(b[0][0], b[0][1], b[1][0], b[1][1]); sh.addColorStop(0, 'rgba(255,255,255,.22)'); sh.addColorStop(.5, 'rgba(255,255,255,0)'); sh.addColorStop(1, 'rgba(0,0,0,.25)'); c.globalAlpha = a; c.fillStyle = sh; c.fillRect(b[0][0], b[0][1], b[1][0] - b[0][0], b[1][1] - b[0][1]);
      c.restore(); c.save(); c.translate(0, -lift); c.beginPath(); for (const f of fs) path(f); c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 2.5; c.stroke(); c.restore();
      c.restore(); h._c = [(b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2 - lift] }
    // routes: a dashed line drawing itself, an arrowhead, a plane riding it
    for (const r of S.routes || []) { const a0 = r.at || 0, d = r.dur || 2, kk = io(clamp((u - a0) / d)); if (kk <= 0) continue; const [x0, y0] = P(...r.from), [x1, y1] = P(...r.to), mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - Math.hypot(x1 - x0, y1 - y0) * (r.bend == null ? .18 : r.bend);
      const q = s => [(1 - s) ** 2 * x0 + 2 * (1 - s) * s * mx + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * my + s * s * y1];
      c.save(); c.strokeStyle = r.col || '#ffd23f'; c.lineWidth = 6; c.setLineDash(r.dash === false ? [] : [18, 12]); c.lineDashOffset = -u * 30; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 8; c.beginPath(); for (let s = 0; s <= kk; s += .01) { const [x, y] = q(s); s ? c.lineTo(x, y) : c.moveTo(x, y) } c.stroke(); c.setLineDash([]);
      const [ex, ey] = q(kk), [px, py] = q(Math.max(0, kk - .02)), ang = Math.atan2(ey - py, ex - px);
      if (r.plane) { c.translate(ex, ey); c.scale(.32 * (r.ps || 1), .32 * (r.ps || 1)); MOBJ.plane(c, { dir: ang }) } else if (kk > .05) { c.translate(ex, ey); c.rotate(ang); c.fillStyle = r.col || '#ffd23f'; c.beginPath(); c.moveTo(16, 0); c.lineTo(-14, -14); c.lineTo(-14, 14); c.closePath(); c.fill() } c.restore() }
    overlay(c, W, H, S, u, P, story);
    // finish: gentle vignette and a cool-warm grade, like a documentary map
    const v = c.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, W * .75); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); c.fillStyle = v; c.fillRect(0, 0, W, H);
  };
})(window);
