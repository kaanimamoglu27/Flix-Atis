SV = {'lv': {str(i): {'s': 2, 'best': 3, 'done': 1} for i in range(0, 60)}, 'fe': 900, 'snd': 0, 'wOwn': {str(i): 1 for i in range(9)}, 'v7': 1, 'own': {'klasik': 1, 'sari': 1, 'ejder': 1, 'altin': 1}}
def ilk(b, l, d):
    g = P(b, l, d); print('dil', l, g.ev("()=>[document.documentElement.lang,FlixI18n.lang,localStorage.flixLegalLang]")); g.scan('01-acilis'); g.tap('#play', 3.5); g.scan('02-ilk-bolum'); g.end()
def ekranlar(b, l, d):
    g = P(b, l, d, 'flixAtis3', SV); g.scan('10-ana'); g.tap('#setB'); g.scan('11-ayar'); g.ev("()=>openHome()"); g.ev("()=>openLevels()"); g.scan('12-bolumler'); g.ev("()=>openHome()"); g.ev("()=>openHow()"); g.scan('13-nasil'); g.ev("()=>{show('dlgL',false);openHome()}")
    g.ev("()=>openShop()"); time.sleep(9); g.ev("()=>show('dlgL',false)"); n = g.ev("()=>document.querySelectorAll('#shopTabs button').length")
    for i in range(max(1, n)):
        if n: g.ev("i=>document.querySelectorAll('#shopTabs button')[i].click()", i); time.sleep(.6)
        g.scan('14-dukkan%d' % i)
    g.ev("()=>openHome()"); g.ev("()=>openDaily()"); g.scan('15-gunluk'); g.end()
def sonuc(b, l, d):
    g = P(b, l, d, 'flixAtis3', SV)
    for lv, shots in ((6, 1), (22, 3)):
        g.ev("i=>startLevel(i)", lv); time.sleep(3.5); g.scan('20-oyun%d' % lv); g.ev("n=>{P.shot=n;for(let i=1;i<=n;i++){const a=P.from.clone();const q=[];for(let k=0;k<30;k++){const v=a.clone();v.z-=k*(4+i);v.y+=Math.sin(k/29*Math.PI)*12;q.push(v);}P.path.push({n:i,p:q});}win();}", shots); g.p.wait_for_function("state==='end'"); time.sleep(1.6); g.scan('21-sonuc%d' % lv); g.tap('#shareB'); g.card('bolum%d' % lv)
    g.ev("()=>startLevel(3)"); time.sleep(2); g.ev("()=>lose()"); time.sleep(2.5); g.scan('22-kaybetti'); g.end()
STEPS = [ilk, ekranlar, sonuc]
