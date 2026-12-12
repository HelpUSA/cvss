---
status: draft
last_updated: 2026-12-12
owner: "CVSS project / Book 3"
tags:
  - book-03
  - planejamento
  - ia-administrativa
---

# Matriz de evidências para elaboração futura

> [!important]
> Resultados abaixo transcritos de fontes versionadas da main d4c84ab5450db7792b6306796b14f32fccbd7631; não reexecutados. A reutilização depende de licença, autoria, revisão humana e resposta CBL.

| Tema | Fonte a conferir | Visual de referência |
| --- | --- | --- |
| Severidade vs prioridade | book_latex/chapters/06_empirical_evaluation.tex; generated/dataset_b_summary.json | Diagrama de camadas e barras separadas |
| Evidência, topologia e abstenção | core/ai_evidence_engine.py; book_latex/chapters/03_watcher_architecture.tex; 04_scanner_and_topology.tex | Fluxograma de decisão, topologia sintética |
| Governança | core/r6_governance_override.py; manifesto R6-A1 | Sequência de autorização e trilha |
| Dataset B | generated/dataset_b_summary.json | 12 reais + 18 sintéticos; prioridades 9/9/5/3/4 |
| Histórico humano | generated/historical_fisher.json | Tabela 2x2 e IC, apenas histórico |
| Differential R2 | validation/article/r6_a1_final_package/r6_a1_evidence_manifest.md | 454.047/461.444 exatos; 7.397 diferenças de 0,1; 25.028 rejeições sintáticas |
| T7 | mesmo manifesto | 339 calculáveis; 599 rejeições; 938/938 rastros |
| Schema e mutações | mesmo manifesto | T3 120/120; F3 16/16 v2 vs 0/16 v1; T4R 75/90; NF2-R 15/15, denominadores separados |
| G10B e revisão humana | r6_a1_claim_boundaries_and_limitations.md | Sem conclusão humana; C1/C2 selados |
| Book 2 e agentes | fontes comerciais não localizadas | BLOQUEADO: obter commit e material; não inferir claims |

## Próximos passos
- [ ] Obter Book 2 comercial e manifestos.
- [ ] Verificar fonte primária, versão e dados brutos para cada gráfico; reproduzir apenas sob protocolo autorizado.
- [ ] Definir por humanos a contribuição original e referências admissíveis.
- [ ] Definir o que é evidência anterior versus pesquisa original do Book 3.

## Revisão R02
Ver [[12_Resultados_Limites_R02]] para denominadores, comparabilidade e resultados desfavoráveis das campanhas dirigidas e aleatorizadas.
