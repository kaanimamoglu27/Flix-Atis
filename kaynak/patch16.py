#!/usr/bin/env python3
"""v16 (1.6.0): özgün müzik ve ses efektleri + dükkândan oyuna geçince FLIX'in görünmez kalması.
Ses motoru flix-ses.js (bütün Flix oyunlarında aynı dosya), besteler ve efektler ses16.js. Yeniden çalıştırılabilir:
işaretler arasındaki ses bölümünü yeniler, diğer yamaları bir kez uygular."""
import pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
B, E = '// >>> FLIX SES\n', '// <<< FLIX SES\n'
block = B + (D / 'flix-ses.js').read_text() + """let AC = null; // the engine owns the audio context now
function audio() { if (!SAVE.snd) return; SES.wrapAds(window.FlixAds); SES.setMusic(SAVE.mus !== 0); SES.unlock(); }
""" + (D / 'ses16.js').read_text() + E
R = [
  ("function openHome() {\n", "function openHome() {\n  SES.play('menu');\n"),
  ("  cur = i; buildLevel(i); audio();\n", "  cur = i; buildLevel(i); audio(); SES.play(CUR_THEME); SES.level(0.5); toyRoot.visible = true; if (podium) podium.visible = false; // the shop hides the FLIX on the people and animal tabs\n"),
  ("if (on && state === 'play') { state = 'pause';", "if (on && state === 'play') { SES.level(0.15); state = 'pause';"),
  ("else if (!on && state === 'pause') { state = 'play';", "else if (!on && state === 'pause') { SES.level(0.5); state = 'play';"),
  ("save(); SFX.win(); buzz([20, 30, 20]); toastShop(it.name, 'senin oldu!');", "save(); SFX.buy(); buzz([20, 30, 20]); toastShop(it.name, 'senin oldu!');"),
  ("else { toastShop('Yetersiz tüy', 'bölüm bitir ya da tüy al');", "else { SFX.no(); toastShop('Yetersiz tüy', 'bölüm bitir ya da tüy al');"),
  ("save(); setUI(); if (SAVE.snd) audio(); });", "save(); setUI(); SES.setSound(!!SAVE.snd); if (SAVE.snd) audio(); });\n$('musRow').addEventListener('click', () => { SAVE.mus = SAVE.mus === 0 ? 1 : 0; save(); setUI(); SES.setMusic(SAVE.mus !== 0); SFX.tap(); });\ndocument.addEventListener('pointerdown', () => audio(), {passive: true});\ndocument.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('button')) SFX.tap(); }, true);"),
  ("$('sndT').parentNode.classList.toggle('off', !SAVE.snd);", "$('sndT').parentNode.classList.toggle('off', !SAVE.snd); $('musT').textContent = SAVE.mus === 0 ? 'Kapalı' : 'Açık'; $('musT').parentNode.classList.toggle('off', SAVE.mus === 0);"),
]
ROW = '<button class="srow" id="sndRow"><span>Ses</span><span id="sndT">Açık</span></button>'
for f in (D / 'game10.js', D.parent / 'index.html', D / 'shell7.html'):
    s = f.read_text(encoding='utf-8')
    if s.count(ROW) == 1 and 'id="musRow"' not in s: s = s.replace(ROW, ROW + '\n    ' + ROW.replace('snd', 'mus').replace('Ses<', 'Müzik<'))
    if f.name != 'shell7.html':
        if B in s: s = s[:s.index(B)] + block + s[s.index(E) + len(E):]
        else:
            i = s.index('let AC = null;\nfunction audio()'); j = s.index('};\n', s.index('const SFX = {', i)) + 3; s = s[:i] + block + s[j:]
            for a, b in R:
                if s.count(a) != 1: sys.exit('%s: %d kez: %s' % (f.name, s.count(a), a[:80]))
                s = s.replace(a, b)
    f.write_text(s, encoding='utf-8'); print(f.name, 'tamam')
