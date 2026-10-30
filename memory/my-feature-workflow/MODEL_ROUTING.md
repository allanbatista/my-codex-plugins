# Model Routing

## Responsabilidade

Apontar a fonte única de modelo/esforço por papel no workflow.

## Entidades

Delegate, worker, workflow-validator, reviewer e investigador. A revisão documental de rotina é uma requisição JEV, sem subagent dedicado.

## Relações

Modelo e esforço seguem as instruções aplicáveis do usuário e os arquivos `AGENTS.md` do projeto-alvo. Campos não especificados usam o padrão do runtime. CODEX_ADAPTATION descreve os papéis, sem definir modelos.

## Fluxo

Resolva papel → aplique modelo/esforço especificados e omita campos não especificados → delegue com contexto mínimo → registre parâmetros e confirmação disponível do runtime. Modelo efetivo não é comprovado por autorrelato; indisponibilidade não autoriza substituição silenciosa.

## Fontes no código

- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/.memory/RULES_AND_DEFINITION.md`
