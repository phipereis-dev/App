#!/usr/bin/env python3
"""Mapa da música: BPM, batidas, compassos, energia, silêncios e ataques de voz.

Uso: python mapa_musica.py musica.mp3 [--bpm-esperado 88] [--saida pasta/]
Gera <saida>/mapa.json e imprime a tabela de compassos.
Depende de: librosa, numpy (pip install librosa numpy).
"""
import argparse, json, os
import numpy as np
import librosa


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("musica")
    ap.add_argument("--bpm-esperado", type=float, default=112.0,
                    help="ajuda a escolher entre o andamento e o dobro/metade")
    ap.add_argument("--compasso", type=int, default=4, help="batidas por compasso")
    ap.add_argument("--saida", default=None)
    a = ap.parse_args()
    saida = a.saida or os.path.dirname(os.path.abspath(a.musica))
    os.makedirs(saida, exist_ok=True)

    y, sr = librosa.load(a.musica, sr=22050, mono=True)
    dur = len(y) / sr
    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, beats = librosa.beat.beat_track(onset_envelope=onset_env, sr=sr,
                                           start_bpm=a.bpm_esperado, units="time")
    bpm = float(np.atleast_1d(tempo)[0])
    # corrige dobro/metade em relação ao esperado
    for f in (2.0, 0.5):
        if abs(bpm * f - a.bpm_esperado) < abs(bpm - a.bpm_esperado):
            bpm *= f
            if f == 0.5:
                beats = beats[::2]
            else:  # interpola batidas intermediárias
                beats = np.sort(np.concatenate([beats, (beats[:-1] + beats[1:]) / 2]))
    beats = np.asarray(beats, dtype=float)

    # tempo forte: a fase (0..compasso-1) com mais energia de ataque
    on_t = librosa.times_like(onset_env, sr=sr)
    forca = np.interp(beats, on_t, onset_env)
    fases = [forca[k::a.compasso].mean() if len(forca[k::a.compasso]) else 0 for k in range(a.compasso)]
    fase = int(np.argmax(fases))
    downbeats = beats[fase::a.compasso]

    # energia por compasso e silêncios
    rms = librosa.feature.rms(y=y)[0]
    rms_t = librosa.times_like(rms, sr=sr)
    rmax = rms.max() or 1.0
    compassos = []
    lim = list(downbeats) + [dur]
    for i in range(len(downbeats)):
        ini, fim = lim[i], lim[i + 1]
        sel = (rms_t >= ini) & (rms_t < fim)
        e = float(rms[sel].mean() / rmax) if sel.any() else 0.0
        compassos.append({"n": i + 1, "inicio": round(float(ini), 3), "fim": round(float(fim), 3),
                          "energia": round(e, 3)})
    silencios = []
    baixo = rms < 0.08 * rmax
    i = 0
    while i < len(baixo):
        if baixo[i]:
            j = i
            while j < len(baixo) and baixo[j]:
                j += 1
            if rms_t[min(j, len(rms_t) - 1)] - rms_t[i] >= 0.25:
                silencios.append([round(float(rms_t[i]), 2), round(float(rms_t[min(j, len(rms_t) - 1)]), 2)])
            i = j
        else:
            i += 1

    # ataques na faixa de voz (aprox.: 300–3400 Hz), para achar o início dos versos
    S = np.abs(librosa.stft(y))
    freqs = librosa.fft_frequencies(sr=sr)
    voz = S[(freqs > 300) & (freqs < 3400)]
    voz_env = librosa.onset.onset_strength(S=librosa.amplitude_to_db(voz), sr=sr)
    ataques = librosa.onset.onset_detect(onset_envelope=voz_env, sr=sr, units="time")

    mapa = {"arquivo": os.path.basename(a.musica), "duracao": round(dur, 3), "bpm": round(bpm, 2),
            "batida_s": round(60 / bpm, 4), "compasso_s": round(60 / bpm * a.compasso, 4),
            "batidas": [round(float(b), 3) for b in beats],
            "tempos_fortes": [round(float(b), 3) for b in downbeats],
            "compassos": compassos, "silencios": silencios,
            "ataques_voz": [round(float(t), 3) for t in ataques]}
    with open(os.path.join(saida, "mapa.json"), "w") as f:
        json.dump(mapa, f, ensure_ascii=False, indent=1)

    print(f"Duração {dur:.2f}s | BPM {bpm:.1f} | batida {60/bpm:.3f}s | compasso {60/bpm*a.compasso:.3f}s")
    print(f"{len(beats)} batidas, {len(downbeats)} compassos, {len(silencios)} silêncios")
    print("Compasso | início | energia")
    for c in compassos:
        m, s = divmod(c["inicio"], 60)
        print(f"{c['n']:>4} | {int(m)}:{s:05.2f} | {'#' * int(c['energia'] * 20)}")
    print("Silêncios:", silencios)
    print("Mapa salvo em", os.path.join(saida, "mapa.json"))


if __name__ == "__main__":
    main()
