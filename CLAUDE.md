# Canal Tio Cartola: clipes musicais infantis

## Como trabalhar neste repositório
- **Sempre use a skill do projeto `tio-cartola`** (`.claude/skills/tio-cartola/`) para criar música, fichas, prompts de animação e para editar.
- Análise das 3 referências (Galinha Pintadinha "O Elefante", Bita e os Animais "Fazendinha" e "Safári"): `analise/analise-referencias.md`. A média de BPM das referências é 88, mas o **padrão do canal é 112 BPM** (estilo musical aprovado, logo abaixo).
- Músicas em `musicas/<NN-nome>/` (`letra.md`, `estado.md`, `versos.json`, `cenas.md`, `edl.json`). Personagens fixos em `personagens/`.
- Regra de ouro: **a imagem mostra o que a letra canta, no mesmo verso**, e a troca acontece no início da frase cantada.
- O repositório é **público**: não fazer commit de quadros, áudio ou vídeo das referências.
- Os arquivos de mídia do canal (`audio/`, `cenas/`, `referencias/`, `montagem/monta.py`) **ainda não estão neste repositório**. Peça ao usuário quando precisar deles.

Este arquivo traz todo o contexto do projeto, vindo da conversa no app Claude (dezembro de 2026). Leia antes de qualquer tarefa.

## O projeto

- Canal infantil de **clipes musicais** com a pegada do Mundo Bita e da Galinha Pintadinha: músicas alegres e educativas, animais, natureza e cores fortes. **Não é cópia**: personagens, nomes e visual são 100% originais.
- Plano futuro: episódios de **23 minutos**, juntando vários clipes com vinhetas entre eles.
- Ferramentas do usuário:
  - **Google Flow** (Veo): gera as cenas de vídeo, usando imagens de referência como "Ingredients"
  - **Flow Music**: gera as músicas
  - **CapCut**: edição manual no celular
- O Claude escreve as letras, os prompts, os roteiros, e faz a edição e montagem dos vídeos.
- O usuário fala português do Brasil e usa o celular (Android). Respostas curtas e diretas.

## Nome do canal (decidido: Tio Cartola)

- O personagem se chama **Tio Cartola**, e o canal deve ter o mesmo nome. Foi escolhido depois de descartar "Mestre Cartola" e "Tio Bento" (o Bento e Totó é um canal infantil gigante e o nome conflitaria).
- ✅ **Decidido (dez/2026):** o canal se chama **Tio Cartola**. A vinheta antiga "Tremendão" (`audio/Tremendao_vinheta.mp3`), que termina com "…no Tremendão!", **não será usada**: a vinheta deve ser gerada de novo com "Tio Cartola".

## Personagem: Tio Cartola

Homem bem alto e magro, excêntrico e mágico, com cabelo cacheado castanho-escuro volumoso. Usa:

- **Cartola mágica:** azul-petróleo, alta, com remendos (rosa, amarelo e roxo), faixa dourada com estrelinhas e uma pena colorida. É o diferencial do personagem e o **logo do canal**.
- **Roupa:** fraque roxo com remendos, colete mostarda, gravata-borboleta azul-petróleo de bolinhas, cachecol listrado de vermelho e branco, calça oliva, meias listradas coloridas e botas marrons.
- **Violãozinho de madeira:** sempre com ele.

Referências na pasta `referencias/`:

- `ficha_tio_cartola_2D.jpg` (ainda com o título antigo "Mestre Cartola")
- `cartola_logo.jpg`

### Regras que evitam erros no Flow (aprendidas na prática)

1. **A cartola nunca sai da cabeça.** Quando ele tira a cartola, o Flow duplica o chapéu (um na cabeça e outro na mão) ou deixa o personagem careca.
2. **Sempre descrever o cabelo cacheado.** Sem isso, ele sai careca.
3. **Boca sempre fechada.** O Flow não ouve a música, então a boca nunca sincroniza. Ele sorri, toca, dança e acena, mas nunca canta.
4. Nas cenas sem ele, escrever "No humans, animals only". Senão, o Flow inventa uma pessoa.
5. Escrever "no trees". O Flow põe pinheiros no Polo Sul.
6. Contra o efeito de "PNG parado": "Smooth, lively, fluid full-body animation, constant motion, not static".
7. Na cena do gorro, o gorro deve aparecer **na mão, num estalo de dedos** (e não saindo da cartola), e ser "normal-sized".
8. Uma ficha nova, com a cabeça sem a cartola mostrando o cabelo e só expressões de boca fechada, foi pedida pra evitar a calvície e o canto. Confirmar com o usuário se ele já gerou essa ficha.

### Início padrão de todo prompt com ele

```
Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf,
```

### Final padrão de todo prompt com ele

```
His mouth stays closed with a gentle happy smile the whole time, he is not singing and not talking. No dialogue, no speech, no singing.
```

## Estilo visual

> **ATUALIZADO (dez/2026): o usuário pediu a estética aquarela, com as cores de fundo e o traço do Mundo Bita.** Vale a partir de "Polo Gelado". "Amigos do Polo" fica como está, em 2D liso.
> - Personagens com contorno fino marrom-escuro e sombra suave.
> - Fundos pintados em aquarela, com degradês suaves e textura de papel.
> - Paleta quente: amarelo-ouro, laranja, rosa-magenta, lilás e turquesa.
> - Sufixo novo das cenas:
>   ```
>   Cute children's cartoon, characters with thin soft dark brown outlines and gentle cel shading, rounded friendly shapes, over a soft watercolor-painted background with smooth dreamy gradients and light paper texture, warm vibrant palette of golden yellow, orange, magenta pink, lilac and turquoise, soft glowing light, preschool music video style
>   ```
> - Nunca escrever "Mundo Bita" nem nome de marca no prompt: descrever o estilo.

### Estilo antigo (2D simples, usado em "Amigos do Polo")

Sufixo de estilo de todos os prompts:

```
Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines, preschool music video style
```

- Antes, o estilo era aquarela de livro ilustrado. Foi abandonado e não deve ser misturado com o 2D.
- Gerar sempre em **16:9**. O Flow entrega em 640×360, e na montagem o vídeo é ampliado pra 1280×720 com lanczos.

## Estilo musical padrão do canal (aprovado pelo usuário)

O usuário quer **a mesma voz em todas as músicas**: a de "Amigos do Polo". O prompt de estilo deve ser usado **sem mudar nada**. Atualizado em dez/2026 a pedido do usuário: a parte da voz ficou igual, e o final ganhou o som grave e encorpado medido nas referências (ver `analise/mixagem-referencias.md`):

```
Upbeat Brazilian children's song, playful sing-along pop, ukulele, marimba, xylophone, light percussion, hand claps, fun male lead vocal with kids' choir on the chorus and call-and-response on the questions, around 112 BPM, major key, adventurous and joyful, very catchy, Brazilian Portuguese, warm full mix with a round bouncy bass line and a deep soft kick drum, rich warm low-mids, cozy full sound, lead vocal clear and centered, polished kids TV production
```

- O usuário gerou a música a 110 BPM, mas prefere 112. A análise da faixa deu **112,35 BPM**.
- Receita das letras que funcionou:
  - Refrão que convida pra uma viagem
  - Perguntas curiosas sobre cada bicho, no formato "Quem…? É o…!"
  - Onomatopeias que grudam (brr, glub, fiu, plof)
  - Frases curtas e rimas simples
- Fluxo de trabalho: o Claude escreve a letra marcada com [Refrão], [Verso] e [Ponte]. O usuário gera no Flow Music, 2 ou 3 versões, e escolhe uma.

## Música 1: "Amigos do Polo" (título no Flow Music; a letra se chama "Lá no Polo Sul")

Arquivo: `audio/Amigos_do_Polo.mp3`, com 2:58 de duração.

```
[Refrão]
Vem, vem, vem, põe o gorro e vem comigo
Lá no Polo Sul cada bicho é um amigo
Brr, brr, brr, que friozinho bom
Cada um tem seu jeito, cada um tem seu som

[Verso 1]
Quem anda de terno sem ir trabalhar?
É o pinguim, que adora escorregar
E quem tem bigode e dorme no chão gelado?
É a foca gordinha, deitada de lado

[Refrão]

[Verso 2]
Quem é que solta água igual chafariz?
É a baleia, grandona e feliz
E lá no alto, quem voa sem cansar?
O albatroz, que abre as asas pra planar

[Ponte]
Glub, glub, lá no mar
Fiu, fiu, vento a soprar
Plof, plof, no gelo vou pular
Brr, brr, hora de voltar

[Refrão final 2x]
```

### Tempos

- **O canto começa em 0:05.** Esse tempo foi confirmado pelo usuário.
- 1 compasso tem 2,136 s.
- Pela análise, cada parte (4 versos) tem 8 compassos, ou 17,09 s.
- Seções estimadas:
  - Refrão 1: 4,9–22,0
  - Verso 1: 22,0–39,1
  - Refrão: 39,1–56,1
  - Verso 2: 56,1–73,2
  - Ponte: 73,2–90,3
  - Refrão 2x: 90,3–124,5
  - Instrumental ou final: 124,5–171,6
- ⚠️ **Esses tempos não foram confirmados.** O usuário reclamou que os bichos não batiam com a letra (o trecho do pinguim, por exemplo, dura mais de 8 s). Pra sincronizar de verdade, falta o tempo exato de cada verso, vindo do usuário (pelo CapCut) ou de uma transcrição com tempo por palavra.

## Outra letra escrita: "Gotinha de Chuva"

Música suave sobre o ciclo da água, com estilo de 85 BPM. Ainda não foi gerada.

```
[Intro] Plic... plic... ploc...
[Refrão]
Plic, plic, ploc, lá vem a gotinha
Dançando no telhado, tão pequenininha
Plic, plic, ploc, molha o jardim
E a florzinha sorri pra mim
[Verso 1]
Lá no céu, a nuvem branquinha
Foi juntando água devagarinho
Ficou pesada, cinza e cheinha
E soltou a chuva pelo caminho
[Verso 2]
A gotinha cai no rio e vai passear
Desce a correnteza até chegar no mar
Vem o sol quentinho e faz ela subir
Vira nuvem outra vez pra de novo cair
[Ponte]
Sobe e desce, vai e vem
A água viaja tão bem
Cada gota é um presente
Vamos cuidar dela, gente
[Refrão final 2x]
[Outro] Plic... plic... ploc...
```

## Formato do clipe (decisão do usuário)

- **Clipe "neutro" estilo "Upa Cavalinho"**: o Tio Cartola aparece passeando de um jeito diferente em cada cena (trenó, baleia, balão…), sem cantar.
- Nos versos, a cena deve mostrar o bicho de que a letra está falando (pinguim, foca, baleia, albatroz). O usuário cobra isso.
- Na montagem:
  - Cortes na batida
  - Transições suaves (fade de 0,3 s)
  - **Nunca repetir pedaços de uma mesma cena em sequência**: isso causou um "glitch" que o usuário detestou
  - Cenas passando inteiras e um pouco mais lentas (até uns 10%, e 25% nas de 7 s) pra preencher 4 compassos (8,544 s)
- A letra na tela, palavra por palavra, em amarelo e branco com contorno preto, ainda não foi feita. O usuário pode fazer pela letra automática do CapCut.

## Cenas geradas (pasta `cenas/`)

Todas no estilo 2D.

| Arquivo | Conteúdo |
|---|---|
| cena01.mp4 | Abertura: o Tio Cartola numa vila nevada, faíscas da cartola (fim usado como encerramento antigo) |
| cena02.mp4 | Chegada no Polo Sul |
| gorro_v2.mp4 | Gorro aparecendo num estalo, girando no dedo (versão final) |
| gorro_v1.mp4 | Gorro, versão anterior (gorro gigante, troca de lado) |
| brr.mp4 | Tremendo de frio, de boca fechada |
| cena05.mp4 | Pinguim andando e escorregando de barriga |
| cena06.mp4 | Foca dormindo e rolando |
| a01_treno_pinguins.mp4 … a12_aurora.mp4 | 12 aventuras: trenó de pinguins, baleia, albatroz, patinação, trenó com a foca, balão, barquinho, boneco de neve, surfe, trenzinho de dança, bolinha de neve, aurora |
| N1_paisagem / N1b_paisagem | Paisagem neutra |
| N2_pinguins | Fila de pinguins (meio parada) |
| N3_flocos | Flocos e notas musicais (ótima pra transição) |
| N4_baleia | Cauda da baleia |
| N5_danca | Pinguim, foca e baleia dançando |
| encerramento.mp4 | Tio Cartola piscando com faíscas. Tem faixas escuras: usar crop=590:332:25:14 |
| abertura_A_cartola.mp4 | Vinheta: a cartola cai num arco-íris e solta os bichinhos |

Arquivos que não devem ser usados: `cena03.mp4` e `cena04.mp4` antigos (nesses ele abre a boca) e `cena03_boca_aberta.mp4`.

## Última montagem aprovada como base (v4): ordem

| Início | Cena |
|---|---|
| 0:00 | cena01 (a partir de 2 s) |
| 4,9 | gorro_v2 |
| 13,4 | brr |
| 22,0 | cena05 (pinguim) |
| 30,5 | cena06 (foca) |
| 39,1 | a01 trenó de pinguins |
| 47,6 | N5 dança |
| 56,1 | a02 baleia |
| 64,7 | a03 albatroz |
| 73,2 | N4 cauda da baleia |
| 81,8 | a09 surfe |
| 90,3 | a04 patinação |
| 98,9 | a05 trenó com a foca |
| 107,4 | a06 balão |
| 116,0 | a07 barco |
| 124,5 | a08 boneco de neve |
| 133,0 | a10 trenzinho |
| 141,6 | a11 bolinha de neve |
| 150,1 | N2 pinguins |
| 158,7 | a12 aurora |
| 167,2 | encerramento |
| 171,6 | fim |

O script `montagem/monta.py` reproduz essa versão. Ajuste os caminhos antes de rodar.

## Abertura do canal (vinheta)

- **Cena A** (pronta): a cartola cai, quica e solta os bichinhos.
- **Cena B** (substituída): a abertura nova segue o padrão rápido das referências, com 4 s, arte-chave e animação (ver `canal/identidade-visual.md`, seção 4).

```
On a bright colorful background with soft rainbow swirls, music notes and golden stars spinning around, Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf, jumps into the center of the screen in a burst of golden sparkles holding his small wooden guitar, lands with a bouncy pose, strums the guitar once and winks at the camera. His curly hair and scarf bounce with the movement. Empty space at the bottom of the screen for the title. Fast, energetic, fluid animation, constant motion, not static. His mouth stays closed with a gentle happy smile, he is not singing and not talking. No dialogue, no speech. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines, fun kids TV show intro
```

- **Vinheta "Tremendão" (descartada, o canal é Tio Cartola):** tem 18 s e 112 BPM. A letra:

```
[Verse] Basta você imaginar / Pra viajar / Abra os olhos pra ver / Vem se divertir e aprender
[Chorus] É hora de se aventurar no Tremendão!
```

- Versão curta de 10 s (`audio/vinheta_curta.wav`):
  - Trecho 0–4,95 s + trecho 11,40–17,0 s, com acrossfade de 0,1 s e fade-out no fim
  - Os pontos de corte foram escolhidos pela análise, sem ouvir. Confirmar com o usuário.
- Proposta alternativa de vinheta: letra "Abre a cartola, vem ver o que tem! Tio Cartola!", com o estilo:

```
Short 8-second kids TV show intro jingle, cheerful and magical, ukulele, glockenspiel, hand claps, sparkle sound effects, fun male voice with kids' choir shouting the name at the end, 112 BPM, major key, very catchy, Brazilian Portuguese
```

## Lições técnicas de edição (ffmpeg)

- **Sempre exportar** com `-c:v libx264 -profile:v main -level 3.1 -pix_fmt yuv420p -c:a aac -ar 44100 -ac 2 -movflags +faststart`. O `xfade` sozinho gerou yuv444p, que não toca no celular Android do usuário.
- Pôr `format=yuv420p` depois de cada `xfade`.
- Na análise de áudio, o librosa funcionou. O Whisper e o Hugging Face estavam bloqueados no ambiente antigo, e no seu computador podem funcionar. Uma transcrição com tempo por palavra resolveria a sincronia e a legenda.

## Prompts das fichas de referência (2D)

**Ficha nova do Tio Cartola** (gerada usando a ficha antiga como referência):

```
Character sheet, plain white background. Top row: front view, side view and back view of Tio Cartola, a very tall and thin whimsical man, wearing his tall teal patchwork top hat with a golden band of little stars and a colorful feather, big curly dark brown hair puffing out on the sides and back under the hat. Purple patchwork tailcoat, mustard yellow vest, teal polka-dot bow tie, red and white striped scarf, olive pants, rainbow striped socks, brown boots, small wooden acoustic guitar. Bottom row: one head view WITHOUT the hat showing his full head of big fluffy curly dark brown hair (not bald), plus 3 facial expressions all with the mouth CLOSED: gentle smile, winking with closed smile, happy with eyes closed and closed smile. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines
```

**Ficha do Tio Cartola no estilo aquarela** (dez/2026, para as músicas novas; usar a ficha antiga como Ingredient):

```
Character sheet, soft warm cream paper background. Top row: front view, side view and back view of Tio Cartola, a very tall and thin whimsical man, wearing his tall teal patchwork top hat (pink, yellow and purple patches) with a golden band of little stars and a colorful feather, big curly dark brown hair puffing out on the sides and back under the hat. Purple patchwork tailcoat, mustard yellow vest, teal polka-dot bow tie, red and white striped scarf, olive pants, rainbow striped socks, brown boots, small wooden acoustic guitar. Bottom row: one head view WITHOUT the hat showing his full head of big fluffy curly dark brown hair (not bald), plus 3 facial expressions all with the mouth CLOSED: gentle smile, winking with closed smile, happy with eyes closed and closed smile. Same character design as the reference image. Cute children's cartoon, thin soft dark brown outlines, gentle cel shading, rounded friendly shapes, warm vibrant colors, light watercolor texture
```

**Cenário do Polo Sul:**

```
Wide background illustration, no characters. A cheerful Antarctic landscape: smooth white snow fields, rounded light blue icebergs, calm bright blue sea with small floating ice floes, soft snowy hills, bright light blue sky with a few round fluffy clouds and a small smiling sun, gentle snowflakes. No trees. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines, cute and friendly, preschool music video style
```

- **Animais:** pinguim, foca, baleia, albatroz e o gorro listrado (vermelho, amarelo e azul, com pompom amarelo). Cada um tem uma ficha "character sheet" no mesmo estilo, com olhos ovais brilhantes e bochechas rosadas.
- Máximo de 3 referências (Ingredients) por cena no Flow.

## Pendências

1. ~~Decidir o nome do canal~~ Decidido: **Tio Cartola**. Jingle novo recebido (`midia/audio/jingle_tio_cartola.mp3`, 16,5 s, 112 BPM, "…no Tio Cartola" em 13,5 s). Vinhetas montadas por `canal/vinheta.py`: completa (16,4 s, para episódios) e curta (5 s, para clipes).
2. Gerar a Cena B da abertura e montar a abertura com o letreiro.
3. ~~Pegar o tempo exato de cada verso de "Amigos do Polo"~~ Feito: `musicas/01-amigos-do-polo/versos.json` (Whisper). A edição **v8 foi aprovada** (bichos no verso certo + legenda com bolinha).
4. ~~Colocar a letra na tela.~~ Feito: legenda com bolinha pulando por sílaba (`ferramentas/bolinha.py`, `"bolinha": true`).
5. Melhorar a resolução (o Flow entrega em 640×360). Ver se o Flow tem upscale ou download em 1080p.
6. Criar a próxima música no mesmo estilo e voz (próximos destinos de viagem: fundo do mar, fazenda, floresta, dinossauros…).
