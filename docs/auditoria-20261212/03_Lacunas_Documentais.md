---
status: draft
last_updated: 2026-12-12
owner: "CVSS project"
tags:
  - cvss
  - auditoria
  - obsidian
---

# Lacunas e inconsistências documentais

| ID | Evidência | Ação proposta |
| --- | --- | --- |
| DOC-01 | README raiz descreve v3.1 e branch real-world-cvss, enquanto main contém v4.0 e pacote IEEE R6-A1 | atualizar descrição por camadas e separar histórico, após revisão do produto atual |
| DOC-02 | CURRENT_PHASE_STATUS contém mojibake visível (Ã etc.) e estado de 30/07/2026 com adições posteriores | reparar encoding por comparação byte a byte e reconciliar status, sem apagar matriz histórica |
| DOC-03 | NEXT_ACTIONS menciona 102 notas e 52 testes; árvore main tem 351 Markdown em docs e 40 arquivos em tests; log histórico 122 testes | distinguir contagem de arquivos de contagem de casos executados, preservar valor histórico |
| DOC-04 | PROJECT_INVENTORY contém caminhos Windows e descrição simplificada do calculador | substituir navegação por caminhos relativos e descrição do wrapper cvss 3.6; preservar nota histórica |
| DOC-05 | manifesto prefreeze da monografia tem 50 páginas e guia final tem 51 | indicar baseline e data para cada número; não sobrescrever manifestos |
| DOC-06 | várias cópias de relatórios, datasets e artefatos | usar matriz de retenção, referência de fonte de verdade e aliases em vez de remoção prematura |
| DOC-07 | Book 2 comercial não localizado na conexão | obter commit, manifestos e fontes reais; não preencher lacuna com invenção |

## Entregas desta etapa
Mapa de auditoria, inventário integral de caminhos, lista de duplicatas, registro de fontes e atualização do MOC principal. As demais 351 notas não foram lidas linha a linha, nem reescritas em lote; precisam de revisão dirigida e validação de links.
