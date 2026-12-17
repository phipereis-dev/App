# Estado: 01 "Amigos do Polo"

- **Etapa atual:** 4 (edição). **v6 renderizada** (`renders/amigos_do_polo_v6.mp4`, fora do git), **aguardando a opinião do usuário**.
- **v6:**
  - versos medidos com o Whisper (`versos.json`);
  - cada bicho no verso dele, sem cena repetida em sequência;
  - legenda karaokê, onomatopeias, dissolve de 0,3 s, zoom leve e fade final;
  - usa as **cenas originais** (`midia/cenas/`, nomes reconhecidos pela imagem), com abertura_A_cartola na intro e encerramento recortado;
  - nenhuma cena mais de 10% lenta.
- **Ainda vêm da v4:** cena05 (pinguim) e cena06 (foca). Faltam os originais.
- **Provisórios:** "deitada de lado" (usa a11) e "plof, no gelo vou pular" (usa a04 B). Os prompts das cenas novas estão em `cenas-novas.md`.
- **Para refazer:** `python musicas/01-amigos-do-polo/gerar_edl.py && python .claude/skills/tio-cartola/ferramentas/montar.py musicas/01-amigos-do-polo/edl.json`. Ao receber cenas novas, link em `midia/cenas/<nome>.mp4`, ponha a duração em `_dur` e troque em `PLANOS`.
