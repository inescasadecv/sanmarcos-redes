import subprocess, sys, os
B='/home/claude/build'
R='/usr/share/fonts/truetype/google-fonts/ofl'
css=f"""
@font-face{{font-family:R;src:url('file://{R}/roboto/Roboto[wdth,wght].ttf');font-stretch:75% 100%;font-weight:100 900}}
@font-face{{font-family:G;src:url('file://{R}/gelasio/Gelasio-Italic[wght].ttf');font-style:italic;font-weight:400 700}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:#F3EEE5;font-family:R;color:#2D2D2D;position:relative}}
.hdr{{position:absolute;top:0;left:0;right:0;height:240px;padding:34px 60px 0 52px;display:flex;justify-content:space-between}}
.hdr img{{height:196px;margin-top:-6px}}
.hr{{text-align:right}}
.num{{color:#C4A35A;font-weight:800;font-size:34px;font-stretch:85%}}
.tag{{color:#1B3C2C;font-weight:700;font-size:25px;letter-spacing:1.5px;font-stretch:90%;line-height:1.3;margin-top:36px}}
.photo{{position:absolute;left:0;right:0;top:240px;background-size:cover;background-position:center}}
.band{{position:absolute;left:0;right:0;bottom:0;background:#1B3C2C;color:#fff;padding:46px 60px 0}}
h1{{font-weight:800;font-stretch:78%;font-size:92px;line-height:1.0;letter-spacing:-0.5px}}
.acc{{font-family:G;font-style:italic;font-weight:700;color:#C4A35A;font-stretch:100%;letter-spacing:0}}
.rule{{width:96px;height:5px;background:#C4A35A;margin:30px 0 22px}}
.foot{{font-size:25px;font-weight:500;line-height:1.4;opacity:.95}}
.handle{{position:absolute;right:60px;bottom:40px;font-size:22px;font-weight:500;color:rgba(255,255,255,.75)}}
.handle.dark{{color:#6B7B5E}}
.body{{position:absolute;left:60px;right:60px;top:280px}}
.kicker{{color:#1B3C2C;font-weight:700;font-size:27px;letter-spacing:2px;font-stretch:90%}}
h2{{font-weight:800;font-stretch:78%;font-size:84px;line-height:1.02;color:#1B3C2C;margin-top:18px}}
p.lead{{font-size:38px;line-height:1.38;margin-top:30px;font-weight:400}}
p.lead b{{font-weight:700;color:#1B3C2C}}
.cols{{display:flex;gap:28px;margin-top:44px}}
.card{{flex:1;border-radius:20px;padding:34px 32px;font-size:31px;line-height:1.35}}
.card h3{{font-weight:800;font-stretch:85%;font-size:42px;margin-bottom:14px;line-height:1.05}}
.c1{{background:#1B3C2C;color:#fff}} .c1 h3{{color:#C4A35A}}
.c2{{background:#fff;border:3px solid #DCD3C2}} .c2 h3{{color:#1B3C2C}}
ol{{list-style:none;counter-reset:q;margin-top:34px}}
ol li{{counter-increment:q;position:relative;padding:22px 0 22px 92px;font-size:36px;line-height:1.3;border-bottom:2px solid #DCD3C2}}
ol li:before{{content:counter(q);position:absolute;left:0;top:16px;width:64px;height:64px;border-radius:50%;background:#1B3C2C;color:#C4A35A;font-weight:800;font-size:36px;text-align:center;line-height:64px}}
.cap{{position:absolute;left:0;right:0;font-size:22px;color:#fff;background:rgba(27,60,44,.82);padding:10px 60px;font-weight:500}}
"""
def page(inner): return f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{inner}</body></html>"
def hdr(n,tag): return f"<div class='hdr'><img src='file://{B}/logo-black.png'><div class='hr'><div class='num'>{n:02d}</div><div class='tag'>{tag}</div></div></div>"
def render(html,out):
    p=out.replace('.png','.html'); open(p,'w').write(html)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',
        '--window-size=1080,1350',f'--screenshot={out}','--virtual-time-budget=3000',f'file://{p}'],check=True,capture_output=True)
