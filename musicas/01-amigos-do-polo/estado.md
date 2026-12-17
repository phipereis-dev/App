# Estado: 01 "Amigos do Polo"

- **Etapa atual:** 4 (edição). **v5 renderizada** (`renders/amigos_do_polo_v5.mp4`, fora do git), **aguardando a opinião do usuário**.
- **O que mudou da v4 para a v5:**
  - tempos reais dos versos medidos com o Whisper, palavra por palavra (`versos.json`). O verso 1 e a ponte duram o dobro do que a v4 supunha;
  - cada cena entra no verso que fala do bicho dela;
  - nenhuma cena se repete em sequência;
  - legenda karaokê (branca → amarela, contorno preto);
  - onomatopeias BRR!, GLUB!, FIU! e PLOF!;
  - dissolve de 0,3 s, zoom leve alternado e fade final.
- **Limitação:** a v5 foi montada a partir dos trechos da v4, porque as cenas originais não estavam aqui. Por isso a imagem passou por mais uma compressão e algumas cenas ficaram 11–18% mais lentas. Com as cenas originais (`cenas/*.mp4`), troque as `FONTES` em `gerar_edl.py` e rode de novo.
- **Para refazer:** `python musicas/01-amigos-do-polo/gerar_edl.py && python .claude/skills/tio-cartola/ferramentas/montar.py musicas/01-amigos-do-polo/edl.json` (o áudio e a v4 ficam em `midia/`).
