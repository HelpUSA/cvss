---
status: draft
last_updated: 2026-12-12
owner: "CVSS project"
tags:
  - cvss
  - auditoria
---

# Protocolo para revisão integral

## Sequência
- [x] Fixar baseline main e obter árvore sem truncamento.
- [x] Inventariar blobs, duplicatas e branches retornadas.
- [x] Recuperar fontes-chave de monografia, artigo e evidências R6-A1.
- [ ] Resolver Book 2 comercial e checkout local, inclusive arquivos ignorados.
- [ ] Catalogar dependências por caminho (CI, Python, JS, LaTeX, Markdown, manifestos).
- [ ] Validar wikilinks e links Markdown; frontmatter, H1 único, encoding, notas órfãs e ambiguidades.
- [ ] Reconciliar cada nota ativa com baseline; classificar histórico sem alterar conteúdo congelado.
- [ ] Apresentar diff de limpeza com evidências, reexecutar testes não científicos e verificar build.
- [ ] Revalidar manifestos e hashes congelados, abrir PR sem merge automático.

Não usar o número de arquivos como prova de leitura integral. Preservar material original; auditoria de conteúdo e verificação de dados são atividades distintas. A aprovação editorial ou científica não decorre do inventário.
