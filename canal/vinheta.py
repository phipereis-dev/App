"""Vinheta de abertura do canal com o jingle "Tio Cartola" (112 BPM).

Jingle (Whisper): "pra viajar" 0,0 | "os olhos pra ver" 3,0 | "vem se divertir" 7,0 | "e aprender" 9,5 |
"é hora de se aventurar" 11,6 | "no Tio Cartola" 13,5 (Tio = 13,8) | fim do som ~15,8.

Imagem: cena da cartola caindo e soltando os bichos (abertura_A_cartola), depois a arte-chave
com zoom lento, e o logo entra quicando exatamente no "Tio".
Saídas: renders/canal/vinheta_completa.mp4 (16,5 s, para episódios) e vinheta_curta.mp4 (~5 s, para clipes).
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
ARTE = os.path.join(RAIZ, "midia", "canal", "arte_chave.jpg")
JINGLE = os.path.join(RAIZ, "midia", "audio", "jingle_tio_cartola.mp3")
SAI = os.path.join(RAIZ, "renders", "canal")
W, H, FPS = 1280, 720, 30
T_TIO = 13.8
EXPORT = ["-c:v", "libx264", "-profile:v", "main", "-level", "3.1", "-pix_fmt", "yuv420p", "-crf", "18",
          "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart"]


def run(cmd):
    subprocess.run(cmd, check=True)


def trecho_cena(ini, dur, arq):
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ini), "-t", f"{dur:.3f}", "-i", CENA,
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
        tl = t - t_logo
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


def juntar(a, b, dur_a, audio_ini, dur_total, saida, tmp):
    filtro = (f"[0:v][1:v]xfade=transition=fade:duration=0.25:offset={dur_a - 0.125:.3f},format=yuv420p,"
              f"fade=out:st={dur_total - 0.4:.3f}:d=0.4[v];"
              f"[2:a]afade=out:st={dur_total - 0.5:.3f}:d=0.5[a]")
    run(["ffmpeg", "-v", "error", "-y", "-i", a, "-i", b, "-ss", str(audio_ini), "-t", f"{dur_total:.3f}",
         "-i", JINGLE, "-filter_complex", filtro, "-map", "[v]", "-map", "[a]", "-t", f"{dur_total:.3f}",
         *EXPORT, saida])


def main():
    os.makedirs(SAI, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        # Completa: cartola de 0 a 7,0 ("vem se divertir"), arte-chave até o fim, logo no "Tio".
        total, corte = 16.4, 7.0
        a, b = os.path.join(tmp, "a.mp4"), os.path.join(tmp, "b.mp4")
        trecho_cena(0, corte + 0.125, a)
        trecho_arte(total - corte + 0.125, T_TIO - corte + 0.125, b)
        juntar(a, b, corte + 0.125, 0, total, os.path.join(SAI, "vinheta_completa.mp4"), tmp)
        # Curta: do "é hora de se aventurar" (11,4) ao fim; bichos saindo da cartola, depois arte e logo.
        ini, corte_c = 11.4, 1.3
        total_c = 16.4 - ini
        a, b = os.path.join(tmp, "ca.mp4"), os.path.join(tmp, "cb.mp4")
        trecho_cena(3.4, corte_c + 0.125, a)
        trecho_arte(total_c - corte_c + 0.125, T_TIO - ini - corte_c + 0.125, b)
        juntar(a, b, corte_c + 0.125, ini, total_c, os.path.join(SAI, "vinheta_curta.mp4"), tmp)
    print("ok: vinheta_completa.mp4 e vinheta_curta.mp4 em", SAI)


if __name__ == "__main__":
    main()
