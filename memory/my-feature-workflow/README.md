# My Feature Workflow

## Responsabilidade

Indexar o fluxo de autoria, planejamento e execução de features do plugin.

## Entidades

- [Model Routing](./MODEL_ROUTING.md): pares de modelos e effort por etapa.

## Relações

```mermaid
flowchart LR
  agent[Agente escolhe a etapa] --> manifest
  agent --> plan
  agent --> execute
  agent --> validation
  manifest --> profile{Perfil}
  profile -->|compact| plan
  profile -->|full| spec
  spec --> solutions[Soluções aplicáveis]
  solutions --> plan
  plan --> execute
  runtime[CODEX_ADAPTATION] --> manifest
  runtime --> execute
```

## Fluxo

Não há entrada obrigatória. Compact concentra contrato/tasks/V# no plan; full mantém fontes especializadas aplicáveis, com autoria conjunta de plan e validation. Modelo/esforço vêm da tabela única do runtime, descrita em Model Routing. Main em direct elegível ou workers em delegated produzem resultado e validator independente confere lotes; E2E e aceite são reutilizados apenas com inputs/cobertura válidos.

## Fontes no codigo

- `plugins/my-feature-workflow/skills/manifest/SKILL.md`
- `plugins/my-feature-workflow/skills/spec/SKILL.md`
- `plugins/my-feature-workflow/skills/ux/SKILL.md`
- `plugins/my-feature-workflow/skills/arch/SKILL.md`
- `plugins/my-feature-workflow/skills/plan/SKILL.md`
- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/skills/jev/references/artifact-review.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/.memory/RULES_AND_DEFINITION.md`
