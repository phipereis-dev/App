# Etapa 1: Música (letra + BPM + prompt)

## Passo a passo
1. **Tema.** Se a pessoa não deu um, sugira 3 ideias em uma linha cada. Cada uma precisa de um **mecanismo** (o que conduz o clipe: a cartola, uma viagem, um dia na fazenda) e de uma **virada** (a surpresa da ponte).
2. **Estrutura.** Use a estrutura padrão de `estilo.md`. Calcule o mapa de compassos a 88 BPM (1 verso = 1 compasso = 2,73 s). Uma estrofe de 4 versos dura 10,9 s.
3. **Letra.** Siga as regras de letra de `estilo.md`. Depois confira:
   - [ ] cada estrofe tem um tema e uma graça no 4º verso;
   - [ ] o refrão tem 4 versos, um gesto (palmas, pulo) e o nome do canal;
   - [ ] tem rima no fim de pelo menos 2 versos por estrofe;
   - [ ] tem pelo menos 3 palavras para gritar junto e 3 onomatopeias;
   - [ ] a ponte baixa a energia e termina numa pergunta ou num "então você vai ver…";
   - [ ] a revelação tem pausa de 1 batida antes da palavra-chave;
   - [ ] o refrão B e o refrão C são o mesmo verso com o enfeite trocado;
   - [ ] **cada verso pode ser desenhado.** Se não dá para mostrar na tela, reescreva;
   - [ ] nenhuma frase ou melodia copiada das referências.
4. **Prompt de música.** Escreva o estilo para o gerador (Suno, Udio…) com BPM, tom, instrumentos, vozes (tio + coro infantil), a pausa da revelação e a ponte mais vazia.
5. **Mapa de cenas (rascunho).** Uma linha por verso dizendo o que aparece. Vira a base da etapa 2.
6. Salve em `musicas/<NN-nome>/letra.md`, crie o `estado.md` e faça commit.

## Quando a música pronta chegar
- Rode `ferramentas/mapa_musica.py` no arquivo. O **BPM real** e os **tempos reais de cada verso** substituem os do rascunho.
- Mapeie cada verso ao tempo real em que começa a ser cantado. Use a transcrição com tempo por palavra, se o modelo estiver disponível. Senão, use os ataques de voz do mapa e confira ouvindo trechos. Salve em `musicas/<NN-nome>/versos.json` (`[{"n":1,"inicio":16.36,"fim":19.05,"texto":"…"}]`).
