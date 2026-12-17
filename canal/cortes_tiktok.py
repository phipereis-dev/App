"""Cortes verticais (1080x1920) do clipe para TikTok, Reels e Shorts.

Layout: fundo = o próprio vídeo ampliado e desfocado; vídeo 16:9 no meio (com a legenda da
bolinha); chamada no topo; logo e "clipe completo no YouTube" embaixo.
Uso: python canal/cortes_tiktok.py
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_artes import AMARELO, BRANCO, PRETO, fonte, logo  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO = os.path.join(RAIZ, "renders", "amigos_do_polo_v8.mp4")
SAI = os.path.join(RAIZ, "renders", "cortes")

# (nome, início, fim, chamada do topo em 2 linhas)
CORTES = [
    ("01_vem_comigo", 4.6, 22.3, ["Põe o gorro", "e vem comigo!"]),
    ("02_pinguim", 22.1, 39.6, ["Quem anda de terno", "sem ir trabalhar?"]),
    ("03_baleia_albatroz", 74.3, 92.4, ["Quem solta água", "igual chafariz?"]),
    ("04_glub_fiu_plof", 92.3, 118.4, ["Glub, fiu, plof!", "Canta junto!"]),
]

W, H = 1080, 1920
VH = 608  # vídeo 16:9 com 1080 de largura
VY = (H - VH) // 2


def moldura(chamada, arq):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lg = logo(150)
    im.alpha_composite(lg, ((W - lg.width) // 2, 170))
    tam = 96
    while max(fonte(tam).getlength(l) for l in chamada) > W - 120:
        tam -= 4
    for i, linha in enumerate(chamada):
        d.text((W // 2, VY - 60 - (len(chamada) - 1 - i) * int(tam * 1.1)), linha, font=fonte(tam),
               fill=AMARELO, stroke_width=10, stroke_fill=PRETO, anchor="md")
    d.text((W // 2, VY + VH + 50), "Clipe completo no YouTube", font=fonte(62),
           fill=BRANCO, stroke_width=8, stroke_fill=PRETO, anchor="mt")
    d.text((W // 2, VY + VH + 135), "Tio Cartola - Amigos do Polo", font=fonte(50),
           fill=AMARELO, stroke_width=7, stroke_fill=PRETO, anchor="mt")
    im.save(arq)


def main():
    os.makedirs(SAI, exist_ok=True)
    for nome, ini, fim, chamada in CORTES:
        png = os.path.join(SAI, f"_moldura_{nome}.png")
        moldura(chamada, png)
        dur = fim - ini
        saida = os.path.join(SAI, f"tiktok_{nome}.mp4")
        filtro = (
            f"[0:v]split[a][b];"
            f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,"
            f"eq=brightness=-0.08:saturation=1.2[fundo];"
            f"[b]scale={W}:{VH}:flags=lanczos[v];"
            f"[fundo][v]overlay=0:{VY}[c];[c][1:v]overlay=0:0,"
            f"fade=in:st=0:d=0.25,fade=out:st={dur - 0.4:.2f}:d=0.4,format=yuv420p[out];"
            f"[0:a]afade=in:st=0:d=0.25,afade=out:st={dur - 0.5:.2f}:d=0.5[aud]"
        )
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(ini), "-t", f"{dur:.2f}", "-i", VIDEO,
               "-i", png, "-filter_complex", filtro, "-map", "[out]", "-map", "[aud]",
               "-c:v", "libx264", "-profile:v", "high", "-level", "4.1", "-crf", "20", "-preset", "medium",
               "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
               "-movflags", "+faststart", saida]
        subprocess.run(cmd, check=True)
        print("ok", saida, f"{dur:.1f}s")


if __name__ == "__main__":
    main()
