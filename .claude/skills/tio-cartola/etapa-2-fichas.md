# Etapa 2: Fichas de personagem e cenário

Entrada: a música pronta e o `versos.json`. Saída: `musicas/<NN-nome>/fichas.md`.

## 1. Inventário
Leia o mapa de cenas, verso por verso, e liste **tudo que aparece na tela**:
- **personagens fixos do canal:** Tio Cartola, a Cartola, a banda;
- **personagens desta música:** um por estrofe, mais os figurantes;
- **cenários:** o palco-âncora e um cenário por tema;
- **objetos-chave:** os que têm close ou ação (a cartola, a cenoura, a joaninha).

Personagens fixos já aprovados ficam em `personagens/` na raiz do repositório. **Reuse a ficha, não reescreva.**

## 2. Ficha de personagem (um prompt por personagem)
Escreva o prompt em **inglês** (os geradores de imagem entendem melhor), com a explicação em português acima.

Modelo:
```
Character sheet of <NOME>, <espécie/tipo>, <idade/porte>, <3–5 traços físicos marcantes>, <roupa/acessório-assinatura>, <paleta: 3–4 cores com hex>.
Children's 2D cartoon style, thick dark outlines, bold saturated flat colors, soft cel shading, big expressive eyes, rounded friendly shapes, preschool TV animation look.
Turnaround: front, 3/4, side, back views, full body, neutral pose, same scale.
Expression row: happy, laughing, surprised, sleepy, scared, singing.
Plain white background, evenly lit, no text, no logos, consistent proportions across all views.
```
Para cada personagem, anote também:
- **Ações do clipe:** as poses e movimentos dos versos dele (vira a lista da etapa 3);
- **Regra de consistência:** as cores com hex e o que nunca muda (por exemplo, "a cartola sempre tem 3 estrelas douradas");
- Depois de aprovada, guarde a **imagem da ficha** como referência (character reference / image prompt) em todos os prompts seguintes.

## 3. Ficha de cenário
Modelo:
```
Background plate for a children's 2D cartoon music video: <lugar>, <hora/luz>, <3–5 elementos>, <paleta>.
Same style as the character sheets: flat saturated colors, thick outlines, simple shapes, depth with 3 layers (foreground, midground, background).
Wide 16:9 composition, clear empty space in the lower center for a character and in the bottom 15% for subtitles, no characters, no text.
```
- O **palco-âncora** do refrão é fixo do canal (`personagens/palco.md`).
- Um cenário por estrofe ou tema. Cores diferentes entre estrofes vizinhas, para a criança sentir a troca.

## 4. Conferência
- [ ] tudo que a letra cita tem ficha;
- [ ] nada aparece na tela sem estar na letra, exceto a banda e os figurantes do refrão;
- [ ] o Tio Cartola segue a identidade de `estilo.md` (diferente do Bita);
- [ ] a paleta de cada cenário contrasta com o personagem que fica na frente dele.
