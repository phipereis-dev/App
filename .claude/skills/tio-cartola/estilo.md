# Perfil de estilo: Tio Cartola

Duas fontes, nesta ordem de prioridade:
1. **O que o usuário já aprovou**, registrado no `CLAUDE.md` da raiz: personagem, estilo visual, prompt de música e regras do Flow. **Manda sempre.**
2. **A fórmula das referências**: análise de Galinha Pintadinha "O Elefante" e Bita "Fazendinha" e "Safári", em `analise/analise-referencias.md`. Serve para melhorar a letra, o ritmo e a edição, sem copiar nada.

## Música
- **Prompt de estilo aprovado, usado SEM MUDAR NADA** (mantém a mesma voz em todas as músicas; o final "warm full mix…" foi acrescentado em dez/2026 a pedido do usuário, para o som grave e encorpado das referências):
  ```
  Upbeat Brazilian children's song, playful sing-along pop, ukulele, marimba, xylophone, light percussion, hand claps, fun male lead vocal with kids' choir on the chorus and call-and-response on the questions, around 112 BPM, major key, adventurous and joyful, very catchy, Brazilian Portuguese, warm full mix with a round bouncy bass line and a deep soft kick drum, rich warm low-mids, cozy full sound, lead vocal clear and centered, polished kids TV production
  ```
- **Padrão do canal: 112 BPM.** 1 compasso = 2,14 s. **1 verso ≈ 2 compassos ≈ 4,3 s**. 4 versos = 8 compassos = 17,1 s.
  - A média das referências é 88 BPM. É só informação: se o usuário quiser uma música mais calma (como "Gotinha de Chuva", com 85 BPM), use um BPM menor só naquela música.
- Gerada no **Flow Music**, 2 ou 3 versões, e o usuário escolhe uma.
- Duração de 2:15 a 3:00.
- **Mixagem** (medida em 4 clipes do Bita, ver `analise/mixagem-referencias.md`): som grave e encorpado (graves + corpo = 70–80% da energia), estéreo estreito, dinâmica plana. Nossas faixas do Flow saem mais finas (voz/meio = 47%). Na montagem, master leve: +3 a 4 dB em 100 Hz, +2 dB em 250 Hz, limitador, cerca de −11 LUFS (só com aprovação do usuário).

## Letra
- Marcar as seções com `[Intro]`, `[Refrão]`, `[Verso 1]`, `[Ponte]`, `[Refrão final 2x]`, `[Outro]`.
- **Receita que já funcionou no canal:**
  - refrão que convida para uma viagem;
  - perguntas sobre cada bicho no formato "Quem…? É o…!";
  - onomatopeias (brr, glub, fiu, plof);
  - frases curtas e rimas simples.
- **Fórmula das referências, para somar:**
  - **um bicho ou tema por par de versos**, e uma **graça** (piada, exagero, consequência engraçada);
  - **enumeração com repetição** ("a boca é grande / o dente é grande…");
  - diminutivos e **palavras para gritar junto**;
  - **uma virada por música:** a ponte cria suspense e uma pausa antes da revelação;
  - **refrão B e refrão C** no final: o mesmo verso com o "enfeite" trocado ("é pequeno, é pequeno" e depois "yeah, yeah").
- **Molde de estrofe (tirado de "Viajar pelo Safári", ver `analise/letra-viajar-pelo-safari.md`):** linha 1 apresenta o bicho (pergunta, "Olha o…", "Dona…"); linha 2 curta com o traço famoso; linha 3 longa e corrida, que prepara; linha 4 remate engraçado rimando com a 2 (ABCB, rima de vogal serve). Uma graça diferente por bicho: dúvida, ironia, causa inventada, pedido mágico.
- **Molde passeio (de "Fundo do Mar", ver `analise/letra-fundo-do-mar.md`):** verso-âncora que abre cada bloco; uma família de rima dona da música (ex.: -ão); série "-inho / normal / -ão"; cor dobrada ("azul azulado"); bicho fazendo arte; desafio ou pergunta para a criança no fim do bloco.
- **Molde rotina (de "Fazendinha", ver `analise/letra-fazendinha.md`):** um momento do dia; os bichos "já" fizeram cada passo, então a criança também faz; rima tripla com a piada na terceira (cama/pijama/lama); trocadilho (manhã/manha); onomatopeia virando verbo (cocoricou); convite final.
- **Molde brincadeira (de "Eu Quero Ver Você Me Pegar", ver `analise/letra-eu-quero-ver-voce-me-pegar.md`):** a letra dá os comandos de um jogo; série de comparações ("rápido feito um gato / um jato"); trava-língua de 1 verso; ponte que manda descansar.
- **Nunca escrever indicação entre parênteses na letra** ("(pausa)", "(palmas)", "(som de mata)"): o Flow Music canta tudo. Em "Lá na Amazônia" ele cantou "som de mato e passarinhos" e "PAUSA!", e foi preciso cortar no áudio. A pausa se escreve com reticências ("é a… PREGUIÇA!"); os efeitos vão em `[Intro]` sem texto ou entram na montagem.
- **Cada verso precisa poder ser desenhado no Flow.** Se não dá para mostrar, reescreva. Lembre das regras do personagem (ele não canta, não tira a cartola).

## Formato do clipe (decisão do usuário)
- **Clipe "neutro", estilo "Upa Cavalinho":** o Tio Cartola passeia de um jeito diferente em cada cena (trenó, baleia, balão…). **Ele nunca canta**: boca fechada, sorri, toca o violãozinho, dança e acena.
- **Nos versos, a cena mostra o bicho de que a letra fala.** O usuário cobra isso.
- No refrão: o Tio Cartola e os bichos dançando, numa cena que se repete a cada refrão (cena-âncora, como a banda do Bita).

## Visual (atualizado em dez/2026: aquarela, a pedido do usuário)
- **Sufixo das cenas** (vale a partir de "Polo Gelado"):
  ```
  Cute children's cartoon, characters with thin soft dark brown outlines and gentle cel shading, rounded friendly shapes, over a soft watercolor-painted background with smooth dreamy gradients and light paper texture, warm vibrant palette of golden yellow, orange, magenta pink, lilac and turquoise, soft glowing light, preschool music video style
  ```
- **Fichas de personagem:** `Cute children's cartoon, thin soft dark brown outlines, gentle cel shading, rounded friendly shapes, warm vibrant colors`
- **Fichas de cenário:** `Soft watercolor-painted illustration with smooth dreamy gradients and light paper texture, warm vibrant palette of golden yellow, orange, magenta pink, lilac and turquoise, soft glowing light, cute and friendly children's picture book style`
- Inspiração (sem copiar e sem citar a marca no prompt): os fundos e o traço do Mundo Bita.
  - Céu em degradê rosa, lilás e azul.
  - Brilho radial quente e raios de sol.
  - Contorno fino escuro nos personagens.
- O estilo antigo, "Simple flat 2D vector cartoon…", fica só em "Amigos do Polo". Não misturar os dois no mesmo clipe.
- 16:9. O Flow entrega em 640×360, e a montagem amplia para 1280×720 com lanczos.
- **Personagem Tio Cartola:** homem alto e magro, cabelo cacheado castanho-escuro volumoso, **cartola azul-petróleo com remendos** (rosa, amarelo, roxo), faixa dourada com estrelinhas e pena colorida (é o logo do canal), fraque roxo com remendos, colete mostarda, gravata-borboleta azul-petróleo de bolinhas, cachecol listrado vermelho e branco, calça oliva, meias listradas, botas marrons e **violãozinho de madeira**. É bem diferente do Bita: sem terno preto e sem bigode ruivo.
- Os bichos têm olhos ovais brilhantes e bochechas rosadas, com uma ficha "character sheet" para cada um.

## Legenda (aprovada: estilo com bolinha)
- Texto **amarelo em caixa alta**, fonte Fredoka Bold, **contorno preto**, centralizado embaixo, uma linha por vez.
- **Bolinha amarela** que espera no começo da linha, **pula em arco de sílaba em sílaba** no instante em que cada uma é cantada, **achata ao cair** e **fica parada nas pausas** da música.
- É feita pela `montar.py` com `"bolinha": true` no edl. Os tempos de cada palavra vêm do Whisper (`versos.json` + `transcricao.json`). A divisão das sílabas fica em `ferramentas/bolinha.py`.
- Sem bolinha (`"bolinha": false`), a legenda fica branca e vira amarela palavra por palavra.

## Edição (resumo, detalhes em `etapa-4-edicao.md`)
- Troca de cena **na batida e no início do verso**. Transições suaves (fade de 0,3 s).
- **Nunca repetir pedaços de uma mesma cena em sequência**: dá um "glitch" que o usuário detesta.
- Cenas passam **inteiras**, um pouco mais lentas para preencher o trecho: até ~10% mais lentas, e até 25% nas cenas de 7 s.
- Câmera viva: zoom lento ou deslize suave nos planos parados.
- Exportar sempre compatível com o celular Android do usuário (ver `etapa-4-edicao.md`).
