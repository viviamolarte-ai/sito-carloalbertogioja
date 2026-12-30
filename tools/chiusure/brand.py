import re
from PIL import Image
from playwright.sync_api import sync_playwright
def load(f):
  g={};s=open(f).read();exec(s[:s.rindex('\no=[]\n')],g);return g
g=load('fin.py');R=dict(g['R']);css=g['css']
g2=load('fin2.py')['R'];R['33']=g2['33'];R['34']=g2['34']
g3=load('fin3.py')['R'];R['a']=g3['a'];R['b']=g3['b']
css=css.replace('fonts/Caveat.ttf','fonts/PlayI.ttf').replace('fonts/Anton.ttf','/home/claude/post/Playfair.ttf').replace('fonts/Abril.ttf','/home/claude/post/Playfair.ttf').replace('fonts/CourierB.ttf','/home/claude/post/Figtree.ttf').replace('fonts/Courier.ttf','/home/claude/post/Figtree.ttf')
P,K,I,SG,RO,GO,LG,MV='#5E3450','#3C1C32','#F6F2EC','#5F6C58','#E7C9D8','#C9A96E','#E4CB98','#8E4A6E'
C={'35':{'#E9B44C':RO,'#2A1F26':P,'#C9912B':'#CDA9BC','#FFD98A':LG},
'36':{'#FDFBF3':I,'#B9CBE0':'#E0D5DC','#E39A94':RO,'#23407A':P,'#C4473A':MV,'#2b2b2b':K},
'46':{'#DCE5D3':I,'#3F5138':P,'#4F6047':P},
'41':{'#3E6480':SG,'#F3C742':LG},
'43':{'#E8643C':P,'#1F6F78':SG,'#FFF3DC':I,'#2A1F26':K},
'37':{'#23153C':K,'#FF4F8B':P,'#FFC93C':LG,'#6C4AB6':'#7E8C76','#2EC4B6':RO,'#D9D3EC':'#F0E4EA','#8E84B5':'#B58FA3'},
'44':{'linear-gradient(160deg,#F7B7A3,#EA8C93)':RO,'#4A1F33':P,'#EA8C93':P},
'42':{'#F1EFEA':I,'#9CAF88':'#7E8C76','#F4B393':RO,'#B8A1D0':'#B08CA3','#7B2239':P,'#F5DF9E':GO,'Pesca':'Cipria','Glicine':'Malva','Borgogna':'Prugna','Burro':'Oro'},
'39':{'#F3E6CB':I,'#9A3324':MV,'#2B2B2B':K},
'53':{'rgba(6,40,24':'rgba(60,28,50','#B7F26B':LG,'#FF4B3E':RO},
'38':{'#B3202C':P,'#FFD23F':LG,'#FF9F45':I,'#FF7A5C':RO,'#F6C6B8':'#C3CBBB','#5A0F16':K,'#FFF1E0':I},
'40':{'#141414':K,'#FFE066':LG,'#7CE38B':'#C3CBBB','#EDEDED':I,'#F2F0E6':RO},
'54':{'#fff':I,'#111':K,'#333':K},
'55':{'#1F3B2C':'#4F5B49','#7FA06B':'#7E8C76','#A9C08F':'#A9B59F','#F3EBCF':I,'#C9DDA8':LG,'#E8DDB5':LG},
'56':{'#2E86AB':RO,'color:#fff':'color:'+P,'#D1495B':P,'#2F5D8A':MV,'#FFFAEE':'#FBF7EF','#C9BFA5':GO},
'33':{'#BFE3D6':RO,'#1F5FA8':P,'#2E8B57':SG,'#8A4B2A':'#A5844A','#3B4247':K,'#FFF7E3':I,'#8C9A96':GO},
'34':{'#101B45':K,'#2B3A7A':P,'#FFE9A8':LG,'#6B1F2E':P},
'a':{'#2F7F79':P,'#D9553B':MV,'#2B3A55':K,'#FFF3D6':I,'#2A1F26':GO},
'b':{'#2F7F79':P,'#FFD98A':I,'#F7B7A3':RO,'#BFE3D6':LG,'#2A1F26':K,'#FFF3D6':I}}
SC={'A':.66,'H':.8,'B':.94,'C':1}
def fix(k,h):
  if k=='35':h=h.replace('font-family:A;font-size:270px;line-height:1.3','font-family:F;font-weight:700;font-size:270px;line-height:1.3')
  if k=='53':h=h.replace('font-family:F;font-weight:800;font-size:122px','font-family:D;font-weight:600;font-size:116px')
  if k=='40':h=h.replace('font-family:C;font-weight:700;font-size:112px','font-family:D;font-weight:600;font-size:112px').replace('font-family:C;font-weight:700;font-size:92px','font-family:D;font-weight:600;font-size:92px')
  if C[k]:h=re.sub('|'.join(map(re.escape,sorted(C[k],key=len,reverse=True))),lambda m:C[k][m[0]],h)
  h=re.sub(r'font-family:([AHBC]);((?:font-weight:\d+;)?)font-size:(\d+)px',lambda m:f'font-family:{m[1]};{m[2] or ("font-weight:600;" if m[1] in "AB" else "")}font-size:{int(int(m[3])*SC[m[1]])}px',h)
  h=re.sub(r'font-family=A font-size=(\d+)',lambda m:f'font-family=D font-weight=600 font-size={int(int(m[1])*.76)}',h)
  return h.replace('letter-spacing:-.05em','letter-spacing:-.01em')
o={}
with sync_playwright() as p:
  pg=p.chromium.launch().new_page(viewport={'width':1080,'height':1350})
  for k,(f,n,fn) in R.items():
    open('x.html','w').write(f'<meta charset=utf8><style>{css}</style>{fix(k,fn(n))}');pg.goto('file:///home/claude/fin/x.html');pg.wait_for_timeout(250)
    o[k]=f'b_{k}.jpg';pg.screenshot(path=o[k],type='jpeg',quality=91)
def sheet(ks,c,out,w=432):
  h=w*5//4;r=-(-len(ks)//c);W=Image.new('RGB',(c*(w+8),r*(h+8)),'#fff')
  for i,k in enumerate(ks):W.paste(Image.open(o[k]).resize((w,h)),(i%c*(w+8),i//c*(h+8)))
  W.save(out,quality=91)
sheet(['a','b','35'],3,'/mnt/user-data/outputs/Post 8 gennaio nuovo.jpg',640)
sheet(['33','34','36','46','41','43','37','44','42','39','53','38','40','54','55','56'],4,'/mnt/user-data/outputs/Chiusure caroselli.jpg')
