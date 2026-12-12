---
status: draft
last_updated: 2026-12-12
owner: "CVSS project / Book 3"
tags:
  - book-03
  - evidencias
  - pesquisa
---

# Registro de resultados e limites — R02

> [!important]
> Documentação assistida por IA, não manuscrito autoral. Valores lidos dos artefatos versionados da main d4c84ab5450db7792b6306796b14f32fccbd7631, não reexecutados. Acesso ao Book 2 comercial permanece pendente.

| Campanha | Unidade e denominador | Resultado | Interpretação permitida |
| --- | --- | --- | --- |
| Julho 2026 | 30 cenários curados | 22 mudanças de prioridade; 30 exigiam revisão | descrição histórica, não confundir com Dataset B revisado |
| R2 mutações dirigidas | 48 planejadas, 42 aplicáveis | 42 detectadas, 6 não aplicáveis | cobertura dos operadores selecionados |
| R3 complemento aleatorizado | 120 aplicáveis | 83 rejeitadas, 37 aceitas | não generalizar para todas as mutações |
| R3 F3 | 16 injeções de subobjeto | 0 rejeitadas | limitação histórica explícita |
| R6 T3 | 120 replays | 120 rejeições; F3 16/16 | replay v2; não é amostra independente |
| R6.1 T4R | 90 mutações em pais canônicos | 75 rejeições atribuíveis | distinguir rejeição de atribuição |
| R2 sensibilidade | 136 perturbações estritas sobre 30 cenários | 55 inalteradas, 51 para cima, 30 para baixo | não são 136 cenários independentes |
| R2 ablação | 30 cenários | B0 8/30, B1 9/30, B2 11/30, B3 7/30 coincidências com observado | coincidência com referência operacional não é acurácia científica |
| R2 diferença de implementação | 461.444 avaliações numéricas | 454.047 idênticas ao comparador, 7.397 diferenças de 0,1 relatadas alinhadas à FIRST | comparador não é padrão normativo |
| T7 | 938 advisories elegíveis | 339 calculáveis, 599 rejeições por falta de evidência; 938 rastros verificados | validade estrutural não implica correção das decisões |

## Fontes
- [R2 ablação](../../validation/article/r2_ablation_baselines.json)
- [R2 sensibilidade](../../validation/article/r2_priority_sensitivity.json)
- [R2 mutações](../../validation/article/r2_trace_mutation_testing.json)
- [R3 mutações aleatorizadas](../../validation/article/r3_randomized_mutation_testing.json)
- [Métricas de julho](../../validation/article/cvss40_scenario_metrics.json)
- [Manifesto R6-A1](../../validation/article/r6_a1_final_package/r6_a1_evidence_manifest.md)
- [Limites](../../validation/article/r6_a1_final_package/r6_a1_claim_boundaries_and_limitations.md)

## Cuidado com a cronologia
A avaliação inicial usava nomenclatura e políticas que foram posteriormente refinadas. Não juntar distribuição de julho com Dataset B atual; não reclassificar o termo defer como severidade FIRST. C1/C2 selados, adjudicação humana não concluída. Nenhum resultado novo declarado.
