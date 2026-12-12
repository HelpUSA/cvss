---
status: draft
last_updated: 2026-12-12
owner: "CVSS project"
tags: [cvss, auditoria, obsidian]
---

# Rodada 03 — análise documental incremental

Baseline inventariado: `d4c84ab5450db7792b6306796b14f32fccbd7631`. Lote 02: 12 notas da raiz lidas integralmente para triagem estrutural; 0 falhas. Junto ao lote 01, 27 notas de raiz foram examinadas estruturalmente, se não houver falha no lote. Heurísticas não comprovam validação semântica.

| Indicador do lote 02 | Resultado |
| --- | ---: |
| Notas com quantidade H1 diferente de 1 | 2 |
| Notas sem frontmatter detectado | 1 |
| Notas com possível mojibake | 0 |
| Ocorrências de links candidatos | 0 |

[Dados detalhados do lote 02](lotes/notas-raiz-02.json). Não reescrever notas científicas históricas por heurística. Nenhuma exclusão, execução de experimento, alteração de release ou merge realizado. A auditoria integral de 351 notas continua pendente.

## Referências para atualização documental
- O artigo e os relatórios de julho devem ser lidos no contexto de sua versão; não confundir indicadores de julho com Dataset B revisado em outubro.
- O pacote R6-A1 registra cinco desvios, quatro posteriores a resultados e um anterior. Não apagar T5 histórico ou reclassificar T5-R como primeira execução.
- O módulo CVSS v4.0 usa cvss 3.6 e regras locais separadas; não declarar independência de dependências Python.
- Arquitetura HCAL é assistência opcional; não tratar especificação proposta como comprovação de produção.

Ver [[auditoria-20261212/06_Rodada_02]], [[auditoria-20261212/01_Fontes_Canonicas]] e [R03 Book 3](../../book-3/docs/13_Rodada_R03.md).
