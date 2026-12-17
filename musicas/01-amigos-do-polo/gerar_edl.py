#!/usr/bin/env python3
"""Gera versos.json e edl.json do "Amigos do Polo" (v5), sincronizados com os versos reais.

Fonte das cenas: por enquanto, os trechos da montagem v4 (midia/polo_montagem_v4.mp4),
porque as cenas originais ainda não estão aqui. Quando chegarem, troque FONTES por
{"cena05": ("midia/cenas/cena05.mp4", 0.0, 8.0), ...} e rode de novo.
"""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))

# (início do canto, fim do canto, letra) — tempos medidos com Whisper (palavra a palavra) e conferidos
VERSOS = [
    (5.20, 9.40, "Vem, vem, vem, põe o gorro e vem comigo"),
    (9.78, 13.82, "Lá no Polo Sul cada bicho é um amigo"),
    (14.42, 17.66, "Brr, brr, brr, que friozinho bom"),
    (17.92, 22.10, "Cada um tem seu jeito, cada um tem seu som"),
    (22.32, 27.00, "Quem anda de terno sem ir trabalhar?"),
    (31.12, 35.00, "É o pinguim, que adora escorregar"),
    (36.08, 39.40, "É o pinguim, que adora escorregar"),
    (39.66, 44.60, "E quem tem bigode e dorme no chão gelado?"),
    (48.16, 52.60, "É a foca gordinha"),
    (53.60, 56.60, "Deitada de lado"),
    (58.02, 61.74, "Vem, vem, vem, põe o gorro e vem comigo"),
    (62.16, 66.18, "Lá no Polo Sul cada bicho é um amigo"),
    (66.72, 70.06, "Brr, brr, brr, que friozinho bom"),
    (70.30, 74.40, "Cada um tem seu jeito, cada um tem seu som"),
    (74.56, 79.56, "Quem é que solta água igual chafariz?"),
    (79.82, 83.46, "É a baleia, grandona e feliz"),
    (84.10, 88.14, "E lá no alto, quem voa sem cansar?"),
    (88.26, 92.20, "O albatroz, que abre as asas pra planar"),
    (92.46, 100.00, "Glub, glub, lá no mar"),
    (100.80, 106.00, "Fiu, fiu, vento a soprar"),
    (109.82, 113.50, "Fiu, fiu, vento a soprar"),
    (114.26, 118.00, "Plof, plof, no gelo vou pular"),
    (118.40, 121.00, "Brr, brr"),
    (123.10, 126.64, "Hora de voltar"),
    (127.56, 131.40, "Vem, vem, vem, põe o gorro e vem comigo"),
    (131.86, 135.86, "Lá no Polo Sul cada bicho é um amigo"),
    (136.46, 139.78, "Brr, brr, brr, que friozinho bom"),
    (140.00, 144.10, "Cada um tem seu jeito, cada um tem seu som"),
    (144.30, 148.80, "Vem, vem, vem, põe o gorro e vem comigo"),
    (149.18, 153.46, "Lá no Polo Sul cada bicho é um amigo"),
    (153.92, 157.26, "Brr, brr, brr, que friozinho bom"),
    (157.58, 163.00, "Cada um tem seu jeito, cada um tem seu som"),
]
FIM_MUSICA = 171.63

# trechos de cada cena dentro da montagem v4 (arquivo, início, fim), sem as bordas de fade
V4 = "../../midia/polo_montagem_v4.mp4"
_t = [("cena01", 0.0, 4.9), ("gorro", 4.9, 13.4), ("brr", 13.4, 22.0), ("cena05_pinguim", 22.0, 30.5),
      ("cena06_foca", 30.5, 39.1), ("a01_treno_pinguins", 39.1, 47.6), ("N5_danca", 47.6, 56.1),
      ("a02_baleia", 56.1, 64.7), ("a03_albatroz", 64.7, 73.2), ("N4_cauda_baleia", 73.2, 81.8),
      ("a09_surfe", 81.8, 90.3), ("a04_patinacao", 90.3, 98.9), ("a05_treno_foca", 98.9, 107.4),
      ("a06_balao", 107.4, 116.0), ("a07_barco", 116.0, 124.5), ("a08_boneco_neve", 124.5, 133.0),
      ("a10_trenzinho", 133.0, 141.6), ("a11_bolinha_neve", 141.6, 150.1), ("N2_pinguins", 150.1, 158.7),
      ("a12_aurora", 158.7, 167.2), ("encerramento", 167.2, 171.6)]
FONTES = {n: (V4, a + (0.0 if a == 0 else 0.25), b - 0.25) for n, a, b in _t}

# plano por trecho da música: (início, fim, cena, parte)  parte: F=inteira, A=1ª metade, B=2ª metade
# Regra: a cena mostra o bicho que o verso cita; nunca a mesma cena duas vezes seguidas.
PLANOS = [
    (0.00, 5.20, "cena01", "F"),              # intro: vila e faíscas da cartola
    (5.20, 14.42, "gorro", "F"),              # "põe o gorro e vem comigo / lá no Polo Sul"
    (14.42, 17.92, "brr", "A"),               # "brr, brr, que friozinho bom"
    (17.92, 22.32, "N5_danca", "A"),          # "cada um tem seu jeito": pinguim, foca e baleia dançando
    (22.32, 31.12, "N2_pinguins", "F"),       # "quem anda de terno…": fila de pinguins
    (31.12, 36.08, "cena05_pinguim", "B"),    # "é o pinguim, que adora escorregar": escorregando de barriga
    (36.08, 39.66, "a04_patinacao", "A"),     # repete o pinguim: patinação com os pinguins
    (39.66, 48.16, "cena06_foca", "F"),       # "quem tem bigode e dorme no chão gelado": foca dormindo
    (48.16, 53.60, "a05_treno_foca", "F"),    # "é a foca gordinha"
    (53.60, 58.02, "a11_bolinha_neve", "B"),  # "deitada de lado": foca deitada
    (58.02, 62.16, "a10_trenzinho", "A"),     # refrão 2
    (62.16, 66.72, "a01_treno_pinguins", "A"),# "cada bicho é um amigo"
    (66.72, 70.30, "brr", "B"),               # "brr"
    (70.30, 74.56, "N5_danca", "B"),          # "cada um tem seu jeito"
    (74.56, 79.82, "N4_cauda_baleia", "F"),   # "quem solta água igual chafariz?": baleia no mar
    (79.82, 84.10, "a02_baleia", "A"),        # "é a baleia, grandona e feliz": Tio montado na baleia
    (84.10, 92.46, "a03_albatroz", "F"),      # "quem voa sem cansar? / o albatroz"
    (92.46, 100.80, "a07_barco", "F"),        # "glub, glub, lá no mar"
    (100.80, 109.82, "a06_balao", "F"),       # "fiu, fiu, vento a soprar": balão no vento
    (109.82, 114.26, "a09_surfe", "A"),       # "fiu, fiu" (repete)
    (114.26, 118.40, "a04_patinacao", "B"),   # "plof, plof, no gelo vou pular"
    (118.40, 127.56, "a08_boneco_neve", "F"), # "brr, brr / hora de voltar"
    (127.56, 131.86, "a10_trenzinho", "B"),   # refrão 3
    (131.86, 136.46, "a01_treno_pinguins", "B"),
    (136.46, 140.00, "brr", "A"),
    (140.00, 144.30, "N5_danca", "A"),
    (144.30, 149.18, "a02_baleia", "B"),      # refrão 4
    (149.18, 153.92, "a09_surfe", "B"),
    (153.92, 157.58, "brr", "B"),
    (157.58, 166.36, "a12_aurora", "F"),      # "cada um tem seu jeito…" final, aurora
    (166.36, FIM_MUSICA, "encerramento", "F"),
]
TRANS = 0.3  # dissolve suave entre cenas diferentes


def palavras_da_linha(ini, fim, texto, wh):
    """Usa os tempos do Whisper quando a contagem de palavras bate; senão distribui pelo tamanho."""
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
    wh = [w for s in tr for w in s["w"]]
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
        if parte == "A":      # começo da cena, só o tamanho necessário
            b = a + min(b - a, need)
        elif parte == "B":    # fim da cena, só o tamanho necessário
            a = b - min(b - a, need)
        vel = min(1.0, (b - a) / (slot + alca))   # só desacelera, nunca acelera
        vel = max(vel, 0.82)  # mais lento que isso fica arrastado; o resto congela no fim, sob a transição
        alca_in = TRANS / 2 if k > 0 else 0.0
        p = {"clip": arq, "cena": cena, "inicio": ini, "fim": fim,
             "entrada": round(a + alca_in * vel, 3), "velocidade": round(vel, 3),
             "zoom": [1.0, 1.04] if k % 2 == 0 else [1.04, 1.0],
             "transicao": "dissolve", "dur_transicao": TRANS}
        planos.append(p)
        assert k == 0 or PLANOS[k - 1][2] != cena, f"cena repetida em sequência: {cena}"
    edl = {"musica": "../../midia/Amigos_do_Polo.m4a", "saida": "../../renders/amigos_do_polo_v5.mp4",
           "largura": 1280, "altura": 720, "fps": 24, "fonte": "Fredoka", "fade_final": 1.0,
           "planos": planos, "legendas": legendas,
           "onomatopeias": [
               {"inicio": 14.5, "fim": 17.6, "texto": "BRR!", "x": 0.78, "y": 0.28},
               {"inicio": 92.5, "fim": 95.5, "texto": "GLUB!", "x": 0.8, "y": 0.3},
               {"inicio": 100.9, "fim": 103.5, "texto": "FIU!", "x": 0.2, "y": 0.3},
               {"inicio": 114.3, "fim": 116.8, "texto": "PLOF!", "x": 0.8, "y": 0.3}]}
    json.dump(versos, open(os.path.join(AQUI, "versos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(edl, open(os.path.join(AQUI, "edl.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    lentos = [f"{p['cena']} {p['velocidade']}" for p in planos if p["velocidade"] < 0.9]
    print(len(versos), "versos,", len(planos), "planos. Cenas desaceleradas >10%:", lentos)


if __name__ == "__main__":
    main()
