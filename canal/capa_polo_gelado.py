"""Capa provisória de "Polo Gelado": quadro da cena pg10 (urso | pinguim), título e logo.
Base em midia/canal/capa_polo_gelado_base.png (fora do git). Saída: renders/canal/capa_polo_gelado.jpg
Se o usuário gerar uma base nova no Flow, troque o arquivo da base e rode de novo."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from gerar_artes import ENT, SAI, AMARELO, cobrir, fonte, texto_contorno, logo

base = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ENT, "capa_polo_gelado_base.png")
c = cobrir(Image.open(base).convert("RGB"), 1280, 720).convert("RGBA")
d = ImageDraw.Draw(c)
txt, tam = "POLO GELADO", 150
while fonte(tam).getlength(txt) + 40 > 1180:
    tam -= 4
texto_contorno(d, (640, 105), txt, tam, AMARELO, 15, anchor="mm")
lg = logo(150)
c.alpha_composite(lg, (640 - lg.width // 2, 720 - lg.height - 18))
c.convert("RGB").save(os.path.join(SAI, "capa_polo_gelado.jpg"), quality=92)
print("ok")
