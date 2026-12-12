#!/usr/bin/env python3
"""v15 (1.6.0): kozmetik düzeltmeleri. game10.js ve ../index.html'i yerinde yamalar; ikinci kez çalıştırılırsa bir şey yapmaz."""
import pathlib, sys
D = pathlib.Path(__file__).resolve().parent
R = []
def r(a, b): R.append((a, b))
# --- oynanış: hayvan kostümü bölümün rastgele sırasını kaydırıyordu (güvercinler başka yere konuyordu) ---
r("if (AS.id !== 'normal') { pick([0]); return makeCreature(AS.id, 'cat'); } }", "if (AS.id !== 'normal') { if (!o.col || CUR_THEME === 'uzay' || LOCAL_ANI[CUR_THEME]) pick([0]); return makeCreature(AS.id, 'cat'); } }")
# --- oynanış: model, FLIX'in gerçekten çarptığı boya iner (zürafa 1.27, çarpışma 0.56 idi) ---
r("function makeCreature(id, kind) {\n  if (NEW_ANI.includes(id)) return makeCreature2(id, kind);",
"""function makeCreature(id, kind) {
  const m = makeCreature0(id, kind); m.g.updateMatrixWorld(true);
  const h = new THREE.Box3().setFromObject(m.g).max.y, lim = kind === 'dog' ? 0.92 : 0.68; if (h > lim) m.g.scale.multiplyScalar(lim / h); return m;
}
// a wing on a shoulder joint (the limb cylinders looked like cut pipes)
function wingOn(body, mat, x, y, z, rx, ry, rz) { const p = new THREE.Group(); p.position.set(x, y, z); body.add(p); part(SPH, mat, rx, ry, rz, 0, -ry * 0.8, 0, p); return p; }
function makeCreature0(id, kind) {
  if (NEW_ANI.includes(id)) return makeCreature2(id, kind);""")
# eklemler: kesik boru görünmesin (iki hayvan kurucusu)
r("if (endMat) part(SPH, endMat, endR, endR * 0.8, endR * 1.3, 0, -len, endR * 0.3, piv); return piv; }\nfunction makePerson", "if (endMat) part(SPH, endMat, endR, endR * 0.8, endR * 1.3, 0, -len, endR * 0.3, piv); part(SPH, mat, r * 1.0, r * 0.8, r * 1.0, 0, 0, 0, piv); return piv; }\nfunction makePerson")
# dinozor: boyun
r("    part(SPH, c, 0.2, 0.21, 0.3, 0, 0.36, 0, body); part(SPH, b, 0.15, 0.15, 0.22, 0, 0.32, 0.08, body);", "    part(SPH, c, 0.2, 0.21, 0.3, 0, 0.36, 0, body); part(SPH, b, 0.15, 0.15, 0.22, 0, 0.32, 0.08, body); { const nk = part(CYL, c, 0.085, 0.3, 0.085, 0, 0.55, 0.23, body); nk.rotation.x = 0.4; }")
# panda: omuz kuşağı
r("part(SPH, k, 0.23, 0.12, 0.12, 0, 0.44, 0.1, body);", "part(SPH, k, 0.222, 0.212, 0.1, 0, 0.405, 0.15, body);")
# tavuk ve ördek kanatları
r("const wg1 = leg(w, -0.16, 0.38, -0.02, 0.15, 0.06, w, 0.03), wg2 = leg(w, 0.16, 0.38, -0.02, 0.15, 0.06, w, 0.03); wg1.scale.set(0.6, 1, 1.6); wg2.scale.set(0.6, 1, 1.6);", "for (const sx of [-1, 1]) legs.push(wingOn(body, w, sx * 0.155, 0.4, -0.02, 0.035, 0.1, 0.13));")
r("const w1 = leg(c, -0.14, 0.3, -0.02, 0.12, 0.05, c, 0.03), w2 = leg(c, 0.14, 0.3, -0.02, 0.12, 0.05, c, 0.03); w1.scale.set(0.5, 1, 1.6); w2.scale.set(0.5, 1, 1.6);", "for (const sx of [-1, 1]) legs.push(wingOn(body, std(0xf0b800, 0.6), sx * 0.145, 0.3, -0.03, 0.035, 0.085, 0.13));")
# kurbağa ağzı gövdeden dışarı çıkan çubuktu
r("part(BOX, std(0x2a5a1a, 0.6), 0.16, 0.012, 0.01, 0, -0.04, 0.14, head);", "{ const mo = part(new THREE.TorusGeometry(1, 0.09, 6, 18, Math.PI), std(0x2a5a1a, 0.6), 0.075, 0.03, 0.05, 0, -0.045, 0.078, head); mo.rotation.z = Math.PI; mo.userData.noInk = true; }")
# --- insanlar ---
r("part(SPH, cl, 0.2, 0.1, 0.15, 0, 1.37, 0, body);", "part(SPH, cl, 0.206, 0.1, 0.156, 0, 1.368, 0, body);")
r("if (NS.cape) { const c = part(BOX, std(NS.cape, 0.7), 0.46, 0.8, 0.025, 0, 1.0, -0.19, m.body); c.rotation.x = 0.14; part(BOX, std(0xffc20e, 0.5), 0.41, 0.06, 0.31, 0, 0.8, 0, m.body); }",
  "if (NS.cape) { const cm = std(NS.cape, 0.7); cm.side = THREE.DoubleSide; const c = part(new THREE.CylinderGeometry(0.2, 0.34, 0.95, 18, 1, true, Math.PI * 0.55, Math.PI * 0.9), cm, 1.08, 1, 0.95, 0, 0.94, -0.015, m.body); c.userData.noInk = true; part(CYL, std(0xffc20e, 0.5), 0.212, 0.06, 0.162, 0, 0.8, 0, m.body); }")
r("part(CYL, std(0x1f3f7a, 0.6), 0.2, 0.08, 0.2, 0, 0.14, 0, m.head); part(CYL, std(0x1b2440, 0.6), 0.24, 0.02, 0.24, 0, 0.1, 0.04, m.head);", "part(SPH, std(0x1f3f7a, 0.6), 0.23, 0.17, 0.23, 0, 0.1, -0.01, m.head); part(CYL, std(0x1b2440, 0.6), 0.226, 0.05, 0.226, 0, 0.09, -0.01, m.head); part(SPH, std(0x10162a, 0.4), 0.15, 0.015, 0.12, 0, 0.075, 0.2, m.head);")
r("0.06, 0.05, 0.02, 0, 0.15, 0.2, m.head); part(BOX, std(0xffc20e, 0.3, 0.6), 0.07", "0.06, 0.05, 0.02, 0, 0.16, 0.205, m.head); part(BOX, std(0xffc20e, 0.3, 0.6), 0.07")
r("part(BOX, std(0xf8f8f8, 0.8), 0.36, 0.5, 0.3, 0, 0.8, 0, m.body);", "part(new THREE.CylinderGeometry(0.206, 0.25, 0.52, 20), std(0xf8f8f8, 0.8), 1, 1, 0.8, 0, 0.76, 0, m.body); part(BOX, std(0xc8d4dc, 0.8), 0.012, 0.5, 0.012, 0, 0.77, 0.184, m.body).userData.noInk = true;")
r("part(BOX, std(0xffe14a, 0.5), 0.38, 0.05, 0.25, 0, 0.75, 0, m.body);", "part(CYL, std(0xffe14a, 0.5), 0.21, 0.05, 0.16, 0, 0.86, 0, m.body); part(CYL, std(0xffe14a, 0.5), 0.21, 0.04, 0.16, 0, 1.14, 0, m.body);")
r("part(CYL, std(0x8a5a2a, 0.8), 0.15, 0.14, 0.15, 0, 0.2, 0, m.head); part(CYL, std(0x3a2a1a, 0.8), 0.155, 0.03, 0.155, 0, 0.15, 0, m.head); part(BOX, std(0xe22511, 0.8), 0.2, 0.06, 0.2, 0, 1.25, 0.05, m.body);", "part(SPH, std(0x8a5a2a, 0.8), 0.19, 0.2, 0.2, 0, 0.17, 0, m.head); part(CYL, std(0x3a2a1a, 0.8), 0.196, 0.035, 0.205, 0, 0.155, 0, m.head); part(CYL, std(0xe22511, 0.8), 0.15, 0.06, 0.14, 0, 1.43, 0.01, m.body); { const bn = part(new THREE.ConeGeometry(1, 1, 4), std(0xe22511, 0.8), 0.09, 0.14, 0.03, 0, 1.34, 0.15, m.body); bn.rotation.x = Math.PI - 0.15; }")
r("part(CYL, std(0xffffff, 0.8), 0.16, 0.05, 0.16, 0, 1.32, 0, m.body);", "part(CYL, std(0xffffff, 0.8), 0.23, 0.035, 0.2, 0, 1.43, 0, m.body);")
r("part(SPH, std(0x1b1b22, 0.8), 0.175, 0.17, 0.17, 0, 0.01, 0, m.head); part(BOX, std(0xf1c7a0, 0.7), 0.2, 0.05, 0.03, 0, 0.03, 0.155, m.head); part(CYL, std(0xc8102e, 0.7), 0.18, 0.03, 0.18, 0, 0.1, 0, m.head); const t = part(BOX, std(0xc8102e, 0.7), 0.03, 0.18, 0.02, 0.04, 0.02, -0.18, m.head); t.rotation.z = 0.4; part(BOX, std(0xc8102e, 0.7), 0.38, 0.05, 0.27, 0, 0.78, 0, m.body);",
  "part(SPH, std(0x1b1b22, 0.8), 0.226, 0.226, 0.224, 0, 0.01, -0.004, m.head); part(SPH, std(0xf1c7a0, 0.7), 0.15, 0.048, 0.05, 0, 0.025, 0.185, m.head).userData.noInk = true; for (const sx of [-1, 1]) part(SPH, std(0x111111, 0.3), 0.024, 0.03, 0.015, sx * 0.065, 0.025, 0.228, m.head).userData.noInk = true; part(CYL, std(0xc8102e, 0.7), 0.222, 0.045, 0.22, 0, 0.1, 0, m.head); for (const sx of [-1, 1]) { const t = part(BOX, std(0xc8102e, 0.7), 0.04, 0.2, 0.015, sx * 0.04, 0.0, -0.235, m.head); t.rotation.z = sx * 0.35; } part(CYL, std(0xc8102e, 0.7), 0.21, 0.055, 0.16, 0, 0.82, 0, m.body);")
# --- FLIX ---
r("const rib = mesh(new THREE.CylinderGeometry(0.012, 0.02, 1.05, 5), std(0xffffff, 0.5), 0, 0.52, 0.012, piv); rib.userData.noInk = true;",
  "const rib = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([0, 0.2, 0.4, 0.6, 0.8, 0.93].map((v) => new THREE.Vector3(0, v * 1.25, -0.12 * v * v * 1.25 + 0.004))), 14, 0.011, 5), std(0xffffff, 0.5), 0, 0, 0, piv); rib.userData.noInk = true; // follows the bend of the feather")
r("bayrak: {pat: 'moonstar', b1: 0xffffff, b2: 0xe22511}", "bayrak: {pat: 'gloss', acc: 'moonstar', b1: 0xffffff, b2: 0xffffff}")
r("{id: 'buz', name: 'Buz', price: 2500, body: 0xbfe9ff, fe: [0xffffff, 0x8fd8ff, 0xd8f4ff], glow: 0.35}", "{id: 'buz', name: 'Buz', price: 2500, body: 0x8fd0f4, fe: [0x9adcff, 0x4fb4f0, 0xb8ecff], glow: 0.05}")
r("g.addColorStop(0, '#e8f8ff'); g.addColorStop(1, '#8fd0f4');", "g.addColorStop(0, '#a8dcf8'); g.addColorStop(1, '#5aaee0');")
r("fe: [0xffe27a, 0xffb000, 0xfff1b8], metal: 0.6, glow: 0.25}", "fe: [0xffd23a, 0xf09a00, 0xffe27a], metal: 0.35, glow: 0.12}")
r("body: 0xd8dce4, fe: [0xffffff, 0xb8c0cc, 0xffffff], metal: 0.95, glow: 0.1}", "body: 0xd8dce4, fe: [0xe8f0fa, 0x8fa4c4, 0xe8f0fa], metal: 0.3, glow: 0.5}")
r("new THREE.SphereGeometry(0.37, 20, 8, -0.9, 1.8, 1.2, 0.5), new THREE.MeshStandardMaterial({color: 0x1b1330, metalness: 0.9, roughness: 0.1, emissive: 0x1f6fd1, emissiveIntensity: 0.3}), 0, 0.02, 0);", "new THREE.CylinderGeometry(0.385, 0.372, 0.13, 20, 1, true, -0.95, 1.9), new THREE.MeshStandardMaterial({color: 0x2a7ae8, metalness: 0.2, roughness: 0.1, emissive: 0x1f6fd1, emissiveIntensity: 0.6, side: THREE.DoubleSide}), 0, 0.255, 0);")
r("new THREE.TorusGeometry(0.22, 0.025, 8, 30), glow(0xfff200, 1.0), 0, 1.45, 0);", "new THREE.TorusGeometry(0.3, 0.028, 8, 36), glow(0xfff200, 1.0), 0, 1.86, -0.12);")
r("case 'moon': { const m = M(new THREE.SphereGeometry(0.09, 12, 10), glow(0xfff6c0, 0.7), 0.42, 0.6, 0.0); for (let i = 0; i < 3; i++) M(new THREE.OctahedronGeometry(0.035), glow([0x00e5ff, 0xff2bd6, 0x9dff00][i], 0.9), -0.4 + i * 0.05, 0.55 + i * 0.12, 0.1); break; }",
  """case 'moon': { const m = M(moonGeo(0.14), glow(0xfff6c0, 0.8), 0, 0.25, 0.375); m.userData.noInk = true; const m2 = M(moonGeo(0.14), glow(0xfff6c0, 0.8), 0, 0.25, -0.375); m2.rotation.y = Math.PI; m2.userData.noInk = true; break; }
    case 'moonstar': for (const s of [1, -1]) { const e = new THREE.Group(); e.rotation.y = s > 0 ? 0 : Math.PI; g.add(e); const a = mesh(moonGeo(0.15), glow(0xffffff, 0.35), -0.05, 0.25, 0.378, e), b = mesh(starGeo(0.07), glow(0xffffff, 0.35), 0.1, 0.25, 0.366, e); a.userData.noInk = b.userData.noInk = true; b.rotation.y = 0.25; } break;""")
r("// accessories that sit on the toy", """// flat emblems: crescent (two arcs) and a five-pointed star
function moonGeo(r) { const s = new THREE.Shape(); s.absarc(0, 0, r, 0.62, Math.PI * 2 - 0.62, false); s.absarc(r * 0.3, 0, r * 0.76, Math.PI * 2 - 0.87, 0.87, true); return new THREE.ExtrudeGeometry(s, {depth: 0.02, bevelEnabled: false, curveSegments: 20}); }
function starGeo(r) { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.4 : r; s[i ? 'lineTo' : 'moveTo'](Math.cos(a) * q, Math.sin(a) * q); } return new THREE.ExtrudeGeometry(s, {depth: 0.02, bevelEnabled: false}); }
// accessories that sit on the toy""")
r("M(new THREE.OctahedronGeometry(0.04), glow(0xffffff, 0.6), Math.sin(a) * 0.38, 0.5 + (i % 2) * 0.08, Math.cos(a) * 0.38); }", "M(new THREE.OctahedronGeometry(0.06), std(0xdff4ff, 0.1), Math.sin(a) * 0.27, 0.49, Math.cos(a) * 0.27).userData.noInk = true; }")
r("M(new THREE.SphereGeometry(0.045, 8, 6), glow(0xffc20e, 1.0), s * 0.13, 0.3, 0.33); break;", "M(new THREE.SphereGeometry(0.05, 10, 8), glow(0xffe14a, 1.0), s * 0.13, 0.25, 0.335).userData.noInk = true; break;")
r("s * 0.32, 0.38, -0.25); wg.scale.set(1, 0.55, 0.12); wg.rotation.y = s * 0.6;", "s * 0.36, 0.46, -0.16); wg.scale.set(1, 0.5, 0.1); wg.rotation.y = s * 0.5; wg.rotation.z = s * 0.35;")
r("std(0x1b1330, 0.3), s * 0.12, 0.3, 0.33); break;", "std(0x1b1330, 0.3), s * 0.12, 0.255, 0.345); break;")
r("0.38 + i * 0.02, 0.2 + i * 0.12, 0.12); break;", "Math.sin(i * 1.3) * 0.36, 0.5 + (i % 3) * 0.1, Math.cos(i * 1.3) * 0.36).userData.noInk = true; break;")
# denenen her kostümün eski süsü ekran kartında kalıyordu
r("if (U.acc) { model.remove(U.acc); U.acc = null; }", "if (U.acc) { model.remove(U.acc); U.acc.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material && o.material.isMeshStandardMaterial) o.material.dispose(); }); U.acc = null; }")
# dükkân resminde şapkalar ve tüy uçları kesikti
r("const dist = R / Math.tan(14 * Math.PI / 180) * 0.98;", "const dist = R / Math.tan(14 * Math.PI / 180) * 1.0 + Math.max(s.x, s.z) * 0.5 + R * 0.12;")
# --- iz: uçuşun başında boş noktalar sahnenin ortasında (0,0,0) görünüyordu; her noktayı FLIX'in yerinden başlat ---
r("if (emit) { const k = trailK++ % trailN;", "if (emit) { if (!trail.visible) { for (let q = 0; q < trailN; q++) { trailPos.set([emit.x, emit.y, emit.z], q * 3); trailCol.set(trailColor(q).toArray(), q * 3); } trailK = 0; } const k = trailK++ % trailN;")
r("Flix Atış 1.5.9", "Flix Atış 1.6.0")

opt = {"Flix Atış 1.5.9"}
for f in (D / 'game10.js', D.parent / 'index.html', D / 'shell7.html'):
    s = f.read_text(encoding='utf-8'); n = 0
    if 'makeCreature0' in s or (f.name == 'shell7.html' and '1.6.0' in s): print(f.name, 'zaten yamalı'); continue
    for a, b in R:
        c = s.count(a)
        if f.name == 'shell7.html' and a not in opt: continue
        if a in opt:
            s = s.replace(a, b); n += c; continue
        if c != 1: sys.exit('%s: %d kez bulundu: %s' % (f.name, c, a[:90]))
        s = s.replace(a, b); n += 1
    f.write_text(s, encoding='utf-8'); print(f.name, n, 'değişiklik')
