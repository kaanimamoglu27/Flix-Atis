exec((HERE / "tur_gun.py").read_text(encoding="utf-8"))
KEY='flixAtis3'; OLD={'lv':{str(i):{'s':2,'best':3,'done':1} for i in range(0,60)},'fe':900,'snd':0,'wOwn':{str(i):1 for i in range(9)},'v7':1,'own':{'klasik':1}}; IDS=['kova','tuy','bolum']; FIRST=100; BACK=150; DAYS=[]; VAL="()=>SAVE.fe"
W="n=>{P.shot=n;for(let i=1;i<=n;i++){const a=P.from.clone();const q=[];for(let k=0;k<30;k++){const v=a.clone();v.z-=k*(4+i);v.y+=Math.sin(k/29*Math.PI)*12;q.push(v);}P.path.push({n:i,p:q});}win();}"
def FIRSTDO(g): g.tap('#play',3); g.ev(W,1)
def MENU(g): time.sleep(2); g.ev("()=>openHome()")
def KART(g): g.ev("()=>startLevel(22)"); time.sleep(3); g.ev(W,3); g.p.wait_for_function("state==='end'"); time.sleep(1.6); g.tap('#shareB')
