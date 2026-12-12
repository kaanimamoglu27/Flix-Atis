# v14 (1.5.9): end screen taps and the interstitial.
# 1. TEKRAR after a loss had no lock (SONRAKİ had one): a double tap counted two finished levels, so the
#    every-3rd-level interstitial came too early, and the level was started twice. Both buttons now share endGo().
# 2. While that break runs, Tekrar / Bölümler under the score card do nothing (they used to start a level that
#    was then replaced when the ad closed).
# 3. Version text 1.5.9 (Settings and the Legal/About panel).
# The 1 s touch lock before the ad itself lives in app/www/ads.js (tapGate).
# Applies to ../index.html, game10.js (JS) and shell7.html (HTML) in place; running twice changes nothing.
# Then: cd ../app && python3 tools/build_www.py
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
HTML = [('Flix Atış 1.5.6 · FLIX TOYS', 'Flix Atış 1.5.9 · FLIX TOYS'),
        ('"name": "Flix Atış", "version": "1.5.6"', '"name": "Flix Atış", "version": "1.5.9"')]
JS = [
    ("$('next').onclick = async () => { if ($('next').dataset.busy) return; $('next').dataset.busy = 1; await maybeInterstitial(); delete $('next').dataset.busy; if (WLOC(cur) < PER_WORLD - 1) playLevel(cur + 1); else openLevels(); };",
     "$('next').onclick = () => endGo(maybeInterstitial, () => { if (WLOC(cur) < PER_WORLD - 1) playLevel(cur + 1); else openLevels(); });"),
    ("$('next').onclick = async () => { await maybeLoseAd(); startLevel(cur); };",
     "$('next').onclick = () => endGo(maybeLoseAd, () => startLevel(cur));"),
    ("$('retry3').addEventListener('click', () => startLevel(cur));", "$('retry3').addEventListener('click', () => { if (!endBusy) startLevel(cur); });"),
    ("$('menu3').addEventListener('click', openLevels);", "$('menu3').addEventListener('click', () => { if (!endBusy) openLevels(); });"),
    ("// reward ad on the score card: 2x feathers",
     "// leaving the score card: one break (and at most one ad) per finished level, however often the button is tapped\n"
     "let endBusy = false;\n"
     "async function endGo(brk, go) { if (endBusy) return; endBusy = true; try { await brk(); } catch (e) { console.warn('break', e); } endBusy = false; go(); }\n"
     "// reward ad on the score card: 2x feathers"),
]
def apply(f, reps):
    p = os.path.join(D, f); s = o = open(p, encoding='utf-8').read()
    for old, new in reps:
        if new in s: continue
        if s.count(old) != 1: sys.exit('%s: expected once, found %d: %s' % (f, s.count(old), old[:70]))
        s = s.replace(old, new)
    if s != o: open(p, 'w', encoding='utf-8').write(s)
    print(f, 'patched' if s != o else 'unchanged')
apply('../index.html', HTML + JS); apply('game10.js', JS); apply('shell7.html', HTML)
