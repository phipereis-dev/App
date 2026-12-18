"""Vinheta de abertura do canal com o jingle "Tio Cartola" (112 BPM).

Jingle (Whisper): "pra viajar" 0,0 | "os olhos pra ver" 3,0 | "vem se divertir" 7,0 | "e aprender" 9,5 |
"é hora de se aventurar" 11,6 | "no Tio Cartola" 13,5 (Tio = 13,8) | fim do som ~15,8.

Imagem: cena da cartola soltando os bichos (abertura_A_cartola), a arte-chave com zoom lento e o
logo animado do Flow (logo_animado.mp4), sincronizado para o "Tio" aparecer quando o jingle canta "Tio".
Saídas: renders/canal/vinheta_completa.mp4 (16,5 s, para episódios) e vinheta_curta.mp4 (4,9 s, para clipes).
Uso: python canal/vinheta.py
"""
import math
import os
import subprocess
import sys
import tempfile

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_artes import logo  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CENA = os.path.join(RAIZ, "midia", "cenas", "abertura_A_cartola.mp4")
LOGO_ANIM = os.path.join(RAIZ, "midia", "cenas", "logo_animado.mp4")  # Flow: cartola cai 1,0-1,5; "Tio" 2,3; "Cartola" 3,0-3,8
T_ANIM_TIO = 2.3
ARTE = os.path.join(RAIZ, "midia", "canal", "arte_chave.jpg")
JINGLE = os.path.join(RAIZ, "midia", "audio", "jingle_tio_cartola.mp3")
SAI = os.path.join(RAIZ, "renders", "canal")
W, H, FPS = 1280, 720, 30
T_TIO = 13.8
EXPORT = ["-c:v", "libx264", "-profile:v", "main", "-level", "3.1", "-pix_fmt", "yuv420p", "-crf", "18",
          "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart"]


def run(cmd):
    subprocess.run(cmd, check=True)


def trecho_cena(ini, dur, arq, fonte=CENA):
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ini), "-t", f"{dur:.3f}", "-i", fonte,
         "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p", "-an",
         "-c:v", "libx264", "-crf", "16", arq])


def trecho_arte(dur, t_logo, arq):
    """Arte-chave com zoom lento; o logo pula em t_logo (segundos dentro do trecho)."""
    arte = Image.open(ARTE).convert("RGB")
    lg = logo(250)
    n = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-pix_fmt", "yuv420p",
                          "-c:v", "libx264", "-crf", "16", arq], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        z = 1.0 + 0.08 * (t / dur)
        cw, chh = arte.width / z, arte.height / z
        x0, y0 = (arte.width - cw) / 2, (arte.height - chh) * 0.35
        fr = arte.crop((int(x0), int(y0), int(x0 + cw), int(y0 + chh))).resize((W, H), Image.BILINEAR).convert("RGBA")
        tl = t - t_logo if t_logo is not None else -1
        if tl >= 0:
            s = 1 - math.exp(-7 * tl) * math.cos(13 * tl)  # nasce do zero, passa do tamanho e assenta
            if s > 0.02:
                l2 = lg.resize((max(1, int(lg.width * s)), max(1, int(lg.height * s))), Image.BILINEAR)
                cx, base = W // 2, H - 25
                fr.alpha_composite(l2, (cx - l2.width // 2, base - l2.height))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg falhou")


def juntar(partes, audio_ini, dur_total, saida):
    """partes: lista de (arquivo, duração útil). Cada parte, menos a última, tem 0,125 s a mais para o dissolve."""
    X = 0.25
    ins, filtro, ant, acc = [], "", "[0:v]", 0.0
    for i, (arq, dur) in enumerate(partes):
        ins += ["-i", arq]
        if i == 0:
            acc = dur
            continue
        filtro += f"{ant}[{i}:v]xfade=transition=fade:duration={X}:offset={acc - X / 2:.3f},format=yuv420p[x{i}];"
        ant, acc = f"[x{i}]", acc + dur
    na = len(partes)
    filtro += (f"{ant}fade=out:st={dur_total - 0.4:.3f}:d=0.4,format=yuv420p[v];"
               f"[{na}:a]afade=out:st={dur_total - 0.5:.3f}:d=0.5[a]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-ss", str(audio_ini), "-t", f"{dur_total:.3f}", "-i", JINGLE,
         "-filter_complex", filtro, "-map", "[v]", "-map", "[a]", "-t", f"{dur_total:.3f}", *EXPORT, saida])


def main():
    os.makedirs(SAI, exist_ok=True)
    h = 0.125
    t0_anim = T_TIO - T_ANIM_TIO  # 11,5: a animação do logo começa no "É hora" e o "Tio" bate no canto
    with tempfile.TemporaryDirectory() as tmp:
        f = lambda n: os.path.join(tmp, n)  # noqa: E731
        # Completa (16,4 s): cartola soltando os bichos (0-7,0), Tio e a turma (7,0-11,5), logo animado (11,5-fim).
        total = 16.4
        trecho_cena(0, 7.0 + h, f("a.mp4"))
        trecho_arte(t0_anim - 7.0 + 2 * h, None, f("b.mp4"))
        trecho_cena(0, total - t0_anim + h, f("c.mp4"), LOGO_ANIM)
        juntar([(f("a.mp4"), 7.0 + h), (f("b.mp4"), t0_anim - 7.0), (f("c.mp4"), total - t0_anim + h)],
               0, total, os.path.join(SAI, "vinheta_completa.mp4"))
        # Curta (4,9 s): só o logo animado com "É hora de se aventurar no Tio Cartola!".
        trecho_cena(0, total - t0_anim, f("d.mp4"), LOGO_ANIM)
        run(["ffmpeg", "-v", "error", "-y", "-i", f("d.mp4"), "-ss", str(t0_anim), "-t", f"{total - t0_anim:.3f}",
             "-i", JINGLE, "-filter_complex",
             f"[0:v]fade=out:st={total - t0_anim - 0.4:.3f}:d=0.4,format=yuv420p[v];"
             f"[1:a]afade=out:st={total - t0_anim - 0.5:.3f}:d=0.5[a]",
             "-map", "[v]", "-map", "[a]", *EXPORT, os.path.join(SAI, "vinheta_curta.mp4")])
    print("ok: vinheta_completa.mp4 e vinheta_curta.mp4 em", SAI)


if __name__ == "__main__":
    main()
