# Model Routing

## Responsabilidade

Apontar a fonte única de modelo/esforço por papel no workflow.

## Entidades

Delegate, worker, workflow-validator, reviewer e investigador. A revisão documental de rotina é uma requisição JEV, sem subagent dedicado.

## Relações

A tabela Papéis e modelos de CODEX_ADAPTATION define os defaults: implementação/correção/coleta usa gpt-6.1-sol low; autoria, investigação complexa e revisão independente usam gpt-6.1-sol high. Instruções explícitas do usuário/projeto prevalecem.

## Fluxo

Resolva papel → preencha model/reasoning_effort explicitamente → delegue com contexto mínimo → registre parâmetros e confirmação disponível do runtime. Modelo efetivo não é comprovado por autorrelato; indisponibilidade não autoriza substituição silenciosa.

## Fontes no código

- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/.memory/RULES_AND_DEFINITION.md`
