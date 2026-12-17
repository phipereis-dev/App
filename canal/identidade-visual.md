# Identidade visual do canal Tio Cartola (YouTube)

Baseado nas 3 referências (Galinha Pintadinha "O Elefante", Bita "Fazendinha" e "Safári"). Padrões que valem para capa, perfil e banner:

- **Fundo liso e muito colorido**, com um destaque atrás do personagem: o **raio de sol (sunburst)** do Bita ou o **círculo claro suave** da Galinha.
- **Personagem grande e perto**, ocupando de metade a 2/3 da imagem, olhando pra câmera, sorrindo.
- Poucos elementos: o personagem e 1 a 3 bichos. Nada de cenário cheio.
- **Logo pequeno no canto superior esquerdo** (na Galinha, sempre lá).
- Texto curto e grande, adicionado **depois** (a IA erra letras em português). O Claude coloca o título com a fonte do canal (Fredoka, amarelo com contorno preto, como a legenda).

Ingredients no Flow: `ficha_tio_cartola_2D.jpg` + `cartola_logo.jpg` (+ ficha do bicho, se tiver). Máximo 3.

## 1. Foto de perfil (1:1, 800×800, vira círculo)

```
Square channel logo icon, centered composition that fits inside a circle. Tio Cartola's magic top hat: a tall teal patchwork top hat with pink, yellow and purple patches, a golden band with little stars and a colorful feather, slightly tilted, with golden sparkles and three small colorful music notes popping out of the top. Behind it a bright sunburst of yellow and orange rays on a solid sunny yellow background. No people, no text, no letters. Big, bold, readable at small size, thick soft outlines. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines
```

Variação com o rosto (se preferir o personagem no perfil):

```
Square channel avatar, centered close-up portrait that fits inside a circle. Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head (pink, yellow and purple patches, golden band with little stars, colorful feather), red and white striped scarf, teal polka-dot bow tie, purple tailcoat, head and shoulders, looking at the camera, winking with a closed happy smile. Solid bright yellow background with a soft sunburst of orange rays. His mouth stays closed with a gentle happy smile. No text, no letters. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines
```

## 2. Banner do canal (gerar 16:9; o Claude amplia para 2560×1440)

No celular só aparece a **faixa central** (1546×423 px): tudo que importa fica numa faixa horizontal fina no meio, e o resto é céu e chão lisos.

```
Very wide panoramic YouTube channel banner, 16:9. All characters and important elements are in a thin horizontal strip across the exact middle of the image; the top third is plain bright sky and the bottom third is plain soft green grass, with nothing important there. In the center, Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf, purple patchwork tailcoat, mustard vest, holding his small wooden guitar, waving with a closed happy smile. Around him in a row, small cute friendly animals from his travels: a penguin, a seal, a little whale splashing in a puddle, a duck, a turtle and a little lion cub, all with shiny oval eyes and rosy cheeks. Rainbow arc, golden sparkles and colorful music notes floating. Empty space on the left of the middle strip for the channel name. Bright cheerful sunburst sky in light blue and yellow. His mouth stays closed with a gentle happy smile. No text, no letters. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines, preschool kids channel style
```

## 3. Capa do vídeo (thumbnail 16:9, 1280×720)

Modelo: personagem à direita, bichos do clipe ao lado, raio de sol atrás, **espaço vazio à esquerda** para o título.

### Amigos do Polo

```
YouTube thumbnail for a kids music video, 16:9. Big and close: Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf, purple tailcoat, on the right side of the image from the waist up, holding his small wooden guitar, winking at the camera with a closed happy smile. Next to him a cute penguin and a chubby seal hugging him, and a happy whale tail splashing behind them, all looking at the camera. Background: bright icy blue sunburst rays, a few snowflakes and golden sparkles, light blue icebergs at the bottom. Empty plain space on the left third for a title. High contrast, very colorful, eye-catching. His mouth stays closed with a gentle happy smile. No text, no letters, no trees. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines
```

Título (o Claude coloca): **AMIGOS DO POLO** + selo pequeno "Tio Cartola" no canto superior esquerdo.

### Modelo para as próximas músicas

Troque só o que está entre colchetes:

```
YouTube thumbnail for a kids music video, 16:9. Big and close: Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf, purple tailcoat, on the right side of the image from the waist up, [o que ele faz], with a closed happy smile. Next to him [1 a 3 bichos da música], all looking at the camera. Background: bright [cor do tema] sunburst rays, golden sparkles, [1 elemento do cenário] at the bottom. Empty plain space on the left third for a title. High contrast, very colorful, eye-catching. His mouth stays closed with a gentle happy smile. No text, no letters. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines
```

## 4. Abertura rápida (estilo das referências)

O que as referências fazem:
- **Bita (~4,5 s):**
  - fundo amarelo-laranja com bolinhas de luz (bokeh);
  - o logo surge pequeno no centro e cresce;
  - o Bita aparece levantando a cartola e os bichos explodem em leque atrás dele;
  - a arte fica parada uns 2 s;
  - sai por um círculo (íris) que abre na primeira cena da música.
- **Galinha (~2 s):**
  - o logo voa de perto com zoom;
  - a galinha acena;
  - o logo some em zoom e entra a música.
- **Regra:** é curta (2 a 5 s) e tem uma ação só: aparecer, acenar e mostrar o logo. Não conta história.

Plano do Tio Cartola (4 s), feito em 2 peças:

**Peça 1: arte-chave (imagem 16:9).** Serve também de banner e de fundo da capa.
```
Kids channel key art, 16:9, centered group composition. Warm glowing yellow and orange background with soft round bokeh light circles. In the center, Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf, purple patchwork tailcoat, mustard vest, holding his small wooden guitar up with one hand and winking with a closed happy smile. Bursting out behind him in a fan shape, cute friendly animals peeking out: a penguin, a chubby seal, a little whale, a duck, a turtle, a lion cub, a monkey, a butterfly and a little bird, all with shiny oval eyes and rosy cheeks, all smiling at the camera. Golden sparkles and colorful music notes. Empty space at the bottom center for the channel logo. His mouth stays closed with a gentle happy smile. No text, no letters, no trees. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines
```

**Peça 2: animação.** No Flow, use "Frames to video" com a arte-chave como **último quadro** (end frame).
```
Fast fun kids TV show intro, 4 seconds. Starts on an empty warm yellow and orange background with soft bokeh lights. A burst of golden sparkles pops in the center and Tio Cartola, the tall thin man with big curly dark brown hair, wearing his teal patchwork magic top hat firmly on his head the whole time (he never takes it off), red and white striped scarf, springs up into view holding his small wooden guitar, then all the animals pop out from behind him one after another in a fan, bouncing into place, and everyone settles into the final pose winking at the camera. Snappy bouncy cartoon motion, fluid animation, not static. His mouth stays closed with a gentle happy smile, he is not singing and not talking. No dialogue, no speech, no singing. Simple flat 2D vector cartoon for toddlers, bright saturated colors, clean solid shapes, minimal shading, smooth soft outlines
```

**Montagem (o Claude faz):**
- o logo "Tio Cartola" (Fredoka, num selo arredondado) entra com pulo e quica embaixo;
- a imagem segura ~1,5 s;
- sai por um círculo (íris) para a primeira cena da música;
- a trilha é a vinheta curta.
