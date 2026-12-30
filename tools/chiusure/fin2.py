from PIL import Image
from playwright.sync_api import sync_playwright
import random,math
random.seed(4)
F='/home/claude/fiori/';M='info@allyoucan.wedding';S='allyoucan.wedding'
css='''@font-face{font-family:D;src:url(/home/claude/post/Playfair.ttf)}@font-face{font-family:F;src:url(/home/claude/post/Figtree.ttf)}@font-face{font-family:DI;src:url(fonts/PlayI.ttf)}
@font-face{font-family:H;src:url(fonts/Caveat.ttf)}@font-face{font-family:A;src:url(fonts/Anton.ttf)}@font-face{font-family:C;src:url(fonts/Courier.ttf)}@font-face{font-family:C;font-weight:700;src:url(fonts/CourierB.ttf)}@font-face{font-family:B;src:url(fonts/Abril.ttf)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:F}
.a{position:absolute}.ph{background-size:cover;background-position:center}svg{position:absolute;left:0;top:0}'''
def a(st,t=''):return f'<div class=a style="{st}">{t}</div>'
def foot(c,n,st=''):return a(f'left:80px;bottom:56px;font-size:28px;letter-spacing:.05em;color:{c};{st}',S)+a(f'right:80px;bottom:56px;font-size:28px;color:{c};{st}',n)
def bg(c):return a(f'inset:0;background:{c}')
def svg(x):return f'<svg width=1080 height=1350>{x}</svg>'
R={}
# 35 sveglia
R['35']=('2027-01/post35_v3_slide3','3 / 3',lambda n:bg('#E9B44C')+a('left:90px;right:90px;top:150px;height:430px;border-radius:60px;background:#2A1F26;box-shadow:0 26px 0 #C9912B')+a('left:0;right:0;top:185px;text-align:center;font-family:A;font-size:270px;line-height:1.3;color:#FFD98A;letter-spacing:.03em','08:59')+a('left:90px;right:90px;top:690px;font-family:B;font-size:112px;line-height:1.04;color:#2A1F26','Dieci minuti li trovate?')+a('left:90px;right:120px;top:965px;font-size:44px;line-height:1.32;color:#2A1F26',f'Diteci dove e quando vi sposate: al pacchetto pensiamo insieme.<br><b>{M}</b>')+foot('#2A1F26',n))
# 36 quaderno
def q(n):
  L=''.join(f'<line x1=0 x2=1080 y1={y} y2={y} stroke="#B9CBE0" stroke-width=3 />' for y in range(230,1350,96))
  it=[('Zia Pina e zio Aldo','✓'),('I cugini di Torino','✓'),('Il collega di papà','?'),('Quello del calcetto','forse')]
  h=''.join(a(f'left:200px;top:{334+i*96-74}px;font-family:H;font-size:76px;line-height:1;color:#23407A',f'{x} <span style="color:#C4473A">{y}</span>') for i,(x,y) in enumerate(it))
  return bg('#FDFBF3')+svg(L+'<line x1=160 x2=160 y1=0 y2=1350 stroke="#E39A94" stroke-width=4 />')+a('left:200px;top:98px;font-family:H;font-weight:700;font-size:104px;line-height:1;color:#23407A;text-decoration:underline;text-decoration-thickness:5px;text-underline-offset:10px','Gli invitati')+h+a('left:190px;right:60px;top:716px;font-family:H;font-weight:700;font-size:128px;line-height:.96;color:#C4473A;transform:rotate(-3deg)','E noi? Metteteci in lista!')+a('left:200px;right:80px;top:1035px;font-size:40px;line-height:1.35;color:#2b2b2b',f'Il Wedding Website per le conferme lo creiamo noi. Volete vedere un esempio?<br><b>{M}</b>')+foot('#2b2b2b',n,'margin-left:120px')
R['36']=('2027-01/post36_v3_slide4','4 / 4',q)
# 46 griglia voto
def fi(n):
  ids=[104,107,156,297,206,133,4,18,331];h=''
  for i,x in enumerate(ids):
    X=80+i%3*314;Y=330+i//3*254
    h+=a(f'left:{X}px;top:{Y}px;width:292px;height:232px;border-radius:18px;background:url({F}c{x}.jpg) 50% {100 if x==297 else 62}%/cover')+a(f'left:{X+14}px;top:{Y+14}px;width:62px;height:62px;border-radius:50%;background:#fff;color:#4F6047;font-weight:700;font-size:36px;line-height:62px;text-align:center',i+1)
  return bg('#DCE5D3')+a('left:80px;right:80px;top:80px;font-family:DI;font-size:116px;line-height:1;color:#3F5138','Votate il vostro')+a('left:80px;top:226px;font-size:42px;color:#3F5138','Scrivete il numero nei commenti, da 1 a 9.')+h+a('left:80px;right:80px;top:1130px;font-size:42px;line-height:1.35;color:#3F5138',f'Bouquet, arco, altare, torta: ai fiori pensiamo noi.<br><b>{M}</b>')+foot('#3F5138',n)
R['46']=('2027-01/post46_v2_slide10','10 / 10',fi)
# 41 pioggia
def pi(n):
  r=''
  for _ in range(120):
    x,y=random.randint(0,1080),random.randint(0,1350)
    if (270<y<800 and 200<x<880) or (y>770 and 130<x<960) or y>1230:continue
    r+=f'<line x1={x} y1={y} x2={x-12} y2={y+46} stroke="#fff" stroke-opacity=.28 stroke-width=4 stroke-linecap=round />'
  u='<path d="M210 470 A330 300 0 0 1 870 470 Q815 415 760 470 Q705 415 650 470 Q595 415 540 470 Q485 415 430 470 Q375 415 320 470 Q265 415 210 470Z" fill="#F3C742"/><path d="M540 170V150" stroke="#F3C742" stroke-width=14 stroke-linecap=round /><path d="M540 455V690a46 46 0 0 1-92 0" fill=none stroke="#fff" stroke-width=14 stroke-linecap=round />'
  return bg('#3E6480')+svg(r+u)+a('left:0;right:0;top:810px;text-align:center;font-family:D;font-weight:600;font-size:112px;line-height:1.02;color:#fff','L’ombrello<br>lo portiamo noi')+a('left:0;right:0;top:1075px;text-align:center;font-size:42px;line-height:1.4;color:#fff',f'Al piano B pensiamo insieme, per tempo.<br><b style="color:#F3C742">{M}</b>')+foot('#fff',n)
R['41']=('2027-01/post41_v3_slide4','4 / 4',pi)
# 43 arbitro
R['43']=('2027-01/post43_v3_slide4','4 / 4',lambda n:a('left:0;top:0;width:540px;height:1350px;background:#E8643C')+a('left:540px;top:0;width:540px;height:1350px;background:#1F6F78')+a('left:60px;top:130px;width:400px;padding:44px 0 52px;background:#fff;border-radius:50px 50px 50px 0;text-align:center;font-family:A;font-size:120px;line-height:1.1;color:#E8643C','BAND!')+a('right:60px;top:330px;width:400px;padding:44px 0 52px;background:#fff;border-radius:50px 50px 0 50px;text-align:center;font-family:A;font-size:120px;line-height:1.1;color:#1F6F78','DJ!')+a('left:60px;top:560px;width:400px;padding:34px 0 40px;background:#fff;border-radius:50px 50px 50px 0;text-align:center;font-family:A;font-size:84px;line-height:1.1;color:#E8643C','BAND, HO DETTO')+a('left:0;right:0;top:850px;text-align:center;font-family:A;font-size:112px;line-height:1.3;white-space:nowrap;color:#fff','VI SERVE UN ARBITRO?')+a('left:140px;right:140px;top:1040px;background:#FFF3DC;border-radius:24px;padding:28px;text-align:center;font-size:40px;line-height:1.35;color:#2A1F26',f'Raccontateci le vostre due versioni.<br><b>{M}</b>')+foot('#fff',n))
# 37 pista
def ps(n):
  c=['#FF4F8B','#FFC93C','#6C4AB6','#2EC4B6'];t=''
  for r in range(4):
    for k in range(8):t+=f'<rect x={k*135} y={810+r*135} width=135 height=135 fill="{c[(r*3+k*5+(r*k)%3)%4]}" />'
  b='<line x1=540 y1=0 x2=540 y2=90 stroke="#fff" stroke-width=5 /><circle cx=540 cy=220 r=130 fill="#D9D3EC"/>'+''.join(f'<ellipse cx=540 cy=220 rx={x} ry=130 fill=none stroke="#8E84B5" stroke-width=4 />' for x in(30,75,110))+''.join(f'<line x1={540-math.sqrt(130**2-d*d):.0f} x2={540+math.sqrt(130**2-d*d):.0f} y1={220+d} y2={220+d} stroke="#8E84B5" stroke-width=4 />' for d in range(-90,91,45))
  return bg('#23153C')+svg(t+b)+a('left:60px;right:60px;top:405px;text-align:center;font-family:A;font-size:156px;line-height:1.16;color:#fff','CHI CHIUDE<br><span style="color:#FFC93C">LA PISTA?</span>')+a('left:110px;right:110px;top:900px;background:#23153C;border-radius:28px;padding:44px 50px;text-align:center;font-size:44px;line-height:1.35;color:#fff',f'Taggatelo qui sotto. A farlo ballare ci pensiamo noi.<br><b style="color:#FFC93C">{M}</b>')+a('left:0;right:0;bottom:0;height:135px;background:#23153C')+foot('#fff',n)
R['37']=('2027-01/post37_v3_slide3','3 / 3',ps)
# 44 mail
ln='border-bottom:2px solid #E3E3EA;padding:26px 50px;font-size:38px;color:#777'
R['44']=('2027-01/post44_v5_slide4','4 / 4',lambda n:bg('linear-gradient(160deg,#F7B7A3,#EA8C93)')+a('left:80px;right:80px;top:90px;font-family:D;font-weight:600;font-size:100px;line-height:1.03;color:#4A1F33','Ve l’abbiamo già scritta')+a('left:80px;right:80px;top:350px;height:800px;background:#fff;border-radius:30px;box-shadow:0 30px 70px rgba(90,30,50,.28);overflow:hidden',f'<div style="background:#4A1F33;color:#fff;font-size:34px;padding:24px 50px">Nuovo messaggio</div><div style="{ln}">A: <b style="color:#4A1F33">{M}</b></div><div style="{ln}">Oggetto: <b style="color:#4A1F33">Ci sposiamo!</b></div><div style="padding:36px 50px;font-size:44px;line-height:1.62;color:#222">Ciao,<br>vorremmo sposarci a ________<br>nel mese di ________.<br>Ci date una mano?</div><div style="position:absolute;right:50px;bottom:40px;background:#EA8C93;color:#fff;font-weight:700;font-size:38px;padding:20px 54px;border-radius:50px">Invia</div>')+foot('#4A1F33',n))
# 42 mazzetta
def co(n):
  P=[('Salvia','#9CAF88'),('Pesca','#F4B393'),('Glicine','#B8A1D0'),('Borgogna','#7B2239'),('Burro','#F5DF9E')];h=''
  for i,(x,c) in enumerate(P):h+=f'<div class=a style="left:430px;top:130px;width:220px;height:640px;background:#fff;border-radius:16px;box-shadow:0 8px 26px rgba(0,0,0,.2);transform-origin:50% 118%;transform:rotate({(i-2)*17}deg)"><div style="font-weight:600;font-size:34px;line-height:84px;text-align:center;color:#333">{x}</div><div style="height:556px;border-radius:0 0 16px 16px;background:{c}"></div></div>'
  return bg('#F1EFEA')+h+a('left:0;right:0;top:825px;height:525px;background:#F1EFEA')+a('left:0;right:0;top:850px;text-align:center;font-family:B;font-size:116px;line-height:1;color:#7B2239','E la vostra tinta?')+a('left:100px;right:100px;top:1010px;text-align:center;font-size:42px;line-height:1.38;color:#444',f'Diteci un colore, anche a parole vostre: bouquet e addobbi partono da lì.<br><b style="color:#7B2239">{M}</b>')+foot('#444',n)
R['42']=('2027-01/post42_v3_slide4','4 / 4',co)
# 39 pentagramma
def pe(n):
  s='';
  for b in(190,480):
    s+=''.join(f'<line x1=80 x2=1000 y1={b+k*26} y2={b+k*26} stroke="#2B2B2B" stroke-width=3 />' for k in range(5))
    for i,k in enumerate([4,2,3,1,0,2,1] if b==190 else [1,3,2,4,3]):
      x=190+i*120;y=b+k*26-13;s+=f'<ellipse cx={x} cy={y} rx=19 ry=14 fill="#2B2B2B" transform="rotate(-20 {x} {y})"/><line x1={x+17} x2={x+17} y1={y-4} y2={y-92} stroke="#2B2B2B" stroke-width=5 />'
  return bg('#F3E6CB')+svg(s)+a('left:120px;top:312px;font-family:H;font-size:70px;color:#9A3324','Era un mar-te-dì di piog-gia')+a('left:120px;top:602px;font-family:H;font-size:70px;color:#9A3324','e tu sei ar-ri-va-ta … … …')+a('left:80px;right:80px;top:770px;font-family:DI;font-size:128px;line-height:1;color:#2B2B2B','La prossima strofa è vostra')+a('left:80px;right:80px;top:1070px;font-size:42px;line-height:1.38;color:#2B2B2B',f'Mandateci le prime parole, anche alla rinfusa.<br><b style="color:#9A3324">{M}</b>')+foot('#2B2B2B',n)
R['39']=('2027-01/post39_v3_slide4','4 / 4',pe)
# 53 drone
def dr(n):
  w='#fff';c=''
  for x,y,dx,dy in((70,70,1,1),(1010,70,-1,1),(70,1280,1,-1),(1010,1280,-1,-1)):c+=f'<path d="M{x+dx*110} {y}H{x}V{y+dy*110}" fill=none stroke="{w}" stroke-width=7 />'
  c+=f'<circle cx=540 cy=465 r=46 fill=none stroke="{w}" stroke-width=5 /><path d="M540 385v50M540 495v50M460 465h50M570 465h50" stroke="{w}" stroke-width=5 />'
  return a(f'inset:0;background:url({F}feb/293.jpg) 50% 50%/auto 1750px')+a('inset:0;background:linear-gradient(0deg,rgba(6,40,24,.92) 0,rgba(6,40,24,.72) 42%,rgba(6,40,24,0) 62%)')+svg(c)+a('left:120px;top:104px;font-family:C;font-weight:700;font-size:38px;color:#fff;text-shadow:0 2px 8px #000','<span style="color:#FF4B3E">●</span> REC')+a('right:120px;top:104px;font-family:C;font-weight:700;font-size:38px;color:#fff;text-shadow:0 2px 8px #000','ALT 40 m')+a('left:120px;right:110px;top:800px;font-family:F;font-weight:800;font-size:122px;line-height:.98;letter-spacing:-.03em;color:#fff','Sorridete, quassù!')+a('left:120px;right:110px;top:1065px;font-family:C;font-size:38px;line-height:1.35;color:#fff',f'Voi vi fareste fotografare dal drone?<br><b style="color:#B7F26B">{M}</b>')+a('left:120px;bottom:92px;font-family:C;font-size:28px;color:#fff',S)+a('right:120px;bottom:92px;font-family:C;font-size:28px;color:#fff',n)
R['53']=('2027-02/post53_v2_slide6','6 / 6',dr)
# 38 fila
def fl(n):
  h='';lab=['Prima fila: canto tutto','Seconda: solo il ritornello','Terza: muovo le labbra','In fondo: batto le mani']
  for i,x in enumerate(lab):h+=a(f'left:{80+i*36}px;right:{80+i*36}px;top:{545+i*112}px;height:92px;border-radius:46px;background:{["#FFD23F","#FF9F45","#FF7A5C","#F6C6B8"][i]};color:#5A0F16;font-weight:700;font-size:40px;line-height:92px;text-align:center',x)
  return bg('#B3202C')+a('left:80px;right:60px;top:100px;font-family:B;font-size:138px;line-height:1.02;color:#FFF1E0','E voi, in che fila cantate?')+h+a('left:80px;right:80px;top:1045px;text-align:center;font-size:42px;line-height:1.4;color:#FFF1E0',f'Il coro, la band, le voci: li scegliamo insieme.<br><b style="color:#FFD23F">{M}</b>')+foot('#FFF1E0',n)
R['38']=('2027-01/post38_v5_slide4','4 / 4',fl)
# 40 scaletta
def sc(n):
  L=['prese di corrente','strumenti accordati','fiori al loro posto','fornitori avvisati'];h=''.join(f'<div style="margin-bottom:22px">[<b style="color:#7CE38B">x</b>] {x}</div>' for x in L)
  return bg('#141414')+a('left:80px;top:100px;transform:rotate(-2deg);background:#F2F0E6;color:#141414;font-family:C;font-weight:700;font-size:44px;padding:16px 34px','SCALETTA DI OGGI')+a('left:80px;top:260px;font-family:C;font-size:54px;line-height:1.2;color:#EDEDED',h+'<div style="color:#FFE066">[ ] sposi: godersela</div>')+a('left:80px;right:80px;top:760px;font-family:C;font-weight:700;font-size:92px;line-height:1.02;letter-spacing:-.05em;color:#FFE066','L’ultima casella è vostra')+a('left:80px;right:80px;top:1065px;font-family:C;font-size:38px;line-height:1.45;color:#EDEDED',f'Alle altre pensiamo noi.<br><b>{M}</b>')+foot('#EDEDED',n,'font-family:C')
R['40']=('2027-01/post40_v4_slide3','3 / 3',sc)
# 54 pellicola
def pl(n):
  h=a('left:90px;top:0;width:400px;height:1350px;background:#111')
  for y in range(14,1350,58):h+=a(f'left:104px;top:{y}px;width:26px;height:34px;border-radius:6px;background:#fff')+a(f'left:450px;top:{y}px;width:26px;height:34px;border-radius:6px;background:#fff')
  for i,x in enumerate((57,55,53)):h+=a(f'left:146px;top:{-60+i*375}px;width:288px;height:355px;background:url({F}d{x}.jpg) center/cover')
  h+=a('left:146px;top:1065px;width:288px;height:355px;background:#fff')+a('left:146px;top:1130px;width:288px;text-align:center;font-family:H;font-weight:700;font-size:92px;line-height:.9;color:#111','voi?')
  return bg('#fff')+h+a('left:560px;right:50px;top:250px;font-family:D;font-weight:600;font-size:98px;line-height:1.04;color:#111','C’è un posto libero nel rullino')+a('left:560px;right:60px;top:845px;font-size:38px;line-height:1.4;color:#333',f'In posa o al volo: voi in quali vi riconoscete?')+a('left:560px;top:1060px;font-weight:700;font-size:38px;color:#111',M)+a('left:560px;bottom:56px;font-size:28px;color:#111',S)+a('right:60px;bottom:56px;font-size:28px;color:#111',n)
R['54']=('2027-02/post54_v2_slide6','6 / 6',pl)
# 55 arco verde
def al(n):
  lf=''
  for s in(0,1):
    for i in range(9):
      y=1180-i*118;x=70 if not s else 1010;d=1 if s==0 else -1
      lf+=f'<path d="M{x} {y} q{d*70} -10 {d*92} -78 q{-d*76} 4 {-d*92} 78Z" fill="#7FA06B" opacity="{.9-.05*i:.2f}"/><path d="M{x} {y-40} q{-d*50} -20 {-d*62} -78 q{d*56} 14 {d*62} 78Z" fill="#A9C08F" opacity=.8 />'
    lf+=f'<path d="M{70 if not s else 1010} 1240V120" stroke="#A9C08F" stroke-width=4 />'
  return bg('#1F3B2C')+svg(lf)+a(f'left:290px;top:90px;width:500px;height:600px;border-radius:250px 250px 0 0;background:url({F}d153.jpg) 50% 30%/cover;outline:3px solid #E8DDB5;outline-offset:16px')+a('left:150px;right:150px;top:755px;text-align:center;font-family:DI;font-size:118px;line-height:1;color:#F3EBCF','Portateci nel vostro verde')+a('left:180px;right:180px;top:1020px;text-align:center;font-size:40px;line-height:1.4;color:#F3EBCF',f'Parco, giardino o bosco:<br>dove andreste?<br><b style="color:#C9DDA8">{M}</b>')+foot('#F3EBCF',n)
R['55']=('2027-02/post55_v2_slide6','6 / 6',al)
# 56 cartolina
def ca(n):
  st=''.join(f'<path d="M640 {y}q20 -16 40 0t40 0t40 0t40 0" fill=none stroke="#2F5D8A" stroke-width=5 opacity=.75 />' for y in(405,430,455,480))+'<circle cx=700 cy=440 r=78 fill=none stroke="#2F5D8A" stroke-width=5 opacity=.75 />'
  return bg('#2E86AB')+a('left:60px;right:60px;top:110px;height:1090px;background:#FFFAEE;box-shadow:0 26px 60px rgba(0,30,50,.4);transform:rotate(-1.6deg)')+a(f'right:120px;top:175px;width:230px;height:280px;border:14px solid #fff;outline:4px dashed #C9BFA5;background:url({F}d13.jpg) 50% 100%/150%')+svg(st)+a('left:120px;top:180px;font-family:B;font-size:112px;line-height:1;color:#D1495B','Saluti<br>da…')+a('left:120px;top:440px;font-family:H;font-size:62px;line-height:1.1;color:#2F5D8A','(il posto lo<br>scegliete voi)')+a('left:120px;right:120px;top:620px;font-family:H;font-weight:600;font-size:80px;line-height:1.08;color:#333','Lago, laguna o Roma di sera? Quale sfondo scegliereste?')+a('left:120px;right:120px;top:880px;font-family:H;font-size:64px;line-height:1.1;color:#2F5D8A','Wish you were here. Which view would you choose?')+a('left:120px;right:120px;top:1065px;border-top:3px solid #C9BFA5;padding-top:22px;font-weight:700;font-size:40px;color:#D1495B',M)+foot('#fff',n)
R['56']=('2027-02/post56_v2_slide6','6 / 6',ca)
def au(n):
  sg=[('IN CHIESA',150,'#1F5FA8',1),('IN COMUNE',290,'#2E8B57',0),('AL MARE',430,'#1F5FA8',1),('IN GIARDINO',570,'#8A4B2A',0)];h='<rect x=524 y=110 width=32 height=640 fill="#8C9A96"/>'
  for t,y,c,d in sg:
    p=f'M470 {y}H850L910 {y+52}L850 {y+104}H470Z' if d else f'M610 {y}H230L170 {y+52}L230 {y+104}H610Z'
    h+=f'<path d="{p}" fill="{c}" stroke="#fff" stroke-width=7 /><text x={675 if d else 405} y={y+72} text-anchor=middle font-family=A font-size=56 fill="#fff" letter-spacing=2>{t}</text>'
  return bg('#BFE3D6')+svg('<rect x=0 y=745 width=1080 height=605 fill="#3B4247"/>'+''.join(f'<rect x={x} y=772 width=120 height=12 fill="#F4F1E8"/>' for x in range(-20,1080,190))+h)+a('left:80px;right:80px;top:830px;font-family:B;font-size:100px;line-height:1.1;white-space:nowrap;color:#FFF7E3','Voi dove svoltate?')+a('left:80px;right:80px;top:1000px;font-size:44px;line-height:1.38;color:#FFF7E3',f'Diteci la strada: dai preparativi alla festa, veniamo con voi.<br><b style="color:#BFE3D6">{M}</b>')+foot('#FFF7E3',n)
R['33']=('2027-01/post33_v4_slide6','6 / 6',au)
def be(n):
  st=''.join(f'<circle cx={random.randint(20,1060)} cy={random.randint(20,1200)} r={random.choice([2,3,4])} fill="#FFE9A8" opacity=.8 />' for _ in range(90))
  return bg('linear-gradient(180deg,#101B45,#2B3A7A)')+svg(st+'<mask id=k><rect width=1080 height=1350 fill="#fff"/><circle cx=835 cy=135 r=108 fill="#000"/></mask><circle cx=890 cy=165 r=118 fill="#FFE9A8" mask="url(#k)"/>')+a('left:120px;right:120px;top:300px;height:560px;background:#FBF3E2;border:3px solid #C9A24B;outline:3px solid #C9A24B;outline-offset:-22px;transform:rotate(-3deg);box-shadow:0 24px 60px rgba(0,0,0,.45);text-align:center;color:#6B1F2E;padding-top:66px','<div style="font-family:DI;font-size:84px;line-height:1.05">La Befana<br>&amp; Babbo Natale</div><div style="font-size:34px;line-height:1.4;margin-top:28px">annunciano il loro matrimonio</div><div style="font-family:DI;font-size:46px;margin-top:18px">Polo Nord, camino grande</div><div style="font-size:30px;margin-top:20px">È gradito il carbone dolce</div>')+a('left:80px;right:80px;top:915px;text-align:center;font-family:D;font-weight:600;font-size:104px;line-height:1.04;color:#FFE9A8','E voi, invece, quando?')+a('left:80px;right:80px;top:1155px;text-align:center;font-weight:700;font-size:44px;color:#fff',M)+foot('#fff',n)
R['34']=('2027-01/post34_v6_slide4','4 / 4',be)
o=[]
with sync_playwright() as p:
  pg=p.chromium.launch().new_page(viewport={'width':1080,'height':1350})
  for k in ['33','34']:
    f,n,fn=R[k];open('x.html','w').write(f'<meta charset=utf8><style>{css}</style>{fn(n)}');pg.goto('file:///home/claude/fin/x.html');pg.wait_for_timeout(300)
    f='/home/claude/repo/'+f+'.jpg';pg.screenshot(path=f,type='jpeg',quality=91);o.append(f)
W=Image.new('RGB',(2*440,550),'#888')
for k,f in enumerate(o):W.paste(Image.open(f).resize((432,540)),(k%5*440+4,k//5*550+5))
W.save('fin2.jpg',quality=90)
