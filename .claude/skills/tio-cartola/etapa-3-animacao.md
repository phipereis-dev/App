# Etapa 3: Prompts de animação (um clipe por verso)

Entrada: as fichas aprovadas e o `versos.json`. Saída: `musicas/<NN-nome>/cenas.md`, com uma tabela-resumo e um prompt por cena.

O que deixa a edição fluida **se planeja aqui**: cada clipe já nasce sabendo como sai do anterior e como entra no próximo.

## Regras
1. **1 cena = 1 verso.** Juntar 2 versos só quando a ação for contínua (por exemplo, a ponte inteira num plano longo).
2. **Duração do clipe** = duração do verso + **0,5 s de sobra em cada ponta** (a "alça" para a transição). Arredonde para a duração que o gerador aceita (5 s, 10 s…). Sobra é melhor que falta.
3. **A ação principal cai na batida.** Diga no prompt em que segundo ela acontece (por exemplo, "the duck jumps out at 0.6s"). As batidas do verso saem do `mapa.json`.
4. **Encadeamento:** a pose, a posição e o movimento **finais** da cena N combinam com o **início** da cena N+1. Anote os dois na tabela.
   - Mesmo personagem em cenas seguidas: termina e começa na mesma pose e no mesmo lado da tela.
   - Troca de cenário: use uma **transição desenhada** (ver abaixo), nunca uma troca crua.
   - **Direção do movimento:** se a câmera ou o personagem vai para a direita no fim de uma cena, a próxima começa indo para a direita.
5. **Câmera sempre viva**, mas suave: zoom lento, pan curto ou leve flutuação. Câmera parada só no refrão (a banda dança).
6. **Close extremo** quando o verso fala de uma parte ou de um detalhe.
7. **Sem texto na imagem.** Legenda e onomatopeia entram na edição.

## Transições desenhadas (para pôr no prompt)
| Nome | Quando usar | Como pedir |
|---|---|---|
| **Entrada na cartola** (marca do canal) | sair do palco para um bicho novo | fim da cena: "camera pushes into the dark opening of the magic top hat until the screen is black". Início da próxima: "starts on black and the character bursts out of the hat opening toward camera" |
| **Match de forma** | cenários diferentes com forma parecida | terminar num círculo (sol, bolha, olho) e começar no mesmo círculo |
| **Chicote (whip pan)** | ritmo rápido, refrão C | "fast whip pan to the right with motion blur" no fim e "whip pan arriving from the left" no início |
| **Passagem pela frente** | troca dentro do mesmo cenário | um personagem ou objeto passa bem perto da câmera e cobre a tela |
| **Zoom no detalhe** | close extremo | "slow push-in to extreme close-up of <detalhe>" |
| **Segura e revela** | revelação da virada | plano parado, depois "camera tilts up quickly to reveal…" exatamente no acento |

## Modelo de prompt (em inglês)
```
[Cena NN · verso: "<texto>" · duração: X s · batidas em: 0.5, 1.2, 1.9 s]
Reference images: <fichas usadas>.
Start: <pose/posição/câmera inicial, igual ao fim da cena anterior>.
Action: <ação principal, no segundo Y>, <ação secundária: dança no ritmo de 88 BPM>.
Camera: <movimento, velocidade>.
End: <pose/posição/câmera final, que prepara a próxima cena>.
Style: children's 2D cartoon, thick outlines, bold flat colors, smooth 24fps animation, squash and stretch, expressive faces, same design as reference sheets.
Avoid: text, logos, extra characters, design changes, distorted faces, sudden camera jumps.
```

## Tabela-resumo (no topo de `cenas.md`)
| Cena | Verso | Início (s) | Fim (s) | Duração do clipe | Entra com | Sai com | Personagens | Cenário |
|---|---|---|---|---|---|---|---|---|

Nomeie os arquivos que a pessoa vai gerar como `cena_NN.mp4`. A edição depende desse nome.

## Gerador usado: Google Flow (Veo)
A pessoa gera os clipes no **Flow** (labs.google/flow). Adapte os prompts assim:

- **Duração fixa de 8 s por clipe.** A 88 BPM, um verso dura 2,73 s e dois versos 5,45 s. Então **1 clipe = 2 versos do mesmo assunto + alças** (cabe nos 8 s). A edição usa só o trecho certo. Exceção: um clipe só para um verso de acento (revelação, susto).
- **Personagem igual em todos os clipes:** use **"Ingredientes para vídeo"** com as imagens das fichas aprovadas (personagem e cenário) como ingredientes. Não descreva o personagem de um jeito diferente do que está na ficha.
- **Emenda perfeita:** use **"Frames para vídeo"**. O **quadro final** de um clipe vira o **quadro inicial** do próximo (exporte o último quadro com FFmpeg e envie). É a melhor forma de a edição não parecer cortada.
- **Estender:** a ponte (plano longo de suspense) pode ser feita com **Estender** a partir do clipe anterior.
- **Áudio do Veo:** o Flow gera som junto. Peça sempre **"no music, no dialogue, no singing"**. Só efeitos de ambiente, se for o caso. Na edição o áudio do clipe é descartado e fica só a música.
- **Sem texto:** termine o prompt com "no text, no subtitles, no logos". O Veo às vezes escreve na tela.
- **Proporção:** 16:9 (paisagem). Para o corte vertical, a edição recorta o centro, então **mantenha o personagem no terço central** (escreva "character centered" no prompt).
- **Prompt em inglês**, no formato do modelo acima. Inclua o estilo completo em todo prompt, porque o Flow não "lembra" o estilo entre gerações.
- **Nome dos arquivos ao baixar:** `cena_NN.mp4` (NN = número da cena na tabela).

Modelo para o Flow:
```
[Ingredients: <ficha personagem>, <ficha cenário>]
Children's 2D cartoon music video shot, 8 seconds, 16:9, character centered.
0–1s: <início, igual ao fim do clipe anterior>.
1–4s: <ação do verso 1, ação principal em ~X s, dancing to an 88 BPM beat>.
4–7s: <ação do verso 2>.
7–8s: <final que prepara a próxima cena / transição desenhada>.
Camera: <movimento suave>.
Style: thick dark outlines, bold saturated flat colors, soft cel shading, big expressive eyes, squash and stretch, smooth animation, same design as the ingredient images.
Audio: no music, no dialogue, no singing.
No text, no subtitles, no logos.
```
