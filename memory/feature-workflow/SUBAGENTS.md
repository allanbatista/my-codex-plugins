# Subagents

## Responsabilidade

Definir a colaboração real do Codex e a independência entre autoria, implementação e aceite.

## Entidades

Delegação, continuação, redirecionamento, espera, contexto mínimo, write set e DELEGATION_RESULT.

## Relações

Em delegated, managers coordenam children com contexto mínimo; em direct, main produz e outro agente valida. A autoria full de plan/validation usa um único delegate. Modelo e esforço seguem [Papéis e modelos](../../plugins/my-feature-workflow/references/RUNTIME.md#papéis-e-modelos).

## Fluxo

Checkpoint por lote → workers independentes iniciados antes da espera → produtor confere ambiente antes de efeitos → diff/evidência → um validator independente por lote/tentativa. Aplique [Retomada de agentes](../../plugins/my-feature-workflow/references/RUNTIME.md#retomada-de-agentes) antes de reutilizar um agente. O autor não retorna apenas para gravar aprovação.

## Fontes no código

- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/references/RUNTIME.md`
