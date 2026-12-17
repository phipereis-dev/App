# Etapa 4: Edição sincronizada e fluida

Entrada: os clipes `cena_NN.mp4`, a música, o `versos.json` e o `cenas.md`. Saída: `renders/<nome>_v01.mp4` em 16:9 1280×720 (Main 3.1, yuv420p, AAC 44,1 kHz estéreo, faststart: toca no Android) e o corte vertical do refrão.

Meta: **o vídeo conta exatamente o que a música canta, verso por verso**, e a troca de imagem nunca parece um corte de clipe. Ela parece a câmera ou o desenho seguindo a música.

## 1. Preparar
1. Rode `ferramentas/mapa_musica.py` na música (se ainda não rodou) e confira o `versos.json`, verso por verso. **O tempo de cada verso é a lei da edição.**
2. Confira cada clipe com `ffprobe`: duração, fps e resolução. Gere uma folha de quadros por clipe (`fps=2,tile`) e olhe:
   - o clipe mostra o que o verso diz? Se não mostrar, **pare e peça para gerar de novo**. Nunca cubra um verso com uma imagem de outro assunto;
   - em que segundo acontece a ação principal (pulo, susto, palma)?
   - como o clipe começa e como termina (pose, lado, movimento)?
   - há defeitos (rosto deformado, mudança de design, texto)? Pule esse trecho escolhendo outra `entrada`.

## 2. Montar a lista de planos (`edl.json`)
Uma entrada por verso, com `inicio` e `fim` iguais aos do verso: o `fim` de um verso é o `inicio` do próximo, sem buracos.

**Sincronia (igual às referências):**
- A troca de plano acontece no **início da frase cantada** (±1 quadro). A transição é centrada nesse ponto, e a `montar.py` já faz isso.
- Escolha a `entrada` do clipe para que a **ação principal caia numa batida** do verso (as batidas estão no `mapa.json`). Conta: `entrada = segundo_da_ação_no_clipe − (batida − inicio_do_verso)`.
- Ajuste a `velocidade` (0,85–1,15) quando a ação estiver um pouco fora do ritmo. Fora dessa faixa, a animação fica estranha.
- Palavra gritada ou acento (ROOOAR!, EM CIMA!) recebe **corte seco exatamente no acento**, com zoom de 1,00 para 1,08 em 0,2 s ou um chacoalhão.

**Fluidez (sem parecer vários clipes cortados):**
| Situação | Transição | Duração |
|---|---|---|
| Mesmo cenário, mesmo personagem | `corte`, só se a pose bate; senão `dissolve` | 1 quadro / 0,2 s |
| Palco → bicho novo (saiu da cartola) | `cartola` | 0,4–0,5 s |
| Troca de cenário em estrofe | `dissolve` ou `deslize` na direção do movimento | 0,3–0,4 s |
| Refrão C, partes rápidas | `chicote` | 0,25 s |
| Revelação, acento, susto | `corte` | 1 quadro |
| Ponte (suspense) | um plano longo, `zoom` lento de 1,00 a 1,15 | — |
| Fim | `branco` ou `cartola` para o logo | 0,5 s |

- **Câmera sempre viva:** todo plano parado ganha um `zoom` sutil (1,00→1,04) ou um `deslize` de 20–60 px. Alterne a direção entre planos vizinhos, sem repetir o mesmo movimento duas vezes seguidas.
- **Continuidade de direção:** se o plano termina indo para a direita, o próximo começa indo para a direita (use `deslize`).
- **Nunca repita pedaços da mesma cena em sequência**: o usuário chama isso de "glitch" e detesta.
- **Cenas passam inteiras**, mais lentas se preciso para preencher o trecho: até ~10% (`velocidade` 0,9), e até 25% (0,8) nas de 7 s. Não acelere além de 1,1.
- **Não repita o mesmo clipe** em versos seguidos. Num refrão que volta, troque o enquadramento: o 1º geral, o 2º mais fechado, o 3º com a banda inteira.
- Varie o ritmo como as referências: estrofes com 1 plano por verso, ponte com um plano longo e refrão final com mais trocas (2 por verso, se houver material).

**Legendas e onomatopeias:**
- `legendas`: uma por verso, com o texto exato da letra. Entra no `inicio` do verso e sai 0,1 s antes do próximo.
- `onomatopeias`: QUÁ!, ZZZ, ROOOAR!, HOP! na batida em que o som acontece, perto do personagem e nunca em cima do rosto.

## 3. Renderizar e conferir
1. Renderize um rascunho: `python ferramentas/montar.py edl.json --rascunho` (640×360, rápido).
2. Confira antes de mostrar:
   - [ ] em 5 trocas escolhidas ao acaso, o quadro no tempo do verso já é o plano novo (ou o meio da transição);
   - [ ] nenhuma imagem fala de um assunto diferente do verso;
   - [ ] nenhum quadro preto ou congelado no meio (só no início, antes do primeiro verso, se a vinheta não tiver clipe);
   - [ ] as legendas batem com o canto;
   - [ ] o vídeo termina junto com a música.
3. Mostre o rascunho com uma lista curta: o que ficou bom e o que pode melhorar.
4. Depois do "ok", renderize a versão final (sem `--rascunho`) em `renders/<nome>_v01.mp4`. Ajustes geram `_v02`, nunca sobrescrevem.

## 4. Corte vertical (Shorts / Reels / TikTok)
- 30–60 s: o refrão, mais a revelação.
- Mesma EDL com `largura` 1080 e `altura` 1920. O recorte central automático da `montar.py` serve. Ajuste o `deslize` para manter o personagem no centro.
- Legenda um pouco mais alta (a interface do app cobre a parte de baixo).

## Aprendizados
Anote em `musicas/<NN-nome>/aprendizados.md` o que funcionou ou não (transição, velocidade, prompt que deu defeito). Releia antes da próxima música.
