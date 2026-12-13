# Model Routing

## Responsabilidade

Apontar a fonte única da escolha de modelo e esforço e da elegibilidade para retomada no workflow.

## Entidades

Delegate, worker, workflow-validator, reviewer e investigador. A revisão documental de rotina é uma requisição JEV, sem subagent dedicado.

## Relações

A escolha segue as instruções aplicáveis do usuário e do projeto e o contrato em [Papéis e modelos](../../plugins/my-feature-workflow/references/RUNTIME.md#papéis-e-modelos).

## Fluxo

Use [Retomada de agentes](../../plugins/my-feature-workflow/references/RUNTIME.md#retomada-de-agentes) para verificar a próxima tarefa, o par registrado e o contexto antes de decidir entre continuação por delta e novo despacho.

## Fontes no código

- `plugins/my-feature-workflow/references/RUNTIME.md`
