# Subagents

## Responsabilidade

Definir a fronteira entre comandos humanos, managers raiz e children isolados nas ferramentas de colaboração do Codex.

## Entidades

`spawn_agent`, `wait_agent`, `followup_task`, `send_message`; papéis `delegate`, `artifact-guardian`, `worker` e `workflow-validator`; `fork_context: false`; write set; `DELEGATION_RESULT`.

## Relações

`$my-feature-workflow:<skill>` inicia o workflow para o usuário; somente os managers chamam ferramentas de colaboração. O modelo é explícito por papel: autoria/guardian `gpt-5.6-sol` + `max`; implementação/validação `gpt-5.6-luna` + `max`.

## Fluxo

Preflight das ferramentas e papéis → paths canônicos → canary read-only antes do primeiro dispatch real → `spawn_agent` com contexto mínimo → `wait_agent` por ID → releitura do artefato, diff e evidência → promoção somente com envelope e evidência verificáveis. Em lotes, todos os children independentes são iniciados antes da espera.

## Fontes no código

- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/my-feature-workflow/skills/loop/SKILL.md`
- `plugins/my-feature-workflow/skills/manifest/SKILL.md`
- `plugins/my-feature-workflow/skills/execute/SKILL.md`

