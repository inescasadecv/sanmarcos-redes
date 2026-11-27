import sys; sys.path.insert(0,'/home/claude/tools')
from slides import *
O='/home/claude/build/out'; os.makedirs(O,exist_ok=True)
FOOT="Ruta de las Flores · Nahuizalco, Sonsonate.<br>Desarrollado por INESCA S.A. de C.V."
H="@lotificacionsanmarcosbuenvista"
# 01
s=hdr(1,"PREGUNTAS DE<br>COMPRADORES")
s+=f"<div class='photo' style=\"height:640px;background-image:url('file://{B}/cover.jpg')\"></div>"
s+=f"<div class='cap' style='top:832px'>Foto real del proyecto · octubre 2026</div>"
s+=f"<div class='band' style='height:470px'><h1 style='font-size:84px'>¿Qué significa<br><span class='acc'>factibilidad</span><br>de agua y luz?</h1><div class='rule' style='margin:24px 0 16px'></div><div class='foot'>{FOOT}</div></div>"
render(page(s),f'{O}/01.png')
# 02
s=hdr(2,"PRIMERO,<br>LO BÁSICO")
s+=f"""<div class='body'><h2>Factibilidad no es lo mismo que <span class='acc'>servicio conectado</span></h2>
<p class='lead'>La <b>factibilidad</b> es la confirmación de quien presta el servicio de que <b>sí es posible</b> llevar agua potable o energía eléctrica a un proyecto. Es el paso previo a la conexión.</p>
<div class='cols'><div class='card c1'><h3>Factibilidad</h3>Confirma que el servicio se puede instalar.</div>
<div class='card c2'><h3>Servicio conectado</h3>Ya hay medidor y llega el agua o la luz a tu lote.</div></div></div>
<div class='band' style='height:190px;padding-top:44px'><div class='foot'>{FOOT}</div><div class='handle'>{H}</div></div>"""
render(page(s),f'{O}/02.png')
# 03
s=hdr(3,"CÓMO USARLO<br>AL COMPARAR")
s+=f"<div class='photo' style=\"height:700px;background-image:url('file://{B}/zoom.jpg');background-position:center 30%\"></div>"
s+=f"<div class='cap' style='top:892px'>Rótulo de San Marcos Buenavista · foto real, octubre 2026</div>"
s+=f"<div class='band' style='height:410px;padding-top:40px'><h1 style='font-size:76px'>Pide ver el <span class='acc'>documento</span></h1><p style='font-size:33px;line-height:1.38;margin-top:20px;font-weight:400'>Al comparar terrenos, pregunta quién emitió la factibilidad, de qué fecha es y qué falta para conectar tu lote.</p><div class='handle'>{H}</div></div>"
render(page(s),f'{O}/03.png')
# 04
s=hdr(4,"GUARDA<br>ESTA LISTA")
s+=f"""<div class='body' style='top:270px'><h2 style='font-size:76px'>5 preguntas sobre agua y luz para tu <span class='acc'>asesor</span></h2>
<ol><li>¿El proyecto tiene factibilidad de agua y de luz?</li><li>¿Quién la emitió y de qué fecha es?</li><li>¿Qué falta para conectar mi lote?</li><li>¿Quién cubre la acometida y el medidor?</li><li>¿Qué trámites me tocan a mí?</li></ol></div>
<div class='band' style='height:220px;padding-top:50px'><h1 style='font-size:52px'>Tómale captura y llévala a tu <span class='acc'>visita</span>.</h1><div class='handle'>{H}</div></div>"""
render(page(s),f'{O}/04.png')
# 05
s=f"""<style>body{{background:#1B3C2C;color:#fff}}</style>
<div style='position:absolute;top:70px;left:0;right:0;text-align:center'><img src='file://{B}/logo-white.png' style='height:300px'></div>
<div style='position:absolute;top:420px;left:70px;right:70px;text-align:center'>
<h1 style='font-size:98px'>¿Tienes dudas sobre<br><span class='acc'>tu lote</span>?</h1>
<p style='font-size:38px;line-height:1.4;margin-top:30px'>Escríbenos y te explicamos qué servicios tiene cada lote antes de tu visita.</p>
<div style='margin:50px auto 0;display:inline-block;background:#C4A35A;color:#1B3C2C;border-radius:24px;padding:22px 54px'>
<div style='font-size:28px;font-weight:700;letter-spacing:2px'>WHATSAPP</div><div style='font-size:96px;font-weight:800;font-stretch:80%;line-height:1'>7586-5526</div></div></div>
<div style='position:absolute;bottom:56px;left:0;right:0;text-align:center' class='foot'>{FOOT.replace('<br>',' ')}<br><span style='color:rgba(255,255,255,.75);font-size:22px'>{H}</span></div>"""
render(page(s),f'{O}/05.png')
