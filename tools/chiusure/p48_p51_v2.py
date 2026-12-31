from playwright.sync_api import sync_playwright
F='/home/claude/ayw/tools/fonts/'
css=f'''@font-face{{font-family:D;src:url({F}Playfair.ttf)}}@font-face{{font-family:DI;src:url({F}PlayI.ttf)}}@font-face{{font-family:Fi;src:url({F}Figtree.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:transparent;font-family:Fi}}
.a{{position:absolute;left:0;right:0;text-align:center}}
.w{{position:absolute;left:56px;right:56px;top:1462px;height:143px;border-radius:34px;background:rgba(60,28,50,.8);text-align:center;color:#fff}}
.w b{{display:block;font-family:D;font-weight:600;font-size:58px;line-height:1.2;padding-top:12px}}.w small{{display:block;font-weight:500;font-size:28px;color:#F0DCE6;margin-top:4px}}'''
# Ave Maria: new end card text over a feathered ivory block (watermark area untouched)
ave=f'''<div style="position:absolute;left:0;right:0;top:400px;height:960px;background:linear-gradient(180deg,rgba(237,232,227,0) 0,#EDE8E3 70px,#EDE8E3 880px,rgba(237,232,227,0) 960px)"></div>
<div class=a style="top:520px;color:#5E3450"><h1 style="font-family:DI;font-weight:500;font-size:136px;line-height:1.06">Un coro<br>per la vostra<br>cerimonia</h1>
<p style="margin:54px 90px 0;font-size:48px;line-height:1.4">I brani li scegliamo insieme, uno per uno.</p><p style="margin-top:40px;font-weight:700;font-size:48px">info@allyoucan.wedding</p></div>'''
hal=f'''<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(60,28,50,.92) 0,rgba(60,28,50,.84) 34%,rgba(60,28,50,0) 50%)"></div>
<div class=a style="bottom:510px;color:#fff"><div style="font-weight:500;font-size:32px;letter-spacing:.2em;color:#F0DCE6">CORO GOSPEL, BAND E ARCHI</div>
<h1 style="font-family:D;font-weight:600;font-size:104px;line-height:1.2;margin-top:12px">Hallelujah</h1><div style="width:110px;height:3px;background:#F0DCE6;margin:22px auto 0"></div></div>
<div class=w><b>allyoucan.wedding</b><small>Da «Voci di Luce», concerto gospel, Roma, 14 dicembre 2025</small></div>'''
with sync_playwright() as p:
  pg=p.chromium.launch().new_page(viewport={'width':1080,'height':1920})
  for n,h in (('ave_end.png',ave),('hal_title.png',hal)):
    open('/tmp/claude-0/-home-claude-sito-carloalbertogioja/ce4ee441-d916-5e77-a472-ee17c66b11b0/scratchpad/v/x.html','w').write(f'<meta charset=utf8><style>{css}</style>{h}');pg.goto('file:///tmp/claude-0/-home-claude-sito-carloalbertogioja/ce4ee441-d916-5e77-a472-ee17c66b11b0/scratchpad/v/x.html');pg.wait_for_timeout(400);pg.screenshot(path=n,omit_background=True)
