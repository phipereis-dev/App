# Mixagem e música: 4 clipes do Bita × o nosso "Polo Gelado"

Medido nos áudios dos vídeos de 360p que o usuário enviou (dez/2026). Os arquivos não estão no repositório.
- Loudness: ffmpeg `ebur128`.
- O resto: librosa.
  - BPM: `beat_track`.
  - Tom: croma com o perfil Krumhansl.
  - Largura do estéreo: RMS do lado ÷ RMS do meio.
  - Peso de cada faixa de frequência: % da energia.
  - Harmônico ÷ percussivo: HPSS.

| | Fazendinha | Safári | Fundo do Mar | Me Pegar | **Polo Gelado (nosso)** |
|---|---|---|---|---|---|
| Duração | 2:14 | 3:03 | 2:28 | 2:40 | **2:04** |
| BPM | 99 | 86 (sentido 172) | 92 | 99 | **112** |
| Tom | Mi maior | Fá# menor | Fá# maior | Fá# maior | **Sol maior** |
| Loudness (LUFS) | −12,7 | −8,3 | −6,8 | −11,0 | **−14,5** |
| Variação (LRA) | 2,6 | 2,3 | 1,2 | 1,7 | 2,4 |
| Largura estéreo | 0,12 | 0,24 | 0,12 | 0,25 | 0,27 |
| Grave 20–120 Hz | 28% | 43% | 19% | 39% | **23%** |
| Corpo 120–400 Hz | 47% | 31% | 50% | 36% | **23%** |
| Voz/meio 400–2k | 22% | 22% | 27% | 15% | **47%** |
| Presença 2–6k | 2,4% | 3,1% | 2,6% | 8,8% | 5,9% |
| Harmônico ÷ percussivo | 4,3 | 2,0 | 5,4 | 1,9 | 1,2 |

## O que os números dizem
1. **O Bita é grave e encorpado.** Grave + corpo somam de 70% a 80% da energia. No nosso, somam 46%, e a voz e o meio sozinhos têm 47%. A nossa música soa mais "fina" e com mais voz na frente. Para criança, voz clara é bom, mas falta baixo e calor.
2. **O Bita é mais alto** (de −7 a −13 LUFS). O YouTube abaixa tudo para cerca de −14, então no YouTube isso quase não muda nada. No TikTok e no alto-falante do celular, um master mais quente ajuda.
3. **A dinâmica é bem plana em todos** (LRA de 1 a 3): a música fica no mesmo nível do começo ao fim. O nosso já está assim.
4. **O estéreo do Bita é estreito** (0,12 a 0,25): quase tudo no centro, bom para celular e TV. O nosso (0,27) está parecido.
5. **Andamento:** o Bita fica entre 86 e 99 BPM (média de ~94). O canal usa 112, um pouco mais animado. Só se muda isso numa música calma.
6. **Tom:** quase tudo em Fá# ou Mi, que são tons médios e confortáveis para criança cantar junto. O nosso Sol maior está na mesma região.
7. **Harmônico × percussivo:** as músicas de passeio (Fazendinha, Fundo do Mar) têm mais instrumento "cantando" (cordas, sopros, teclado). As de movimento (Safári, Pegar) têm mais percussão. O nosso é o mais percussivo de todos.

## Para o Tio Cartola
- **Na montagem (sem mudar a voz):** um master leve:
  - +3 a +4 dB nos graves (≈100 Hz);
  - +2 dB no corpo (≈250 Hz);
  - limitador e loudness em torno de −11 LUFS.

  Assim o som fica mais "quente", como o do Bita. Precisa da aprovação do usuário de ouvido.
- O prompt do Flow Music continua o mesmo (é a voz aprovada).
