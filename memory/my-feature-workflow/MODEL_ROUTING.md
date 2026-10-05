# Model Routing

## Responsabilidade

Definir o modelo e o effort usados pelo workflow conforme a etapa executada.

## Entidades

- Planejamento: `gpt-6.1-sol` com `reasoning_effort: high.
- Implementação: ``gpt-6.1-sol`` com `reasoning_effort: high.

## Relações

- `loop`, `manifest`, `spec`, `ux`, `arch`, `plan` e guardians usam o par de planejamento.
- `execute`, workers, validadores e correções usam o par de implementação.

## Fluxo

1. O manager registra o par de planejamento antes de delegar autoria ou plano.
2. O executor delega workers, validação e correções com o par de implementação.
3. Complexidade maior gera decomposição ou blocker; não gera fallback para modelo antigo.

## Fontes no codigo

- `plugins/my-feature-workflow/skills/manifest/SKILL.md`
- `plugins/my-feature-workflow/skills/plan/SKILL.md`
- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/skills/loop/SKILL.md`
- `plugins/.memory/RULES_AND_DEFINITION.md`
