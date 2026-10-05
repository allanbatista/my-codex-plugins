# My Feature Workflow

## Responsabilidade

Indexar o fluxo de autoria, planejamento e execução de features do plugin.

## Entidades

- [Model Routing](./MODEL_ROUTING.md): pares de modelos e effort por etapa.

## Relações

```mermaid
flowchart LR
  manifest --> spec
  manifest --> ux
  manifest --> arch
  manifest --> plan
  plan --> execute
  MODEL_ROUTING[Model Routing] --> manifest
  MODEL_ROUTING --> plan
  MODEL_ROUTING --> execute
```

## Fluxo

`loop`, `manifest`, `spec`, `ux`, `arch` e `plan` elaboram e validam os artefatos com `gpt-6.1-sol`/`high`; `execute` implementa e valida com ``gpt-6.1-sol``/`high`.

## Fontes no codigo

- `plugins/my-feature-workflow/skills/manifest/SKILL.md`
- `plugins/my-feature-workflow/skills/spec/SKILL.md`
- `plugins/my-feature-workflow/skills/ux/SKILL.md`
- `plugins/my-feature-workflow/skills/arch/SKILL.md`
- `plugins/my-feature-workflow/skills/plan/SKILL.md`
- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/skills/loop/SKILL.md`
- `plugins/.memory/RULES_AND_DEFINITION.md`
