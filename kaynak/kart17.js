// ---- v17: score card to send to a friend (1080x1350). Everything on it comes from the hole that was just finished:
// shots, par, stars, world, level, the player's own FLIX and trail, and the real flight of every shot over the real street.
let cardBusy = false;
function cardFrame(cam, pts, w, h, turn = 1.0, e = 1.0) { // from above, turned so that the street runs across the wide picture; steps back until every point fits
  const a = startPos(LV), yaw = Math.atan2(bucket.x - a.x, bucket.z - a.z) + turn, bb = new THREE.Box3().setFromPoints(pts), c = bb.getCenter(new V3());
  cam.aspect = w / h; cam.near = 1; cam.far = 400; cam.updateProjectionMatrix();
  for (let d = 13; d < 160; d *= 1.05) {
    cam.position.set(c.x - Math.sin(yaw) * Math.cos(e) * d, c.y + Math.sin(e) * d, c.z - Math.cos(yaw) * Math.cos(e) * d);
    cam.lookAt(c); cam.updateMatrixWorld(true);
    if (pts.every((p) => { const q = p.clone().project(cam); return Math.abs(q.x) < 0.84 && q.y < 0.7 && q.y > -0.8 && q.z < 1; })) break;
  }
}
function cardPhoto(w, h) { // the street in 3D, returns the picture and where the points landed on it
  const cam = new THREE.PerspectiveCamera(38, w / h, 1, 400), pts = P.path.flatMap((f) => f.p).concat([new V3(bucket.x, bucket.rimY + 1.2, bucket.z)]);
  cardFrame(cam, pts, w, h);
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const pr = renderer.getPixelRatio(), fog = scene.fog, f0 = fog && [fog.near, fog.far], hide = [toyShadow, arrowG, trail, ...parts.map((p) => p.m)], was = hide.map((m) => m.visible);
  const sunT = sun.target.position.clone(), sunP = sun.position.clone(), c = new THREE.Box3().setFromPoints(pts).getCenter(new V3());
  try {
    for (const o of OCC) if (o.cur !== 1) { occAlpha(o, 1); o.a = 1; }
    hide.forEach((m) => { m.visible = false; }); if (fog) { fog.near = 300; fog.far = 600; }
    sun.target.position.copy(c); sun.position.copy(c).add(new V3(8, 20, 7)); sun.target.updateMatrixWorld();
    renderer.setPixelRatio(1); renderer.setSize(w, h, false); renderer.render(scene, cam); cv.getContext('2d').drawImage(renderer.domElement, 0, 0, w, h);
  } finally {
    hide.forEach((m, i) => { m.visible = was[i]; }); if (fog) { fog.near = f0[0]; fog.far = f0[1]; }
    sun.target.position.copy(sunT); sun.position.copy(sunP); renderer.setPixelRatio(pr); renderer.setSize(VW(), VH()); renderer.render(scene, camera);
  }
  const at = (p) => { const q = p.clone().project(cam); return [(q.x + 1) / 2 * w, (1 - q.y) / 2 * h]; };
  return {cv, at};
}
const tr6 = (s) => window.FlixI18n ? FlixI18n.t(s) : s; // whole phrases in the chosen language
function cardToy(size) { // the player's own FLIX, feathers open
  const R = thumbR(); if (R.fail) return null; const sd = seed; seed = 77;
  try {
    const m = makeToy(); applySkinTo(m, SKINS.find((s) => s.id === SAVE.skin) || SKINS[0]); m.userData.fe.forEach((f, i) => { f.rotation.z = -(i - 1) * 0.72; });
    R.r.setSize(size, size, false); snapThumb(m, -0.35); const c = document.createElement('canvas'); c.width = c.height = size; c.getContext('2d').drawImage(R.r.domElement, 0, 0); return c;
  } catch (e) { console.warn('card toy', e); return null; } finally { seed = sd; R.r.setSize(144, 144); }
}
function drawCard() {
  const W = 1080, H = 1350, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
  const n = P.shot, w = WORLDS[WIDX(cur)], BIG = "'Barlow Condensed',Impact,sans-serif", RUB = 'Rubik,sans-serif', navy = '#022753', yel = '#ffc20e', red = '#e22511';
  const rr = (x, y, a, b, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + a, y, x + a, y + b, r); g.arcTo(x + a, y + b, x, y + b, r); g.arcTo(x, y + b, x, y, r); g.arcTo(x, y, x + a, y, r); g.closePath(); };
  const big = (t, x, y, size, col, maxW, al) => { let s = size; do { g.font = `italic 900 ${s}px ${BIG}`; s -= 4; } while (maxW && g.measureText(t).width > maxW && s > 24); g.textAlign = al || 'left'; g.lineJoin = 'round'; g.lineWidth = s * 0.13; g.strokeStyle = g.fillStyle = navy; g.fillText(t, x, y + s * 0.07); g.strokeText(t, x, y + s * 0.07); g.strokeText(t, x, y); g.fillStyle = col; g.fillText(t, x, y); return g.measureText(t).width; };
  // background: the home screen's red burst
  const bg = g.createRadialGradient(W / 2, 560, 60, W / 2, 560, 1000); bg.addColorStop(0, '#f5452a'); bg.addColorStop(0.5, red); bg.addColorStop(1, '#b81606'); g.fillStyle = bg; g.fillRect(0, 0, W, H);
  g.fillStyle = 'rgba(255,194,14,.15)'; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6 - 0.2; g.beginPath(); g.moveTo(W / 2, 560); g.arc(W / 2, 560, 1300, a, a + Math.PI / 18); g.fill(); }
  // claim
  big(n === 1 ? 'TEK ATIŞTA' : n + ' ATIŞTA', 56, 178, 176, yel, 700); big('KOVAYA SOKTUM!', 56, 300, 118, '#fff', 740);
  const logo = document.querySelector('.hlogo img'); if (logo && logo.naturalWidth) { const lw = 200, lh = lw * logo.naturalHeight / logo.naturalWidth; g.drawImage(logo, W - 56 - lw, 44, lw, lh); g.save(); g.translate(W - 56 - lw / 2, 44 + lh + 30); g.rotate(-0.035); g.fillStyle = navy; rr(-84, -26, 168, 52, 10); g.fill(); g.font = `italic 900 40px ${BIG}`; g.textAlign = 'center'; g.fillStyle = yel; g.fillText('ATI\u200bŞ', 0, 14); g.restore(); }
  // the hole, seen from above, with every shot
  const px = 56, py = 352, pw = W - 112, ph = 560, ph3 = cardPhoto(pw, ph);
  g.fillStyle = 'rgba(2,39,83,.4)'; rr(px, py + 14, pw, ph, 40); g.fill(); g.save(); rr(px, py, pw, ph, 40); g.clip(); g.translate(px, py); g.drawImage(ph3.cv, 0, 0);
  const lines = P.path.map((f) => f.p.map(ph3.at)); g.lineCap = g.lineJoin = 'round';
  for (const [lw, col] of [[17, navy], [9, null]]) lines.forEach((L, i) => { if (L.length < 2) return; g.beginPath(); L.forEach((q, k) => g[k ? 'lineTo' : 'moveTo'](q[0], q[1])); g.lineWidth = lw; g.strokeStyle = col || (P.path[i].out ? '#ff8a7a' : '#' + new THREE.Color(trailColor(i * 5)).getHexString()); g.stroke(); });
  P.path.forEach((f, i) => { if (f.out && lines[i].length) { const q = lines[i][lines[i].length - 1]; big('×', q[0], q[1] + 24, 76, '#ff8a7a', 0, 'center'); } });
  const spots = []; lines.forEach((L, i) => { if (!L.length) return; const near = spots.find((o) => Math.hypot(o.x - L[0][0], o.y - L[0][1]) < 44); if (near) near.n.push(P.path[i].n); else spots.push({x: L[0][0], y: L[0][1], n: [P.path[i].n]}); });
  for (const o of spots) { g.font = `italic 900 36px ${BIG}`; const t = o.n.join(' · '), hw = Math.max(25, g.measureText(t).width / 2 + 14), x = Math.max(hw + 8, Math.min(pw - hw - 8, o.x)); rr(x - hw, o.y - 25, hw * 2, 50, 25); g.fillStyle = '#fff'; g.fill(); g.lineWidth = 6; g.strokeStyle = navy; g.stroke(); g.textAlign = 'center'; g.fillStyle = navy; g.fillText(t, x - 1, o.y + 12); }
  { const q = ph3.at(new V3(bucket.x, bucket.rimY + 0.4, bucket.z)); g.save(); g.translate(Math.max(110, Math.min(pw - 110, q[0])), Math.max(84, q[1] - 34)); g.fillStyle = navy; g.beginPath(); g.moveTo(-16, -10); g.lineTo(16, -10); g.lineTo(0, 14); g.fill(); rr(-76, -62, 152, 54, 14); g.fill(); g.font = `italic 900 38px ${BIG}`; g.textAlign = 'center'; g.fillStyle = yel; g.fillText('KOVA', 0, -21); g.restore(); }
  g.restore(); g.lineWidth = 10; g.strokeStyle = navy; rr(px, py, pw, ph, 40); g.stroke();
  { const t = w.name + ' · BÖLÜM ' + (WLOC(cur) + 1); g.font = `800 30px ${RUB}`; const tw = g.measureText(t).width + 44; g.fillStyle = w.col; rr(px + 26, py - 28, tw, 60, 16); g.fill(); g.lineWidth = 7; g.strokeStyle = navy; g.stroke(); g.fillStyle = '#fff'; g.textAlign = 'left'; g.fillText(t, px + 48, py + 13); }
  // golf score strip
  const sy = 946; g.fillStyle = navy; rr(56, sy + 8, W - 112, 120, 28); g.fill(); g.fillStyle = '#fff8ea'; rr(56, sy, W - 112, 120, 28); g.fill(); g.lineWidth = 8; g.strokeStyle = navy; g.stroke();
  const cell = (x, k, v, col) => { g.textAlign = 'center'; g.font = `800 22px ${RUB}`; g.fillStyle = 'rgba(2,39,83,.65)'; g.fillText(k, x, sy + 38); g.font = `italic 900 68px ${BIG}`; g.fillStyle = col; g.fillText(v, x, sy + 100); };
  cell(150, 'ATIŞ', n, red); cell(300, 'PAR', LV.par, navy); if (P.pen) cell(440, 'CEZA', P.pen, navy);
  const star = (x, y, r, on) => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.45 : r; g[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); g.lineJoin = 'round'; g.lineWidth = 8; g.strokeStyle = navy; g.stroke(); g.fillStyle = on ? yel : '#d9d4c8'; g.fill(); };
  for (let k = 0; k < 3; k++) star((P.pen ? 566 : 480) + k * 82, sy + 62, 34, k < starsFor(n, LV.par));
  // dare, name, stores; the player's FLIX on the right
  const toy = cardToy(440); if (toy) g.drawImage(toy, W - 424, 908, 440, 440);
  big(n === 1 ? 'SEN DE YAPABİLİR MİSİN?' : 'SEN KAÇ ATIŞTA SOKARSIN?', 56, 1176, 76, yel, 610);
  g.textAlign = 'left'; big('FLIX ATIŞ', 56, 1254, 64, '#fff'); g.font = `700 28px ${RUB}`; g.fillStyle = '#fff'; g.fillText("Ücretsiz oyna · flixgamestudios.com", 56, 1306);
  if (window.FlixGun) FlixGun.seal(g, 948, 372, 92);
  return cv;
}
async function shareCard() {
  if (cardBusy || endBusy || state !== 'end' || P.phase !== 'won') return; cardBusy = true; const b = $('shareB'), was = b.innerHTML; b.disabled = true; b.querySelector('span').textContent = 'Hazırlanıyor';
  try {
    if (document.fonts && document.fonts.load) await Promise.race([Promise.all(["italic 900 60px 'Barlow Condensed'", '800 30px Rubik'].map((f) => document.fonts.load(f, 'ATIŞ ığüşöçİĞ 3'))), new Promise((r) => setTimeout(r, 1500))]).catch(() => {});
    await new Promise((r) => setTimeout(r, 30)); // lets the button repaint before the picture is drawn
    const w = WORLDS[WIDX(cur)], n = P.shot, cv = drawCard();
    const r = window.FlixShare ? await window.FlixShare.send(cv, {game: 'atis', title: 'Flix Atış', text: ['Flix Atış, ' + tr6(w.name[0] + w.name.slice(1).toLocaleLowerCase('tr')) + ' · ' + tr6('Bölüm ' + (WLOC(cur) + 1)) + '.', tr6(`FLIX'i ${n === 1 ? 'tek' : n} atışta kovaya soktum.`), tr6('Sen kaç atışta sokarsın?')].join(' ')}) : 'failed';
    if (r === 'failed') toastShop('Paylaşılamadı', 'biraz sonra tekrar dene'); else if (r === 'saved') toastShop('Kart indirildi', 'arkadaşına gönderebilirsin');
  } catch (e) { console.warn('card', e); toastShop('Paylaşılamadı', 'biraz sonra tekrar dene'); }
  b.innerHTML = was; b.disabled = false; cardBusy = false;
}
$('shareB').addEventListener('click', shareCard);
