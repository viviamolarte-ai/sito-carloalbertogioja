import subprocess,os
from playwright.sync_api import sync_playwright
B="/mnt/user-data/uploads/AllYouCanWedding/Clip musica dal vivo - da approvare/"
OUT="/mnt/user-data/outputs/";HQ=OUT+"hq/";os.makedirs(HQ,exist_ok=True)
C=[("1 Vivaldi orchestra",B+"1 Solo orchestra - Vivaldi Gloria inizio.mp4","Orchestra dal vivo","L’ingresso,<br>con Vivaldi",0),
("2 Ave Maria coro",B+"2 Solo coro - Bianchi Ave Maria.mp4","Coro dal vivo","Solo voci",0),
("3 Ave verum",B+"_provini/base3b.mp4","Coro e orchestra dal vivo","Mozart,<br>il giorno del sì",0),
("4 Vivaldi finale",B+"4 Coro e orchestra - Vivaldi Gloria finale.mp4","Coro e orchestra dal vivo","L’uscita,<br>con Vivaldi",0),
("5 Gospel solista",B+"5 Gospel - solista e coro.mp4","Coro gospel dal vivo","Il sì, a tempo<br>di gospel",1),
("6 Gospel Hallelujah",B+"6 Gospel - Hallelujah.mp4","Coro gospel, band e archi","Hallelujah",1),
("7 Gospel finale",B+"7 Gospel - Total Praise finale.mp4","Coro gospel dal vivo","Un finale<br>in crescendo",1)]
css=open('ov.py').read().split("css='''")[1].split("'''")[0]+".w{position:absolute;left:0;right:0;top:1462px;font-family:D;font-weight:600;font-size:58px;letter-spacing:.01em}.w span{display:inline-block;padding:12px 38px 20px;border-radius:34px;line-height:1.2;background:rgba(60,28,50,.8)}.w small{display:block;font-family:F;font-weight:500;font-size:28px;letter-spacing:.01em;color:#F0DCE6;margin-top:8px}"
def title(e,h,low):
  g="linear-gradient(0deg,rgba(60,28,50,.92) 0,rgba(60,28,50,.84) 34%,rgba(60,28,50,0) 50%)" if low else "linear-gradient(180deg,rgba(60,28,50,.88) 0,rgba(60,28,50,.74) 32%,rgba(60,28,50,0) 46%)"
  pos="bottom:510px" if low else "top:320px"
  return f'<div class=g style="background:{g}"></div><div class=t style="{pos}{";--h:96px" if low else ""}"><div class=e>{e}</div><h1 style="font-size:{104 if low else 124}px">{h}</h1><div class=r></div></div>'
FF="/home/claude/fin/fonts/"
css+=f"@font-face{{font-family:DI;src:url({FF}PlayI.ttf)}}@font-face{{font-family:H;src:url({FF}Caveat.ttf)}}@font-face{{font-family:A;src:url({FF}Anton.ttf)}}@font-face{{font-family:B;src:url({FF}Abril.ttf)}}"
E=[("rgba(20,44,84,.9)","#F2C14E","font-family:D;font-size:138px","Chi vi aspetta<br>in fondo?","La navata è vostra, la musica la portiamo noi.","left"),
("rgba(247,242,230,.93)","#6B5B3E","font-family:DI;font-weight:500;font-size:136px","Shhh…<br>adesso tocca<br>a voi","Un coro in chiesa, nel momento che scegliete.","center"),
("rgba(18,66,56,.9)","#E9D8A6","font-family:H;font-weight:700;font-size:168px;line-height:.95","Brano per brano,<br>insieme","Che musica immaginate per il vostro sì?","left"),
("rgba(238,120,60,.93)","#3A1420","font-family:A;font-weight:400;font-size:190px;line-height:1.14","E ADESSO,<br>FESTA!","Riso, petali o bolle?","center"),
("rgba(110,20,90,.9)","#FFD23F","font-family:A;font-weight:400;font-size:170px;line-height:1.14","CHI BATTE<br>LE MANI<br>PER PRIMO?","Taggatelo nei commenti.","left"),
("rgba(22,22,26,.88)","#F4B6C2","font-family:H;font-weight:700;font-size:176px;line-height:.95","E la vostra<br>canzone,<br>qual è?","Scrivetecela: cerchiamo le voci giuste.","center"),
("rgba(178,28,40,.9)","#FFF1E0","font-family:B;font-weight:400;font-size:142px;line-height:1.04","In grande o<br>in punta<br>di piedi?","Il finale lo decidete voi.","left")]
def endc(c,k,f,h,t,al):
  return f'<div class=g style="background:{c}"></div><div class=t style="top:500px;text-align:{al};color:{k}"><h1 style="{f};margin:0">{h}</h1><p style="margin-top:54px;font-size:48px">{t}</p><p style="margin-top:40px;font-weight:700;font-size:48px">info@allyoucan.wedding</p></div>'
with sync_playwright() as p:
  pg=p.chromium.launch().new_page(viewport={'width':1080,'height':1920})
  def shot(n,h):
    open('x.html','w').write(f'<meta charset=utf8><style>{css}</style>{h}');pg.goto('file:///home/claude/post/x.html');pg.wait_for_timeout(300);pg.screenshot(path=n,omit_background=True)
  [shot(f'w{k}.png',f'<div class=w><span>allyoucan.wedding<small>{x}</small></span></div>') for k,x in enumerate(('Dal concerto nella chiesa di San Lorenzo, Formello, 22 dicembre 2026','Da «Voci di Luce», concerto gospel, Roma, 14 dicembre 2025'))];[shot(f'e{k}.png',endc(*x)) for k,x in enumerate(E)]
  for i,c in enumerate(C):shot(f't{i}.png',title(*c[2:]))
def one(i):
  n,s,*_=C[i]
  d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",s]))
  fc=f"[1]format=rgba,fade=t=out:st=3.2:d=0.6:alpha=1[a];[2]format=rgba,fade=t=in:st={d-3.6:.2f}:d=0.6:alpha=1[b];[0][a]overlay=shortest=1[x];[x][b]overlay=shortest=1[y];[y][3]overlay=shortest=1,format=yuv420p,split[v][v2];[v2]scale=720:1280[s]"
  L=lambda f:["-loop","1","-framerate","30","-t",f"{d:.2f}","-i",f]
  subprocess.run(["ffmpeg","-v","error","-y","-i",s,*L(f"t{i}.png"),*L(f"e{i}.png"),*L(f"w{C[i][4]}.png"),"-filter_complex",fc,
   "-map","[v]","-map","0:a","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5000k","-bufsize","10000k","-c:a","copy","-movflags","+faststart",HQ+"Reel "+n+".mp4",
   "-map","[s]","-map","0:a","-c:v","libx264","-preset","veryfast","-crf","26","-maxrate","950k","-bufsize","1900k","-c:a","aac","-b:a","128k","-movflags","+faststart",OUT+"Reel "+n+".mp4"],check=True)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as ex:list(ex.map(one,range(7)))
