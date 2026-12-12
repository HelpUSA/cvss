---
status: draft
last_updated: 2026-12-12
owner: "CVSS project"
tags:
  - cvss
  - auditoria
  - retencao
---

# Triagem de limpeza e retenção

## Resultado
47 grupos idênticos listados por Git blob. Duplicação por conteúdo não é prova de inutilidade: consumidores, caminhos de manifestos, releases, deploy, CI e reprodução podem depender de ambos. Não removidos nesta etapa.

| Candidato | Evidência | Tratamento |
| --- | --- | --- |
| ZIP final round4 / prefreeze em book_latex | mesmo blob, 1.985.575 bytes cada | proteger manifestos e referências; considerar alias somente após prova de ausência de dependência |
| book_latex/main.pdf / pacote R6-A1 | mesmo blob | manter pacote congelado e versão de trabalho |
| cinco CSVs de avaliações Dataset B | mesmo blob | verificar scripts, consumidores e hashes antes de consolidar |
| logos, páginas de portal | mesmo blob | manter enquanto destinos de deploy distintos |
| versões G9 e dossiê CEP | mesmo blob em pares | proteger trilha ética e versões |
| logs pytest-full e pytest-portable | resultados e metadados distintos | manter evidência histórica |
| .gitkeep vazios | preservam diretórios | não são lixo |

Não encontrados caches versionados __pycache__, .pytest_cache, node_modules ou extensões .aux/.pyc/.tmp/.bak no inventário; dois .log são evidências. Não houve acesso ao disco local para identificar arquivos ignorados ou não versionados.

## Política proposta
- P0 imutável: releases, manifestos, conjuntos congelados, ética, trilhas, fontes, citações, resultados e baseline dos livros.
- P1 ativo: código, testes, contratos, scripts, configuração de deploy, documentação canônica.
- P2 histórico: versões antigas e decisões, indexar e rotular antes de mover; não alterar snapshots.
- P3 candidato: cache regenerável, temporário órfão ou duplicata sem consumidor comprovado.

## Gates de descarte
1. Verificar referências de texto, scripts, CI, manifestos e links, inclusive branches/releases relevantes.
2. Provar reconstrução ou recuperação, sem dados únicos e sem quebra de caminho/contrato.
3. Registrar blob, caminho, motivo, baseline e teste; preparar commit reversível.
4. Executar testes não científicos e validação de links antes de merge.
5. Não reescrever histórico, não apagar branches/tags, não tocar em dados selados.

[Duplicatas detalhadas](duplicatas.csv). Nenhuma exclusão aprovada nesta execução.
