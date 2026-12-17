#!/usr/bin/env python3
"""Monta o clipe a partir de uma lista de planos (EDL) sincronizada com a música.

Uso: python montar.py edl.json [--rascunho]
--rascunho renderiza em 640x360 rápido, para conferir o ritmo.

Formato do edl.json:
{
  "musica": "musica.mp3",
  "saida": "renders/clipe_v01.mp4",
  "largura": 1280, "altura": 720, "fps": 30,  # padrão do canal (Flow 640x360 ampliado com lanczos)
  "fonte": "Fredoka",                  # nome da fonte (instalada) para a legenda
  "planos": [
    {"clip": "clipes/cena_01.mp4",     # arquivo
     "inicio": 16.36, "fim": 19.09,    # tempo NA MÚSICA em que o plano ocupa a tela (início do verso → início do próximo)
     "entrada": 0.5,                   # (opcional) segundo do clipe que aparece no 'inicio'; padrão = alça da transição
     "velocidade": 1.0,                # (opcional) 0.8 = mais lento, 1.2 = mais rápido
     "zoom": [1.0, 1.04],              # (opcional) zoom inicial→final (câmera viva)
     "deslize": [0, 0, -30, 0],        # (opcional) x0,y0,x1,y1 em px de deslocamento do enquadramento
     "transicao": "dissolve",          # transição PARA o próximo plano: corte|dissolve|cartola|chicote|zoom|deslize|branco
     "dur_transicao": 0.33}
  ],
  "legendas": [{"inicio": 16.36, "fim": 19.0, "texto": "ABRE A CARTOLA, SACODE A CARTOLA"}],
  "onomatopeias": [{"inicio": 30.2, "fim": 31.4, "texto": "QUÁ! QUÁ!", "x": 0.7, "y": 0.3}]
}

A transição fica CENTRADA no limite entre os planos (o 'fim' de um = 'inicio' do outro),
então a troca acontece exatamente no início do verso, como nas referências.
"""
import argparse, json, os, subprocess, tempfile

XFADE = {"dissolve": "fade", "cartola": "circleclose", "chicote": "smoothleft",
         "zoom": "zoomin", "deslize": "slideleft", "branco": "fadewhite"}


def ass_time(t):
    h, r = divmod(max(t, 0), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def gerar_ass(edl, W, H, caminho):
    fonte = edl.get("fonte", "DejaVu Sans")
    tam = int(H * 0.065)
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Legenda,{fonte},{tam},&H0000E6FF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,{max(3,int(H*0.006))},2,2,40,40,{int(H*0.09)},1
Style: Onoma,{fonte},{int(tam*1.8)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,2,-6,1,{max(4,int(H*0.007))},3,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    linhas = []
    legs = edl.get("legendas", [])
    if edl.get("bolinha"):
        # estilo pré-escolar: texto amarelo inteiro + bolinha pulando de sílaba em sílaba
        import sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import bolinha
        arq = edl.get("fonte_arquivo", "/usr/share/fonts/truetype/fredoka/Fredoka.ttf")
        com = [l for l in legs if l.get("palavras")]
        linhas += bolinha.eventos(com, W, H, tam, arq, ass_time, contorno=max(3, int(H * 0.006)))
        legs = [l for l in legs if not l.get("palavras")]
    for l in legs:
        # entra com um "pop" curto (escala 85%→100% em 120 ms)
        pop = r"{\fscx85\fscy85\t(0,120,\fscx100\fscy100)}"
        if l.get("palavras"):
            # karaokê palavra por palavra: branca → amarela quando é cantada
            # palavras = [[inicio_s, "PALAVRA"], ...] em tempo da música
            pal = l["palavras"]
            partes = []
            ini = l["inicio"]
            if pal[0][0] > ini:
                partes.append(rf"{{\k{int(round((pal[0][0] - ini) * 100))}}}")
            for k, (t, w) in enumerate(pal):
                fim = pal[k + 1][0] if k + 1 < len(pal) else min(l["fim"], t + 0.8)
                partes.append(rf"{{\kf{max(1, int(round((fim - t) * 100)))}}}{w.upper()} ")
            txt = pop + "".join(partes).rstrip()
        else:
            txt = pop + l["texto"].upper()
        linhas.append(f"Dialogue: 0,{ass_time(l['inicio'])},{ass_time(l['fim'])},Legenda,,0,0,0,,{txt}")
    for o in edl.get("onomatopeias", []):
        x, y = int(o.get("x", 0.5) * W), int(o.get("y", 0.3) * H)
        txt = (rf"{{\pos({x},{y})\fscx40\fscy40\t(0,150,\fscx115\fscy115)\t(150,260,\fscx100\fscy100)"
               rf"\fad(0,150)}}" + o["texto"].upper())
        linhas.append(f"Dialogue: 1,{ass_time(o['inicio'])},{ass_time(o['fim'])},Onoma,,0,0,0,,{txt}")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(cab + "\n".join(linhas) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edl")
    ap.add_argument("--rascunho", action="store_true")
    a = ap.parse_args()
    base = os.path.dirname(os.path.abspath(a.edl))
    edl = json.load(open(a.edl, encoding="utf-8"))
    W, H, FPS = edl.get("largura", 1280), edl.get("altura", 720), edl.get("fps", 30)
    if a.rascunho:
        W, H = 640, 360
    P = edl["planos"]
    rel = lambda p: p if os.path.isabs(p) else os.path.join(base, p)

    # duração de cada transição (corte = 1 quadro)
    td = []
    for p in P[:-1]:
        t = p.get("transicao", "corte")
        td.append(1.0 / FPS if t == "corte" else float(p.get("dur_transicao", 0.33)))

    tmp = tempfile.mkdtemp(prefix="montar_")
    segs = []
    for i, p in enumerate(P):
        alca_in = td[i - 1] / 2 if i > 0 else 0.0
        alca_out = td[i] / 2 if i < len(P) - 1 else 0.0
        dur = (p["fim"] - p["inicio"]) + alca_in + alca_out
        vel = float(p.get("velocidade", 1.0))
        entrada = float(p.get("entrada", 0.5)) - alca_in * vel
        entrada = max(entrada, 0.0)
        z0, z1 = p.get("zoom", [1.0, 1.0])
        dx0, dy0, dx1, dy1 = p.get("deslize", [0, 0, 0, 0])
        s = W / 1920.0
        # escala variável (zoom) + recorte central com deslocamento: câmera viva
        zexpr = f"({z0}+({z1}-{z0})*t/{dur:.4f})"
        cx = f"(iw-{W})/2+({dx0}+({dx1}-{dx0})*t/{dur:.4f})*{s}"
        cy = f"(ih-{H})/2+({dy0}+({dy1}-{dy0})*t/{dur:.4f})*{s}"
        rec = f"crop={p['recorte']}," if p.get("recorte") else ""   # ex.: "590:332:25:14" tira faixas escuras
        vf = (f"{rec}trim=start={entrada:.4f},setpts=(PTS-STARTPTS)/{vel},fps={FPS},"
              f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
              f"scale=w='trunc({W}*{zexpr}/2)*2':h='trunc({H}*{zexpr}/2)*2':eval=frame:flags=lanczos,"
              f"crop={W}:{H}:x='max(0,min(iw-{W},{cx}))':y='max(0,min(ih-{H},{cy}))',"
              f"tpad=stop_mode=clone:stop_duration={dur:.4f},trim=duration={dur:.4f},setsar=1,format=yuv420p")
        out = os.path.join(tmp, f"seg_{i:03d}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", rel(p["clip"]), "-an", "-vf", vf,
                        "-c:v", "libx264", "-preset", "veryfast" if a.rascunho else "medium",
                        "-crf", "16", "-r", str(FPS), out], check=True)
        segs.append((out, dur))

    # encadeia com xfade, centrado nos limites
    entradas, filtros = [], []
    for s_, _ in segs:
        entradas += ["-i", s_]
    acum = segs[0][1]
    ult = "[0:v]"
    for i in range(1, len(segs)):
        t = P[i - 1].get("transicao", "corte")
        tipo = XFADE.get(t, "fade")
        off = acum - td[i - 1]
        lab = f"[v{i}]"
        filtros.append(f"{ult}[{i}:v]xfade=transition={tipo}:duration={td[i-1]:.4f}:offset={off:.4f},format=yuv420p{lab}")
        ult = lab
        acum = acum + segs[i][1] - td[i - 1]

    ass = os.path.join(tmp, "legendas.ass")
    gerar_ass(edl, W, H, ass)
    ini0 = P[0]["inicio"]
    total = ini0 + acum
    ff = float(edl.get("fade_final", 0))
    fade = f",fade=t=out:st={total - ff:.3f}:d={ff:.3f}" if ff > 0 else ""
    filtros.append(f"{ult}tpad=start_duration={ini0}:color=black,"
                   f"subtitles='{ass}'{fade},format=yuv420p[vout]")
    saida = rel(edl.get("saida", "clipe_v01.mp4"))
    if a.rascunho:
        saida = saida.replace(".mp4", "_rascunho.mp4")
    os.makedirs(os.path.dirname(saida) or ".", exist_ok=True)
    if os.path.exists(saida):
        raise SystemExit(f"{saida} já existe: use uma versão nova (_v02…), nunca sobrescreva.")
    cmd = ["ffmpeg", "-v", "error", "-y"] + entradas + ["-i", rel(edl["musica"]),
           "-filter_complex", ";".join(filtros), "-map", "[vout]", "-map", f"{len(segs)}:a",
           "-c:v", "libx264", "-preset", "veryfast" if a.rascunho else "slow", "-crf", "18",
           # compatível com o celular Android do usuário (xfade sozinho gera yuv444p, que não toca)
           "-profile:v", "main", "-level", "3.1" if W * H <= 1280 * 720 else "4.0",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
           "-movflags", "+faststart", "-shortest", saida]
    subprocess.run(cmd, check=True)
    print("Renderizado:", saida, f"(vídeo termina em {ini0 + acum:.2f}s)")


if __name__ == "__main__":
    main()
