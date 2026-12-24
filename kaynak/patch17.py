#!/usr/bin/env python3
"""v17 (1.7.0): meydan okuma kartı, bitiş ekranı kilidi, dürüst dükkân. game10.js, shell7.html ve ../index.html'i yerinde yamalar.
Yeniden çalıştırılabilir: işaretler arasındaki kart (kart17.js) ve paylaşım köprüsünü (../app/www/flix-share.js) yeniler, diğer yamaları bir kez uygular."""
import pathlib, sys
D = pathlib.Path(__file__).resolve().parent
B, E = '// >>> KART 17\n', '// <<< KART 17\n'
SB, SE = '<script>/* FLIX share */\n', '</script><!-- /FLIX share -->\n'
card = B + (D / 'kart17.js').read_text(encoding='utf-8') + E
share = SB + (D.parent / 'app' / 'www' / 'flix-share.js').read_text(encoding='utf-8') + SE
JS = [
  # --- the flight of every shot, for the card ---
  ("P.from = startPos(LV); placeToy(P.from); toyRoot.quaternion.identity(); P.yaw = autoYaw(P.from);\n", "P.path = []; P.from = startPos(LV); placeToy(P.from); toyRoot.quaternion.identity(); P.yaw = autoYaw(P.from);\n"),
  ("P.phase = 'fly'; P.flyT = 0; SAVE.seen = 1; save();", "P.phase = 'fly'; P.flyT = 0; P.path.push({n: P.shot, p: [P.from.clone()]}); SAVE.seen = 1; save();"),
  ("    if (P.body) { placeToy(P.body.p); tuyUI(); }\n", "    if (P.body) { placeToy(P.body.p); tuyUI(); const f = P.path && P.path[P.path.length - 1]; if (f && f.p.length < 400 && f.p[f.p.length - 1].distanceTo(P.body.p) > 0.25) f.p.push(P.body.p.clone()); }\n"),
  ("  featherOff();\n  if (how === 'in') return win();", "  featherOff();\n  { const f = P.path && P.path[P.path.length - 1]; if (f) { f.p.push(B.p.clone()); f.out = how !== 'in' && !(how === 'rest' && islandAt(B.p.x, B.p.z) && B.p.y > -0.4); } }\n  if (how === 'in') return win();"),
  # --- end screen: 1 s touch lock on SONRAKİ / TEKRAR (was only in the unreleased 1.5.7) ---
  ("let endBusy = false;\nasync function endGo(brk, go) { if (endBusy) return;", "let endBusy = false, endT0 = 0;\nasync function endGo(brk, go) { if (endBusy || cardBusy || (!BOT && Date.now() - endT0 < 1000)) return;"),
  ("    $('endT').textContent = rating(P.shot, LV.par);", "    endT0 = Date.now(); $('shareB').hidden = BOT; $('endT').textContent = rating(P.shot, LV.par);"),
  ("    $('endT').textContent = 'OLMADI!';", "    endT0 = Date.now(); $('shareB').hidden = true; $('endT').textContent = 'OLMADI!';"),
  # the store's rating window never opens over the share sheet
  ("maybeAsk(() => state === 'end' && !$('endL').hidden)", "maybeAsk(() => state === 'end' && !$('endL').hidden && !cardBusy)"),
  ("if (!endBusy) startLevel(cur); });", "if (!endBusy && !cardBusy) startLevel(cur); });"),
  ("if (!endBusy) openLevels(); });", "if (!endBusy && !cardBusy) openLevels(); });"),
  # --- shop: in the app only real store prices; bonus labels are worked out from them ---
  ("function priceOf(p) { return (window.FlixNative && window.FlixNative.price(p.id)) || p.price; }",
   "// in the app: the store's own price or null (never the web demo's TL price). Without a price the product is not offered.\n"
   "function priceOf(p) { return NATIVE ? (window.FlixNative && window.FlixNative.price(p.id)) || null : p.price; }\n"
   "function amountOf(p) { return NATIVE ? (window.FlixNative && window.FlixNative.amount && window.FlixNative.amount(p.id)) || 0 : parseFloat(p.price.replace(/[^\\d,]/g, '').replace(',', '.')); }\n"
   "// '+%20' = that many more feathers for the same money than the smallest pack, from the prices shown right now\n"
   "function packTag(p) { const a0 = amountOf(PACKS[0]), a = amountOf(p); if (!a0 || !a || p === PACKS[0]) return ''; const more = Math.floor((p.fe / a) / (PACKS[0].fe / a0) * 100 - 100 + 0.5); return more >= 5 ? '%' + more + ' FAZLA' : ''; }\n"
   "let shopT0 = 0;\n"
   "const storeReady = () => !NATIVE || [STARTER, NOADS, ...PACKS].some((p) => priceOf(p)), STORE = /android/i.test(navigator.userAgent) ? 'Google Play' : 'App Store';"),
  ("    if (!SAVE.starter) html += `<button class=\"item wide deal\"", "    if (!SAVE.starter && priceOf(STARTER)) html += `<button class=\"item wide deal\""),
  ("    for (const p of PACKS) html += `<button class=\"item pack\" data-buy=\"${p.id}\">${p.tag ? `<i class=\"tg\">${p.tag}</i>` : ''}", "    for (const p of PACKS) if (priceOf(p)) html += `<button class=\"item pack\" data-buy=\"${p.id}\">${packTag(p) ? `<i class=\"tg\">${packTag(p)}</i>` : ''}"),
  ("    html += `<button class=\"item wide\" data-buy=\"${NOADS.id}\"", "    if (SAVE.noads || priceOf(NOADS)) html += `<button class=\"item wide\" data-buy=\"${NOADS.id}\""),
  ("    html += `<div class=\"note\">${NATIVE ? 'Ödemeler App Store üzerinden alınır.' : 'Web sürümü: ödeme ekranı demodur, gerçek ödeme alınmaz.'}</div>`;",
   "    if (!storeReady()) html += Date.now() - shopT0 < 8000 ? '<div class=\"note\">Mağaza fiyatları yükleniyor…</div>' : '<div class=\"item wide earn\"><div class=\"nm\">Tüy paketleri şu an satışta değil<small>Tüy kazanmanın üç yolu: bölüm bitir, her gün hediyeni al, yukarıdaki reklamı izle.</small></div></div>';\n"
   "    else html += `<div class=\"note\">${NATIVE ? 'Tek seferlik ödeme, abonelik yok. Ödeme ' + STORE + ' üzerinden alınır.' : 'Web sürümü: ödeme ekranı demodur, gerçek ödeme alınmaz.'}</div>`;\n"
   "    if (NATIVE) html += '<button class=\"note rest\" id=\"shopRest\">Satın alımları geri yükle</button>';"),
  ("  const g = $('shopGrid'); let html = '';", "  $('shopTip').innerHTML = TABS[shopTab] ? 'Bir kez dokun: üstünde dene.<br>Tekrar dokun: tüyle al.' : storeReady() ? 'Paketler gerçek parayla alınır.<br>Ödemeden önce mağaza onay ister.' : 'Tüyle kostüm, iz ve<br>yeni haritalar açılır.';\n  const g = $('shopGrid'); let html = '';"),
  ("  const ff = $('freeFe'); if (ff)", "  const sr = $('shopRest'); if (sr) sr.addEventListener('click', restoreAll);\n  const ff = $('freeFe'); if (ff)"),
  ("function openShop(tab) { state = 'shop';", "function openShop(tab) { state = 'shop'; if (!storeReady()) { shopT0 = Date.now(); setTimeout(() => { if (state === 'shop' && shopTab === 'fe') renderShop(); }, 8100); }"),
  ("$('restRow').addEventListener('click', async () => { if (!window.FlixNative) return; $('restT').textContent = '...'; try { await window.FlixNative.restore(); toastShop('Geri yüklendi', 'satın alımların kontrol edildi'); }",
   "$('restRow').addEventListener('click', restoreAll);\nasync function restoreAll() { if (!window.FlixNative || $('restT').textContent === '...') return; $('restT').textContent = '...'; try { const got = await window.FlixNative.restore(); if (got && got.length) toastShop('Geri yüklendi', 'satın alımların hesabında'); else toastShop('Geri yüklenecek bir şey yok', 'bu hesapta kalıcı satın alım bulunamadı'); }"),
  ("$('restT').textContent = 'Geri yükle'; setUI(); });", "$('restT').textContent = 'Geri yükle'; setUI(); }"),
  ("$('restRow').hidden = !NATIVE; $('adsT')", "$('restRow').hidden = !NATIVE; $('adsRow').querySelector('small').textContent = SAVE.noads ? 'Ödüllü reklamlar isteğe bağlı' : storeReady() ? 'Reklamsız paket dükkânda' : 'Yalnız bölüm aralarında'; $('adsT')"),
  (", tag: '+%20'}", "}"), (", tag: '+%40'}", "}"), (", tag: 'EN POPÜLER'}", "}"), (", tag: 'EN AVANTAJLI'}", "}"),
]
HTML = [
  ('<span>Bir kez dokun: üstünde dene.<br>Tekrar dokun: satın al.</span>', '<span id="shopTip">Bir kez dokun: üstünde dene.<br>Tekrar dokun: satın al.</span>'),
  ('<div class="topbar"><div class="cur nob">', '<div class="topbar"><button class="mbtn sh" id="shareB" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V3M7.5 7L12 2.8 16.5 7"/><path d="M5 12v8h14v-8"/></svg><span>Arkadaşına meydan oku</span></button><div class="cur nob">'),
  ("#endL .topbar{justify-content:flex-end}", "#endL .topbar{justify-content:space-between;gap:8px}#endL .cur{margin-left:auto;flex:none}\n.mbtn.sh{padding:7px 12px 7px 9px;font-size:14px;gap:6px;border-radius:14px;box-shadow:0 3px 0 rgba(2,39,83,.35);white-space:nowrap}.mbtn.sh svg{width:19px;height:19px}.mbtn.sh:disabled{opacity:.7}@media (max-height:640px){#end{padding-top:calc(var(--sat) + 58px);padding-bottom:calc(var(--sab) + 134px)}#end .card{padding:11px 14px 10px}#endT{font-size:46px}#endW{font-size:14px;margin-top:3px}#endStars{margin-top:7px}#endStars svg{width:42px;height:42px}#endRows{margin-top:6px;font-size:13px}#endRows .row{padding:3px 2px}#endRows .tot{padding-top:5px;font-size:15px}#end .adbtn{margin-top:8px;padding:5px 10px}}@media (max-width:340px){#shopTabs button{font-size:12px}}\n.item.earn{box-shadow:none}.note.rest{background:none;text-decoration:underline;opacity:.75;padding:8px;font-size:13px;color:var(--navy)}"),
]
VER = [('Flix Atış 1.6.1 · FLIX TOYS', 'Flix Atış 1.7.0 · FLIX TOYS'), ('"name": "Flix Atış", "version": "1.6.1"', '"name": "Flix Atış", "version": "1.7.0"')]
def between(s, b, e, block): i = s.index(b); return s[:i] + block + s[s.index(e, i) + len(e):]
for f, reps in ((D / 'game10.js', JS), (D / 'shell7.html', HTML + VER), (D.parent / 'index.html', JS + HTML + VER)):
    s = f.read_text(encoding='utf-8'); done = 'endT0' in s if f.name == 'game10.js' else 'id="shareB"' in s
    if not done:
        for a, b in reps:
            c = s.count(a); want = 2 if a.startswith('maybeAsk(') else 1
            if c != want: sys.exit('%s: %d kez bulundu: %s' % (f.name, c, a[:100]))
            s = s.replace(a, b)
    if f.name != 'shell7.html':
        if B in s: s = between(s, B, E, card)
        else: s = s.replace('dailyUI();\n\n\nif (!NATIVE || BOT)', 'dailyUI();\n' + card + '\nif (!NATIVE || BOT)', 1)
        if B not in s: sys.exit(f.name + ': kart yeri bulunamadı')
    if f.name != 'game10.js':
        if SB in s: s = between(s, SB, SE, share)
        else: s = s.replace('<script src="@@THREE@@">' if f.name == 'shell7.html' else '<script src="https://cdnjs', share + ('<script src="@@THREE@@">' if f.name == 'shell7.html' else '<script src="https://cdnjs'), 1)
        if SB not in s: sys.exit(f.name + ': paylaşım köprüsünün yeri bulunamadı')
    f.write_text(s, encoding='utf-8'); print(f.name, 'zaten yamalı, kart yenilendi' if done else 'yamalandı')
