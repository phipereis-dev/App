"""Gera as artes do canal (logo, perfil, banner e capa) a partir das imagens do Flow.

Entradas em midia/canal/ (fora do git); saídas em renders/canal/.
Uso: python canal/gerar_artes.py
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENT = os.path.join(RAIZ, "midia", "canal")
SAI = os.path.join(RAIZ, "renders", "canal")
FONTE = "/usr/share/fonts/truetype/fredoka/Fredoka.ttf"

ROXO = (122, 62, 178)
PETROLEO = (0, 150, 160)
AMARELO = (255, 214, 0)
PRETO = (25, 20, 40)
BRANCO = (255, 255, 255)


def fonte(tam):
    f = ImageFont.truetype(FONTE, tam)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    return f


def pilula(texto, tam, cor, inclina=0):
    """Selo arredondado com texto branco de contorno escuro (estilo logo infantil)."""
    f = fonte(tam)
    borda = max(4, tam // 10)
    x0, y0, x1, y1 = f.getbbox(texto, stroke_width=borda)
    pad_x, pad_y = int(tam * 0.45), int(tam * 0.22)
    w, h = (x1 - x0) + 2 * pad_x, (y1 - y0) + 2 * pad_y
    contorno = max(6, tam // 9)
    im = Image.new("RGBA", (w + 2 * contorno, h + 2 * contorno + contorno), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = h // 2 + contorno
    # sombra, contorno branco e corpo colorido
    d.rounded_rectangle((0, contorno, w + 2 * contorno - 1, h + 3 * contorno - 1), r, fill=(0, 0, 0, 90))
    d.rounded_rectangle((0, 0, w + 2 * contorno - 1, h + 2 * contorno - 1), r, fill=BRANCO)
    d.rounded_rectangle((contorno, contorno, w + contorno - 1, h + contorno - 1), r - contorno, fill=cor)
    d.text((contorno + pad_x - x0, contorno + pad_y - y0), texto, font=f, fill=BRANCO,
           stroke_width=borda, stroke_fill=PRETO)
    return im.rotate(inclina, resample=Image.BICUBIC, expand=True) if inclina else im


def palavra(texto, tam, cor_fora):
    """Texto branco com contorno escuro e um contorno colorido por fora."""
    f = fonte(tam)
    s1, s2 = max(6, tam // 9), max(14, tam // 4)
    x0, y0, x1, y1 = f.getbbox(texto, stroke_width=s2)
    im = Image.new("RGBA", (x1 - x0 + 4, y1 - y0 + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((2 - x0, 2 - y0), texto, font=f, fill=cor_fora, stroke_width=s2, stroke_fill=cor_fora)
    d.text((2 - x0, 2 - y0), texto, font=f, fill=BRANCO, stroke_width=s1, stroke_fill=PRETO)
    return im


def adesivo(im, borda):
    """Contorno escuro + borda branca de adesivo recortado + sombra."""
    a = im.split()[3]
    pad = borda * 3
    W, H = im.width + 2 * pad, im.height + 2 * pad
    base = Image.new("L", (W, H), 0)
    base.paste(a, (pad, pad))
    escuro = base.filter(ImageFilter.MaxFilter(2 * (borda // 3) + 1))
    branco = escuro.filter(ImageFilter.MaxFilter(2 * borda + 1)).filter(ImageFilter.GaussianBlur(2))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 110))
    out.paste(sombra, (0, borda // 2), branco)
    out.paste(Image.new("RGBA", (W, H), BRANCO + (255,)), (0, 0), branco)
    out.paste(Image.new("RGBA", (W, H), PRETO + (255,)), (0, 0), escuro)
    out.alpha_composite(im, (pad, pad))
    return out.crop(out.getbbox())


def logo(altura):
    """Logo "Tio Cartola": a cartola inclinada ao lado de "Tio", com "Cartola" embaixo, em adesivo."""
    chapeu = Image.open(os.path.join(ENT, "cartola_recortada.png")).convert("RGBA")
    tio = palavra("Tio", 190, ROXO)
    cart = palavra("Cartola", 250, PETROLEO)
    ch = chapeu.resize((int(chapeu.width * 300 / chapeu.height), 300), Image.LANCZOS)
    ch = ch.rotate(12, resample=Image.BICUBIC, expand=True)
    gap = 10
    linha1_w = ch.width + gap + tio.width
    W = max(cart.width, linha1_w)
    y_tio = ch.height - tio.height - 20
    H = max(ch.height, y_tio + tio.height) + cart.height - 60
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x1 = (W - linha1_w) // 2
    im.alpha_composite(cart, ((W - cart.width) // 2, H - cart.height))
    im.alpha_composite(tio, (x1 + ch.width + gap, y_tio))
    im.alpha_composite(ch, (x1, 0))
    im = adesivo(im.crop(im.getbbox()), 22)
    return im.resize((int(im.width * altura / im.height), altura), Image.LANCZOS)


def texto_contorno(d, xy, txt, tam, cor, borda, anchor="la"):
    d.text(xy, txt, font=fonte(tam), fill=cor, stroke_width=borda, stroke_fill=PRETO, anchor=anchor)


def cobrir(im, W, H):
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def main():
    os.makedirs(SAI, exist_ok=True)

    lg = logo(400)
    lg.save(os.path.join(SAI, "logo_tio_cartola.png"))
    # Marca d'água do YouTube: quadrada, PNG transparente, até 1 MB.
    mq = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    lm = logo(400)
    lm = lm.resize((300, int(lm.height * 300 / lm.width)), Image.LANCZOS)
    mq.alpha_composite(lm, (0, (300 - lm.height) // 2))
    mq.save(os.path.join(SAI, "marca_dagua_300.png"))

    # Perfil: 800x800 (o YouTube corta em círculo; a arte já é circular).
    p = Image.open(os.path.join(ENT, "perfil_cartola.jpg")).convert("RGB")
    p.resize((800, 800), Image.LANCZOS).save(os.path.join(SAI, "perfil_800.png"))

    # Banner 2560x1440. Faixa segura (aparece em todo aparelho): 1546x423 no centro.
    W, H = 2560, 1440
    arte = Image.open(os.path.join(ENT, "arte_chave.jpg")).convert("RGB")
    k0 = arte.width / 2000
    fundo = cobrir(arte.crop((0, 0, int(200 * k0), arte.height)), W, H).filter(ImageFilter.GaussianBlur(25))
    ban = fundo.convert("RGBA")
    sx0, sy0, sx1, sy1 = (W - 1546) // 2, (H - 423) // 2, (W + 1546) // 2, (H + 423) // 2
    # grupo (Tio + bichos) recortado da arte-chave e encaixado na faixa
    k = arte.width / 2000
    grupo = arte.crop((int(300 * k), int(60 * k), int(1700 * k), arte.height))
    gh = 423 + 120  # pode passar um pouco da faixa: só o topo da cartola e os pés saem no celular
    grupo = grupo.resize((int(grupo.width * gh / grupo.height), gh), Image.LANCZOS)
    m = Image.new("L", grupo.size, 0)
    ImageDraw.Draw(m).rectangle((45, 30, grupo.width - 45, grupo.height - 30), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(28))
    gx = sx1 - grupo.width + 20
    ban.paste(grupo, (gx, sy0 - 60), m)
    lgb = logo(280)
    lx = sx0 + (gx - sx0 - lgb.width) // 2
    ban.alpha_composite(lgb, (lx, sy0 + 15))
    d = ImageDraw.Draw(ban)
    texto_contorno(d, (lx + lgb.width // 2, sy0 + 15 + lgb.height + 20), "Músicas para viajar e aprender",
                   54, BRANCO, 8, anchor="mt")
    ban.convert("RGB").save(os.path.join(SAI, "banner_2560x1440.jpg"), quality=92)
    # prévia com a faixa segura marcada
    prev = ban.convert("RGB").copy()
    ImageDraw.Draw(prev).rectangle((sx0, sy0, sx1, sy1), outline=(255, 0, 0), width=6)
    prev.resize((1280, 720), Image.LANCZOS).save(os.path.join(SAI, "_previa_banner_faixa.jpg"))

    # Capa (thumbnail) 1280x720: título à esquerda, logo pequeno no canto.
    c = cobrir(Image.open(os.path.join(ENT, "capa_polo_base.jpg")).convert("RGB"), 1280, 720).convert("RGBA")
    d = ImageDraw.Draw(c)
    linhas, larg = ["AMIGOS", "DO POLO"], 560
    tam = 150
    while max(fonte(tam).getlength(l) for l in linhas) + 28 > larg:
        tam -= 4
    for i, linha in enumerate(linhas):
        texto_contorno(d, (40 + larg // 2, 330 + i * int(tam * 1.0)), linha, tam, AMARELO, 14, anchor="mm")
    c.alpha_composite(logo(130), (28, 24))
    c.convert("RGB").save(os.path.join(SAI, "capa_amigos_do_polo.jpg"), quality=92)
    print("ok:", sorted(os.listdir(SAI)))


if __name__ == "__main__":
    main()
