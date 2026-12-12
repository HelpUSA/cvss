---
status: draft
last_updated: 2026-12-12
owner: "CVSS project"
tags:
  - cvss
  - pesquisa
  - proveniencia
---

# Fontes canônicas e limites

## Baselines e publicações
- Main: `d4c84ab5450db7792b6306796b14f32fccbd7631`, commit de merge PR #50 (tipografia IEEE A1 R2; preservação de resultados R6-A1 declarada).
- Monografia em `book_latex/main.tex`, 14 arquivos de capítulos recuperados (incluindo tabelas geradas). Guia final informa 51 páginas; manifesto prefreeze informa 50 páginas, baseline diferente. Não medir versão atual a partir de manifesto antigo.
- Artigo: `article/ieee/cvss40_double_blind.tex`; estrutura inclui avaliação, mutações, ablação, transferência, governança e ameaças à validade. Guia final indica 17 páginas; não recompilado aqui.
- Pacote R6-A1: `validation/article/r6_a1_final_package/`; manifesto de evidências, limites, SHA256SUMS e guia. Release `v4.0.0-ieee-camera-ready-r6-a1-final-package` localizado; não implica aceite por periódico/conferência.
- Book 2 comercial: branch `feat/book02-successor-candidate-order025-20261123` retornou 422 (ref não encontrado). Branch `chatgpt/book-order-489-editorial-reconciliation` disponível, HEAD `110feb802ea4c484ea7ef15d2e9214867b4c1eeb`; inventário de 1.292 blobs não mostra caminhos Book 2/agentic/TCARG. Buscas textuais em books e helpus-private-artifacts sem resultados; não provam inexistência. A edição comercial precisa de checkout/manifesto fornecido pelo responsável. Não inferir o conteúdo a partir de relatórios anteriores.

## Evidências recuperadas (não reexecutadas)
| Fonte | Observação registrada | Limite |
| --- | --- | --- |
| `core/cvss40.py`, `requirements.lock` | biblioteca cvss 3.6, RedHat; wrapper e arredondamento FIRST | não é implementação autônoma sem dependências |
| `generated/dataset_b_summary.json` | 30 cenários: 12 CVEs reais e 18 sintéticos | desenvolvimento, não validação confirmatória |
| `generated/historical_fisher.json` | tabela 96,20 / 136,96; p bicaudal 4,223475753e-6; OR amostral 3,3882; IC condicional 1,9131–6,1841 | histórico, não novo estudo humano |
| manifesto R6-A1 | 461.444 avaliações numéricas; 454.047 iguais ao comparador, 7.397 diferenças de 0,1, relatadas como alinhadas à FIRST; 25.028 rejeições sintáticas concordantes | não confundir comparador secundário com referência normativa |
| manifesto R6-A1 | T7: 938 advisories, 339 calculáveis, 599 rejeições fail-closed; verificador 938/938 | descrição desse corpus, não validade populacional |
| manifesto R6-A1 | T3: 120/120 rejeições, F3 16/16 v2 vs 0/16 v1; T4R 75/90 atribuíveis; NF2-R 15/15 | famílias e denominadores distintos |
| manifesto R6-A1 | T5-R 8/8 fixtures; T6 2/4 representáveis, 2/4 exigem evidência | não prova universal |
| limites R6-A1 | human_adjudication_completed=false; G10B SEALED; held_out_accessed=true | C1/C2 não executados; não confundir com T7 |
| outputs/pytest-full.log | 122 testes aprovados, execução histórica | não reexecutados nesta auditoria |
| outputs/pytest-portable.log | 98 aprovados, 24 skipped; hashes de artefato e lockfile | evidência clean-room histórica |

## Regras de alegações
Separar CVSS oficial de prioridade contextual, completude de correção, testes de contrato de desempenho real, fixtures de incidentes reais, histórico de evidência nova, evidência descritiva de inferência populacional. Não reexecutar campanhas congeladas casualmente. Ver [[decisions/ADR-001-official-vs-contextual-separation]].
