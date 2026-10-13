# Execute

## Responsabilidade

Coordenar implementação e aceite por lote sem o manager corrigir produto.

## Entidades

Plan, ledger V#, baseline, write sets, workers, validator, orçamento e tempos da fase.

## Relações

Compact usa plan para contrato e V#; full usa validation como ledger de prova. Manifest/loop derivam o estado das tasks.

## Fluxo

Workers independentes → conferência dos diffs → lote com inputs estáveis → um validator independente com pass por item. Correções reutilizam owners e contam no orçamento da fase, incluindo preparo. E2E/suite final já suficientes são reutilizados somente com código, ambiente, método e cobertura válidos.

## Fontes no código

- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
