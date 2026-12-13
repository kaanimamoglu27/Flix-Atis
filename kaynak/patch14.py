# v14 (1.5.7): reklam kuralı (CEO, 12.12): geçiş reklamı yalnız oyuncu "SONRAKİ" / "TEKRAR"a basınca,
# bitiş paneli açıldıktan sonra 1 sn dokunuş kilidi (yanlışlıkla basıp reklama düşmesin), çift dokunuşta
# iki reklam yok (TEKRAR'a da meşgul kilidi). Otomatik tetik yok (?bot=1 zaten reklamsız).
# ../index.html ve game10.js'i yerinde yamalar; iki kez çalıştırılırsa bir şey yapmaz.
# Sonra: cd ../app && python3 tools/build_www.py
import os
D = os.path.dirname(os.path.abspath(__file__))
OLD, NEW = '1.5.6', '1.5.7'
R = [
 ("$('next').onclick = async () => { if ($('next').dataset.busy) return; $('next').dataset.busy = 1; await maybeInterstitial();",
  "$('next').dataset.t0 = Date.now(); $('next').onclick = async () => { if ($('next').dataset.busy || (!BOT && Date.now() - (+$('next').dataset.t0 || 0) < 1000)) return; $('next').dataset.busy = 1; await maybeInterstitial();"),
 ("$('next').onclick = async () => { await maybeLoseAd(); startLevel(cur); };",
  "$('next').dataset.t0 = Date.now(); $('next').onclick = async () => { if ($('next').dataset.busy || (!BOT && Date.now() - (+$('next').dataset.t0 || 0) < 1000)) return; $('next').dataset.busy = 1; await maybeLoseAd(); delete $('next').dataset.busy; startLevel(cur); };"),
 ('Flix Atış ' + OLD + ' · FLIX TOYS', 'Flix Atış ' + NEW + ' · FLIX TOYS'),
 ('"version": "' + OLD + '"', '"version": "' + NEW + '"'),
]
for f in [os.path.join(D, '..', 'index.html'), os.path.join(D, 'game10.js')]:
    if not os.path.exists(f): continue
    s = open(f, encoding='utf-8').read(); n = 0
    for a, b in R:
        if a in s: s = s.replace(a, b); n += 1
    open(f, 'w', encoding='utf-8').write(s); print(os.path.basename(f), 'yama:', n)
