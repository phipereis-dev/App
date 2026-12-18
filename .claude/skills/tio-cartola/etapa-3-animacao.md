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
Action: <ação principal, no segundo Y>, <ação secundária: dança no ritmo de 112 BPM>.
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
Os clipes são gerados no **Flow**. O **"Ingredients"** aceita no máximo **3 imagens de referência** por cena.

**Regras aprendidas na prática (obrigatórias):**
1. **A cartola nunca sai da cabeça.** Senão o Flow duplica o chapéu ou deixa o Tio careca. Coisas mágicas aparecem **num estalo de dedos** ou em **faíscas que saem do topo da cartola** (com ela na cabeça), nunca tirando a cartola.
2. **Sempre descrever o cabelo cacheado.** Sem isso, ele sai careca.
3. **Boca sempre fechada.** Ele nunca canta nem fala.
4. Cenas sem ele: **"No humans, animals only"**.
5. Cenário sem árvores (neve, mar, céu): escrever **"no trees"**.
6. Contra o efeito de "PNG parado": **"Smooth, lively, fluid full-body animation, constant motion, not static"**.
7. Objetos em tamanho normal: escrever **"normal-sized"**.

**Começo de todo prompt com ele:**
```
Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf,
```
**Fim de todo prompt com ele:**
```
His mouth stays closed with a gentle happy smile the whole time, he is not singing and not talking. No dialogue, no speech, no singing.
```
**Sufixo de estilo (todo prompt):**
```
Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines, preschool music video style
```

**Duração e encaixe:** o Flow gera clipes de ~8 s. A 112 BPM, 1 verso ≈ 4,3 s e 2 versos ≈ 8,5 s (4 compassos = 8,544 s). Então **1 clipe = 2 versos do mesmo bicho**: a cena passa inteira, ~7% mais lenta, e preenche os 4 compassos. Quando os 2 versos falam de bichos diferentes ("Quem…? É o pinguim / Quem…? É a foca"), faça **1 clipe por bicho** (4,3 s cada) e use só o melhor trecho, sem repetir pedaço.

**Emenda sem cara de corte:** use **"Frames to video"**. O último quadro de um clipe vira o primeiro do próximo (extraio com FFmpeg).

**Áudio do Veo:** o som do clipe é descartado na montagem. Mesmo assim, peça "no music".

**Nome dos arquivos ao baixar:** `cena_NN.mp4`, com NN = número na tabela de `cenas.md`.

**Modelo de prompt para o Flow:**
```
[Ingredients (máx. 3): ficha do Tio Cartola, ficha do bicho, cenário]
<Começo padrão do Tio Cartola, se ele aparece> <ação do verso, com o bicho que a letra cita fazendo o que a letra diz>, <ação secundária: dançando no ritmo>, <câmera: movimento suave>, ending with <pose final que prepara a próxima cena>.
Smooth, lively, fluid full-body animation, constant motion, not static. <"No humans, animals only" se ele não aparece> <"no trees" se for o caso> No text, no subtitles, no music.
<Fim padrão do Tio Cartola, se ele aparece>
Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines, preschool music video style
```

## Variedade de cenário (pedido do usuário, ver `analise/cenarios-referencias.md`)
Misture **tipos de plano** e nunca use o mesmo tipo duas vezes seguidas:
1. **Cenário completo** (o lugar da viagem).
2. **Fundo de raios coloridos** com o bicho ou o Tio dançando. Trecho de prompt: `on a plain bright background with big soft radiating sunburst rays in golden yellow and magenta pink`.
3. **Fundo de textura que combina com o bicho:** pele de onça atrás da onça, penas coloridas atrás da arara, ondas atrás do boto. Trecho: `on a flat background filled with a soft colorful <pattern> pattern texture`.
4. **Close gigante do rosto** na palavra forte do verso.
5. **Cartão de nome:** o bicho e o nome dele em letras grandes. O texto entra na montagem, não no Flow.
6. **Silhueta** em fundo de 2 cores, para transição ou suspense.
7. **Piada desenhada:** o 4º verso mostrado ao pé da letra.
8. **Ponto de vista ou objeto:** o mapa, o binóculo, de dentro do barco.

Também conta:
- variar a hora do dia (manhã, pôr do sol, noite);
- dar vida a objetos (sol com rosto, flor dançando);
- o refrão sempre na mesma cena-âncora, com enquadramento diferente a cada volta.

Mais ou menos metade cenário completo e metade dos outros tipos.
