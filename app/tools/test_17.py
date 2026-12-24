#!/usr/bin/env python3
"""Flix Atış 1.7: score card, end screen lock, shop with and without store products. Real Chrome, real touches.
Usage (from the repo root, after app/tools/build_www.py): python3 app/tools/test_17.py [out_dir]"""
import base64, functools, http.server, json, pathlib, sys, threading, traceback
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/atis17'); OUT.mkdir(parents=True, exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d/' % srv.server_port
DEV = {'se': (320, 568), 'mid': (375, 667), 'big': (393, 852), 'max': (430, 932)}
passed, failed = 0, []
def ok(c, name):
    global passed
    if c: passed += 1; print('ok  ', name)
    else: failed.append(name); print('FAIL', name)
SKU = {'atis_feathers_500': 39.99, 'atis_feathers_1200': 79.99, 'atis_feathers_3500': 199.99, 'atis_feathers_8000': 399.99, 'atis_feathers_20000': 799.99, 'atis_starter': 119.99, 'atis_noads': 119.99}
def mock(platform='ios', products=None, share='ok'):
    """The phone's side only: the game's own ads.js, native-bridge.js, flix-share.js and flix-review.js run unchanged."""
    return """(()=>{const PR=%s,ST={files:[],shares:[],review:0};window.__ST=ST;const L=()=>({remove(){}});
      const LS={};ST.inter=0;ST.gate=0;const AD=new Proxy({addListener:(n,f)=>{(LS[n]=LS[n]||[]).push(f);return Promise.resolve({remove(){}});},
        showInterstitial:async()=>{ST.inter++;ST.gate=!!document.getElementById('flixAdGate');setTimeout(()=>(LS.interstitialAdDismissed||[]).forEach(f=>f()),300);},
        requestConsentInfo:async()=>({status:'NOT_REQUIRED',canRequestAds:true}),trackingAuthorizationStatus:async()=>({status:'denied'})},{get:(t,k)=>k==='then'?undefined:t[k]||(async()=>({}))});
      window.Capacitor={isNativePlatform:()=>true,getPlatform:()=>'%s',Plugins:{AdMob:AD,
        Filesystem:{writeFile:async o=>{ST.files.push({path:o.path,dir:o.directory,data:o.data});return {uri:'file:///cache/'+o.path};}},
        Share:{share:async o=>{ST.shares.push(o);const m='%s';if(m==='cancel')throw new Error('Share canceled');if(m==='fail')throw new Error('No activity');return {};}},
        InAppReview:{requestReview:async()=>{ST.review++;}},Haptics:{impact:async()=>{}},StatusBar:{hide:async()=>{}}}};
      const fmt=n=>'₺'+n.toFixed(2).replace('.',',');const ch={approved(){return ch},pending(){return ch},verified(){return ch},productUpdated(f){ST.upd=f;return ch},receiptUpdated(){return ch}};
      window.CdvPurchase={ProductType:{CONSUMABLE:'c',NON_CONSUMABLE:'n'},Platform:{APPLE_APPSTORE:'a',GOOGLE_PLAY:'g'},store:{register(){},when:()=>ch,error(){},initialize(){setTimeout(()=>ST.upd&&ST.upd(),300);},localReceipts:[],restorePurchases:async()=>undefined,
        get:id=>PR[id]?{pricing:{price:fmt(PR[id]),priceMicros:Math.round(PR[id]*1e6)},getOffer:()=>({order:async()=>({code:1})})}:undefined}};
      addEventListener('load',()=>document.dispatchEvent(new Event('deviceready')));})();""" % (json.dumps(products or {}), platform, share)
class Game:
    def __init__(s, b, dev='big', native=None, save=None, url='app/www/index.html'):
        w, h = DEV[dev]; s.ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if dev == 'se' else 1.5, has_touch=True, is_mobile=True, locale='tr-TR', accept_downloads=True, user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/130 Mobile' if native and "'android'" in native else None)
        s.page = s.ctx.new_page(); s.errs = []; s.page.on('pageerror', lambda e: s.errs.append(str(e)[:300]))
        if native: s.page.add_init_script(native)
        if save: s.page.add_init_script("if(!localStorage.flixAtis3)localStorage.flixAtis3=%s" % json.dumps(json.dumps(save)))
        s.page.goto(BASE + url); s.cdp = s.ctx.new_cdp_session(s.page); s.w(3200)
    def w(s, ms): s.page.wait_for_timeout(ms)
    def ev(s, js, *a): return s.page.evaluate(js, *a)
    def shot(s, n): s.page.screenshot(path=str(OUT / (n + '.png')))
    def touch(s, t, x=None, y=None): s.cdp.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if x is None else [{'x': x, 'y': y, 'id': 1}]})
    def tap(s, sel):
        r = s.ev("q=>{const e=document.querySelector(q);if(!e||e.hidden)return null;const b=e.getBoundingClientRect(),x=b.x+b.width/2,y=b.y+b.height/2,t=document.elementFromPoint(x,y);return {x,y,hit:!!t&&(e===t||e.contains(t))};}", sel)
        if not r or not r['hit']: raise AssertionError('cannot tap ' + sel + ' ' + str(r))
        s.touch('touchStart', r['x'], r['y']); s.w(40); s.touch('touchEnd'); s.w(60)
    def play(s, i=None, miss=0):
        """Plays the hole with real drags; the aim comes from the game's own solver (miss = first shots spoiled)."""
        if i is not None: s.ev("i=>startLevel(i)", i)
        for k in range(9):
            for _ in range(400):
                st = s.ev("()=>[state,P.phase]")
                if st[0] == 'end' or (st[0] == 'play' and st[1] == 'aim'): break
                s.w(100)
            if st[0] == 'end': break
            a = s.ev("()=>{P.intro=0;const b=solveShot(P.from),f=Math.min(230,VH()*0.3);let d=b.ang-P.yaw;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;return {dx:d/0.0065,dy:16+b.pow*(f-16),open:b.open};}")
            dy = max(30, a['dy'] * 0.62) if k < miss else a['dy']; vw, vh = s.page.viewport_size['width'], s.page.viewport_size['height']; x0, y0 = vw / 2, vh * 0.5; left = a['dx']
            while abs(left) > vw * 0.4:   # turn in several slides, as a player does
                d = max(-vw * 0.4, min(vw * 0.4, left)); s.touch('touchStart', x0, y0); s.touch('touchMove', x0 + d / 2, y0); s.touch('touchMove', x0 + d, y0); s.touch('touchEnd'); left -= d
            s.touch('touchStart', x0, y0)
            for q in (0.3, 0.6, 0.9, 1): s.touch('touchMove', x0 + left * q, y0 + dy * q); s.w(30)
            s.touch('touchEnd')
            if a['open'] >= 0 and k >= miss: s.touch('touchStart', vw / 2, vh * 0.35); s.w(4000); s.touch('touchEnd')
            s.w(300)
        s.w(700); return s.ev("()=>({phase:P.phase,shot:P.shot,par:LV.par,pen:P.pen,path:P.path.map(f=>[f.n,f.p.length,!!f.out])})")
    def close(s, name): ok(not s.errs, name + ': no page errors ' + str(s.errs[:2])); s.ctx.close()
FIT = """()=>{const bad=[],vis=e=>e.offsetParent&&!e.hidden,B=e=>e.getBoundingClientRect(),hit=(a,b)=>a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1;
  const sh=document.getElementById('shareB'),ids=['endAd','next','retry3','menu3'].map(i=>document.getElementById(i)).filter(vis);const s=B(sh);
  if(s.left<0||s.right>innerWidth||s.top<0)bad.push('share off screen');if(sh.scrollWidth>sh.clientWidth+1)bad.push('share text cut');
  for(const e of ids)if(hit(s,B(e)))bad.push('share over '+e.id);if(hit(s,B(document.querySelector('#endL .cur'))))bad.push('share over tuy');if(hit(s,B(document.querySelector('#end .card'))))bad.push('share over card');
  const ad=document.getElementById('endAd');if(vis(ad)&&B(ad).top-s.bottom<100)bad.push('share near ad');for(const e of ids)if(e.id!=='endAd'&&hit(B(e),B(document.querySelector('#end .card'))))bad.push(e.id+' over card');return bad;}"""
OPEN = {'lv': {str(i): {'s': 2, 'best': 3, 'done': 1} for i in range(0, 170)}, 'fe': 900, 'snd': 0, 'wOwn': {str(i): 1 for i in range(9)}, 'v7': 1, 'own': {'klasik': 1, 'sari': 1, 'ejder': 1, 'altin': 1, 'neon': 1, 'gokkusagi': 1}}

def t_first(b):
    for dn in ('se', 'max'):
        g = Game(b, dn); g.shot('acilis-' + dn); g.tap('#play'); g.w(3500); g.shot('ilk-bolum-' + dn)
        ok(g.ev("()=>state==='play'&&!document.getElementById('hint').hidden&&document.getElementById('hint').innerText.includes('Aşağı çek')"), dn + ': one tap from the start to a hole that says what to do')
        if dn == 'max':
            r = g.play(); ok(r['phase'] == 'won', 'a new player\'s first hole can be finished with touches ' + str(r)); g.shot('sonuc-ilk')
        g.close('first ' + dn)
def t_end(b):
    for dn, lv, skin, trail, miss in [('se', 0, 'klasik', 'sari', 0), ('mid', 22, 'altin', 'sari', 1), ('big', 6, 'neon', 'gokkusagi', 0), ('max', 164, 'ejder', 'ates', 1), ('big', 85, 'klasik', 'sari', 2)]:
        g = Game(b, dn, mock(products=SKU), {**OPEN, 'skin': skin, 'trail': trail}); r = g.play(lv, miss); name = '%s-%d' % (dn, lv)
        if r['phase'] != 'won': ok(False, name + ' was not finished ' + str(r)); g.close(name); continue
        g.w(900); g.shot('sonuc-' + name); bad = g.ev(FIT); ok(not bad, name + ': end screen fits, share button clear of ads and cards %s' % bad)
        ok(len(r['path']) >= 1 and all(p[1] >= 2 for p in r['path']), name + ': every shot has its flight ' + str(r['path']))
        g.tap('#shareB'); g.w(3500); st = g.ev("()=>({f:__ST.files.map(f=>[f.path,f.dir,f.data.length]),s:__ST.shares})")
        ok(len(st['f']) == 1 and st['f'][0][:2] == ['flix-atis.png', 'CACHE'] and len(st['s']) == 1 and st['s'][0]['files'] == ['file:///cache/flix-atis.png'], name + ': picture goes to the share sheet ' + str(st)[:200])
        ok(st['s'] and st['s'][0]['text'].endswith('https://www.flixgamestudios.com/indir/atis/') and ('tek' if r['shot'] == 1 else str(r['shot'])) + ' atışta' in st['s'][0]['text'], name + ': text says the real shots: ' + (st['s'][0]['text'] if st['s'] else '-'))
        if st['f']: (OUT / ('kart-%s.png' % name)).write_bytes(base64.b64decode(g.ev("()=>__ST.files[0].data")))
        ok(g.ev("()=>state==='end'&&!document.getElementById('shareB').disabled&&document.querySelector('#shareB span').textContent==='Arkadaşına meydan oku'"), name + ': button comes back'); g.shot('sonra-' + name); g.close(name)
def t_modes(b):
    for m, want in (('cancel', ''), ('fail', 'Paylaşılamadı')):
        g = Game(b, 'big', mock(products=SKU, share=m), OPEN); g.play(0); g.w(800); g.ev("()=>{document.getElementById('shopToast').innerHTML='';}"); g.tap('#shareB'); g.w(3000)
        t = g.ev("()=>document.getElementById('shopToast').innerText"); ok((want in t) if want else not t, 'share %s: message "%s"' % (m, t.replace('\n', ' '))); g.close(m)
    g = Game(b, 'big', save=OPEN, url='index.html'); g.play(0); g.w(800)
    g.ev("()=>{navigator.canShare=undefined}")
    with g.page.expect_download(timeout=20000) as d: g.tap('#shareB')
    ok(d.value.suggested_filename == 'flix-atis.png', 'web without a share window: the card is downloaded'); g.close('web')
def t_lock(b):
    g = Game(b, 'big', mock(products=SKU), {**OPEN, 'adN': 2}); g.w(3000); g.ev("()=>startLevel(0)"); g.w(500)
    r = g.ev("""()=>new Promise(res=>{P.shot=2;P.path.push({n:1,p:[P.from.clone(),P.from.clone()]});win();const t=setInterval(()=>{if(state==='end'){clearInterval(t);const n=document.getElementById('next');n.click();
      setTimeout(()=>{const a=[__ST.inter,state,!!document.getElementById('flixAdGate')];setTimeout(()=>{n.click();n.click();n.click();setTimeout(()=>{a.push(!!document.getElementById('flixAdGate'),__ST.inter);setTimeout(()=>res(a.concat([__ST.inter,__ST.gate,cur,state])),3500);},300);},1100);},200);}},20);})""")
    ok(r[:3] == [0, 'end', False], 'SONRAKİ ignores taps in the first second %s' % r); ok(r[3:5] == [True, 0], 'after the tap: 1 s cover first, no ad yet %s' % r)
    ok(r[5:] == [1, True, 1, 'play'], 'three fast taps: one ad, opened under the cover, one level step %s' % r)
    g.ev("()=>{lose();}"); g.w(2500); ok(g.ev("()=>document.getElementById('shareB').hidden"), 'no share button after a lost hole'); g.shot('kaybetti'); g.close('lock')
def t_shop(b):
    for plat, prod, name in (('ios', SKU, 'ios'), ('android', {}, 'android-urunsuz')):
        for dn in ('se', 'max'):
            g = Game(b, dn, mock(plat, prod), {**OPEN, 'fe': 120}); g.w(500); g.tap('#homeL .feBtn'); g.w(700)
            if not prod: g.shot('dukkan-%s-%s-ilk' % (name, dn)); ok('yükleniyor' in g.ev("()=>shopGrid.innerText"), '%s %s: says that prices are loading' % (name, dn)); g.w(8500)
            t = g.ev("()=>shopGrid.innerText"); g.shot('dukkan-%s-%s' % (name, dn)); g.ev("()=>{shopGrid.scrollTop=9999}"); g.w(200); g.shot('dukkan-%s-%s-alt' % (name, dn))
            if prod: ok(all(x in t for x in ('₺39,99', '₺799,99', '%20 FAZLA', '%40 FAZLA', '%60 FAZLA', '%100 FAZLA', 'abonelik yok', 'App Store', 'geri yükle')) and 'POPÜLER' not in t, '%s %s: store prices, labels from the prices' % (name, dn))
            else: ok('₺' not in t and 'satışta değil' in t and 'App Store' not in t and 'Reklam izle' in t, '%s %s: no price, no empty product, says how to earn feathers' % (name, dn))
            g.tap('#shopRest'); g.w(500); ok('Geri yüklenecek bir şey yok' in g.ev("()=>shopToast.innerText"), name + ': restore answers truthfully')
            g.ev("()=>openHome()"); g.tap('#setB'); g.w(500); g.shot('ayarlar-%s-%s' % (name, dn)); g.close('shop %s %s' % (name, dn))
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for t in (t_shop, t_lock, t_end, t_modes, t_first):
        try: t(b)
        except Exception as e: failed.append(t.__name__ + ' crashed: ' + str(e)[:300]); traceback.print_exc(file=sys.stdout)
    b.close()
print('%d passed, %d failed' % (passed, len(failed))); [print(' -', f) for f in failed]; sys.exit(bool(failed))
