#!/usr/bin/env python3
"""Gera versos.json e edl.json de "Polo Gelado" (estética aquarela), sincronizados pelo Whisper.

Uso: python gerar_edl.py && python ../../.claude/skills/tio-cartola/ferramentas/montar.py edl.json
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
FIM_MUSICA = 123.8
R1 = "Lá em cima, no norte, mora o urso polar"
R2 = "Lá embaixo, no sul, o pinguim vai nadar"
R3 = "Um de cada lado do mundo gelado"
R4 = "Cada um no seu polo, bem separado!"

# (início do canto, fim do canto, letra): tempos do Whisper, palavra a palavra
VERSOS = [
    (6.24, 11.9, R1), (12.66, 16.9, R2), (17.56, 21.2, R3), (21.46, 25.5, R4),
    (25.98, 30.0, "Quem tem pelo branquinho e a pele pretinha?"),
    (30.42, 34.3, "É o urso polar, nadando na água geladinha!"),
    (34.62, 38.6, "E quem pula no gelo, tum, tum, sem cair?"),
    (38.92, 43.0, "É o urso polar, que não para de sorrir!"),
    (43.22, 47.1, R1), (47.34, 51.8, R2), (52.50, 56.1, R3), (56.36, 60.4, R4),
    (61.10, 65.4, "Quem tem asa, mas não voa no céu azul?"),
    (65.56, 69.3, "É o pinguim, que mora lá no Polo Sul!"),
    (69.42, 74.3, "E quem escorrega de barriga, zum, no chão gelado?"),
    (74.38, 78.0, "É o pinguim de fraque, todo arrumado!"),
    (78.82, 82.3, "O urso no norte, o pinguim no sul"),
    (82.54, 86.7, "Nunca se encontram, nem no mar azul"),
    (87.60, 91.4, "E se um dia eles se esbarrassem?"),
    (91.68, 95.3, "Ai, meu Deus do céu... cada um pro seu lugar!"),
    (95.48, 99.5, R1), (99.74, 104.3, R2), (104.86, 108.6, R3), (108.74, 112.8, R4),
    (118.42, 120.2, "Tchau, tchau!"),
]

_CEN = "../../midia/cenas/"
CENAS = ["pg01_tio_aponta_globo", "pg02_globo_urso_pinguim", "pg03_pinguim_mergulha", "pg04_urso_nada",
         "pg05_urso_pula", "pg06_tio_urso", "pg07_tio_pinguins", "pg08_pinguim_asas", "pg09_pinguim_escorrega",
         "pg10_tela_dividida", "pg11_esbarrao", "pg12_tio_violao_globo",
         "pg13_urso_topo_globo", "pg14_globo_coracoes", "pg15_tchau"]
FONTES = {n: (_CEN + n + ".mp4", 0.05, 8.04 - 0.08) for n in CENAS}

# (início, fim, cena, parte)  parte: F=inteira, A=começo, B=fim. A cena mostra o que o verso canta.
PLANOS = [
    (0.0, 6.24, "pg01_tio_aponta_globo", "A"),     # intro
    (6.24, 11.9, "pg13_urso_topo_globo", "F"),     # C01b: urso acena no topo do globo
    (11.9, 17.56, "pg03_pinguim_mergulha", "A"),   # sul: o pinguim mergulha
    (17.56, 25.98, "pg02_globo_urso_pinguim", "F"),  # um de cada lado do mundo
    (25.98, 34.62, "pg04_urso_nada", "F"),
    (34.62, 43.22, "pg05_urso_pula", "F"),
    (43.22, 47.34, "pg06_tio_urso", "A"),
    (47.34, 52.5, "pg07_tio_pinguins", "A"),
    (52.5, 61.1, "pg10_tela_dividida", "F"),
    (61.1, 69.42, "pg08_pinguim_asas", "F"),
    (69.42, 78.82, "pg09_pinguim_escorrega", "F"),
    (78.82, 87.6, "pg02_globo_urso_pinguim", "F"),  # urso no norte, pinguim no sul
    (87.6, 95.48, "pg11_esbarrao", "F"),
    (95.48, 99.74, "pg06_tio_urso", "B"),
    (99.74, 104.86, "pg07_tio_pinguins", "B"),
    (104.86, 113.0, "pg14_globo_coracoes", "F"),   # C13
    (113.0, 117.8, "pg12_tio_violao_globo", "A"),   # instrumental
    (117.8, FIM_MUSICA, "pg15_tchau", "F"),          # C14: tchau, tchau
]
TRANS = 0.3


def palavras_da_linha(ini, fim, texto, wh):
    ws = [w for w in wh if ini - 0.3 <= w[0] < fim + 0.3]
    alvo = texto.split()
    if len(ws) == len(alvo):
        return [[round(max(w[0], ini), 2), a] for w, a in zip(ws, alvo)]
    tot = sum(len(a) for a in alvo)
    t, out = ini, []
    for a in alvo:
        out.append([round(t, 2), a])
        t += (fim - ini) * len(a) / tot
    return out


def main():
    tr = json.load(open(os.path.join(AQUI, "transcricao.json"), encoding="utf-8"))
    wh = [(w["i"], w["p"]) for s in tr for w in s["palavras"]]
    versos, legendas = [], []
    for i, (ini, fim, txt) in enumerate(VERSOS):
        prox = VERSOS[i + 1][0] if i + 1 < len(VERSOS) else FIM_MUSICA
        versos.append({"n": i + 1, "inicio": ini, "fim_canto": fim, "texto": txt})
        legendas.append({"inicio": ini - 0.15, "fim": min(prox - 0.1, fim + 0.8), "texto": txt,
                         "palavras": palavras_da_linha(ini, fim, txt, wh)})
    planos = []
    for k, (ini, fim, cena, parte) in enumerate(PLANOS):
        arq, a, b = FONTES[cena]
        slot = fim - ini
        alca = TRANS / 2 * ((k > 0) + (k < len(PLANOS) - 1))
        need = slot + alca
        if parte == "A":
            b = a + min(b - a, need)
        elif parte == "B":
            a = b - min(b - a, need)
        vel = max(min(1.0, (b - a) / (slot + alca)), 0.82)
        alca_in = TRANS / 2 if k > 0 else 0.0
        planos.append({"clip": arq, "cena": cena, "inicio": ini, "fim": fim,
                       "entrada": round(a + alca_in * vel, 3), "velocidade": round(vel, 3),
                       "zoom": [1.0, 1.04] if k % 2 == 0 else [1.04, 1.0],
                       "transicao": "dissolve", "dur_transicao": TRANS})
        assert k == 0 or PLANOS[k - 1][2] != cena, f"cena repetida em sequência: {cena}"
    edl = {"musica": "../../midia/audio/Polo_Gelado.mp3", "saida": "../../renders/polo_gelado_v3.mp4",
           "largura": 1280, "altura": 720, "fps": 24, "fonte": "Fredoka", "fade_final": 1.5, "bolinha": True,
           "planos": planos, "legendas": legendas,
           "onomatopeias": [
               {"inicio": 36.9, "fim": 38.8, "texto": "TUM, TUM!", "x": 0.78, "y": 0.28},
               {"inicio": 72.2, "fim": 74.0, "texto": "ZUM!", "x": 0.8, "y": 0.3},
               {"inicio": 78.2, "fim": 79.8, "texto": "UHUL!", "x": 0.2, "y": 0.3}]}
    json.dump(versos, open(os.path.join(AQUI, "versos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(edl, open(os.path.join(AQUI, "edl.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(versos), "versos,", len(planos), "planos. Lentas >10%:",
          [f"{p['cena']} {p['velocidade']}" for p in planos if p["velocidade"] < 0.9])


if __name__ == "__main__":
    main()
