# Estado: 01 "Amigos do Polo"

- **Etapa atual:** 4 (edição). **v8 renderizada** (`renders/amigos_do_polo_v8.mp4`: v7 + legenda com bolinha, fora do git), **APROVADA pelo usuário (dez/2026)**. É a base da edição deste clipe e o modelo para os próximos.
- **v6:**
  - versos medidos com o Whisper (`versos.json`);
  - cada bicho no verso dele, sem cena repetida em sequência;
  - legenda karaokê, onomatopeias, dissolve de 0,3 s, zoom leve e fade final;
  - usa as **cenas originais** (`midia/cenas/`, nomes reconhecidos pela imagem), com abertura_A_cartola na intro e encerramento recortado;
  - nenhuma cena mais de 10% lenta.
- **v7:** todas as cenas originais (cena05, cena06, foca_deitada e pulo_gelo chegaram). Nada mais vem da v4.
- **Sem provisórios:** "deitada de lado" usa foca_deitada e "plof" usa pulo_gelo.
- **Para refazer:** `python musicas/01-amigos-do-polo/gerar_edl.py && python .claude/skills/tio-cartola/ferramentas/montar.py musicas/01-amigos-do-polo/edl.json`. Ao receber cenas novas, link em `midia/cenas/<nome>.mp4`, ponha a duração em `_dur` e troque em `PLANOS`.
