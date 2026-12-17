"""Legenda de karaokê com bolinha que pula de sílaba em sílaba (estilo pré-escolar).

A bolinha:
- espera parada no começo da linha até a primeira sílaba ser cantada;
- pula em arco e cai em cima de cada sílaba no instante em que ela é cantada;
- achata um pouco quando cai;
- fica parada durante as pausas da música e só pula de novo pouco antes da próxima sílaba.

Usada pela montar.py quando o edl tem "bolinha": true e as legendas têm "palavras".
"""
import re

VOGAIS = "aeiouáéíóúâêôãõàü"
# grupos de vogais que contam como uma sílaba só (ditongos comuns do português)
DITONGOS = ("ão", "õe", "ãe", "ai", "ei", "oi", "ui", "au", "eu", "ou", "iu", "éu", "ói", "éi", "ua", "uê")


def silabas(palavra):
    """Divide a palavra em sílabas de um jeito simples (bom para letras infantis).
    Devolve a lista de pedaços, que juntos formam a palavra."""
    w = palavra
    low = w.lower()
    nucleos = []  # (inicio, fim) de cada grupo vocálico
    i = 0
    while i < len(low):
        # o "u" de "que/qui/gue/gui" não é vogal (quem, guitarra)
        mudo = low[i] == "u" and i > 0 and low[i - 1] in "qg" and i + 1 < len(low) and low[i + 1] in "eéêií"
        if low[i] in VOGAIS and not mudo:
            j = i + 1
            while j < len(low) and low[j] in VOGAIS and low[i:j + 1][-2:] in DITONGOS:
                j += 1
            nucleos.append((i, j))
            i = j
        else:
            i += 1
    if len(nucleos) <= 1:
        return [w]
    cortes = []
    for (a1, b1), (a2, b2) in zip(nucleos, nucleos[1:]):
        cons = low[b1:a2]
        letras = re.sub(r"[^a-zç]", "", cons)
        if len(letras) == 0:
            c = b1                      # hiato: corta entre as vogais
        elif len(letras) == 1:
            c = a2 - 1                  # V-CV
        elif cons[-2:] in ("lh", "nh", "ch", "qu", "gu") or (cons[-1] in "lr" and cons[-2] in "bcdfgkptv"):
            c = a2 - 2                  # V-CCV (encontro que não se separa)
        else:
            c = a2 - 1                  # VC-CV
        cortes.append(max(c, b1))
    partes, ini = [], 0
    for c in cortes:
        partes.append(w[ini:c])
        ini = c
    partes.append(w[ini:])
    return [p for p in partes if p] or [w]


def _circulo(r):
    k = 0.5523 * r
    f = lambda v: f"{v:.1f}"
    return (f"m 0 {f(-r)} b {f(k)} {f(-r)} {f(r)} {f(-k)} {f(r)} 0 b {f(r)} {f(k)} {f(k)} {f(r)} 0 {f(r)} "
            f"b {f(-k)} {f(r)} {f(-r)} {f(k)} {f(-r)} 0 b {f(-r)} {f(-k)} {f(-k)} {f(-r)} 0 {f(-r)}")


def eventos(legendas, W, H, tam, fonte_arquivo, ass_time, cor_texto="&H0000E6FF", contorno=4):
    """Gera as linhas 'Dialogue:' da legenda (uma por palavra, posicionada) e da bolinha."""
    from PIL import ImageFont
    f = ImageFont.truetype(fonte_arquivo, 100)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    a, d = f.getmetrics()
    tam_pil = tam * 100 / (a + d)        # o libass usa (ascendente + descendente) = tamanho da fonte
    f = ImageFont.truetype(fonte_arquivo, max(1, int(round(tam_pil))))
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    alt_maiusc = f.getbbox("H")[3] - f.getbbox("H")[1]
    base_y = int(H * 0.91)                 # base do texto
    r = max(7, int(tam * 0.24))            # raio da bolinha (~ 2/3 da altura das letras)
    desc = f.getmetrics()[1]
    # \an2 alinha pela base da caixa (inclui o descendente): topo das maiúsculas = base - desc - altura
    topo_letras = base_y - desc - alt_maiusc
    y_pouso = topo_letras - r - int(tam * 0.12)
    arco = tam * 0.55                      # altura do pulo
    voo_max = 0.28                         # duração máxima de um pulo (s)
    passo = 1 / 30.0
    desenho = _circulo(r)
    out = []
    larg = lambda s: f.getlength(s) + len(s) * 1  # Spacing=1 no estilo

    for l in legendas:
        pal = l["palavras"]
        txts = [p[1].upper() for p in pal]
        esp = larg(" ")
        total = sum(larg(t) for t in txts) + esp * (len(txts) - 1)
        x = (W - total) / 2
        ini, fim = l["inicio"], l["fim"]
        pousos = []  # (tempo, x)
        for k, ((t, _), txt) in enumerate(zip(pal, txts)):
            wlarg = larg(txt)
            cx = x + wlarg / 2
            out.append(f"Dialogue: 0,{ass_time(ini)},{ass_time(fim)},Legenda,,0,0,0,,"
                       rf"{{\an2\pos({cx:.1f},{base_y})\fscx85\fscy85\t(0,120,\fscx100\fscy100)}}{txt}")
            # sílabas: posição no centro de cada pedaço, tempo dividido dentro da palavra
            prox = pal[k + 1][0] if k + 1 < len(pal) else min(fim, t + 0.9)
            sil = silabas(txt)
            dur = min(prox - t, 0.32 * len(sil))   # se sobrar tempo é pausa: a bolinha espera
            acum = x
            for s_i, s in enumerate(sil):
                sl = larg(s)
                pousos.append((t + dur * s_i / len(sil), acum + sl / 2))
                acum += sl
            x += wlarg + esp
        # bolinha: parada à esquerda do texto até o primeiro pulo
        x0 = (W - total) / 2 - r * 2.2
        pontos = [(ini, x0)] + pousos
        for (t1, x1), (t2, x2) in zip(pontos, pontos[1:] + [(fim, None)]):
            if x2 is None:
                out.append(_bola(t1, fim, x1, y_pouso, desenho, ass_time, cor_texto, contorno, achata=True))
                break
            voo = min(voo_max, max(0.08, (t2 - t1) * 0.85))
            parte = t2 - voo
            if parte > t1 + 0.001:
                out.append(_bola(t1, parte, x1, y_pouso, desenho, ass_time, cor_texto, contorno,
                                 achata=(t1 > ini)))
            n = max(2, int(round(voo / passo)))
            h = arco * (0.6 + 0.4 * min(1.0, abs(x2 - x1) / (tam * 2.5)))
            for i in range(n):
                ta, tb = parte + voo * i / n, parte + voo * (i + 1) / n
                u = (i + 0.5) / n
                bx = x1 + (x2 - x1) * u
                by = y_pouso - 4 * h * u * (1 - u)
                out.append(_bola(ta, tb, bx, by, desenho, ass_time, cor_texto, contorno))
    return out


def _bola(t1, t2, x, y, desenho, ass_time, cor, contorno, achata=False):
    sq = r"\fscx135\fscy65\t(0,90,\fscx100\fscy100)" if achata else ""
    return (f"Dialogue: 2,{ass_time(t1)},{ass_time(t2)},Legenda,,0,0,0,,"
            rf"{{\an5\pos({x:.1f},{y:.1f}){sq}\bord{contorno}\shad0\1c{cor}\p1}}{desenho}{{\p0}}")
