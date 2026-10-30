# Subagents

## Responsabilidade

Definir a colaboração real do Codex e a independência entre autoria, implementação e aceite.

## Entidades

spawn_agent, wait_agent, followup_task, send_message, fork_turns none, write set e DELEGATION_RESULT.

## Relações

Em delegated, managers coordenam children com contexto mínimo; em direct, main produz e outro agente valida. A autoria full de plan/validation usa um único delegate. Modelo/esforço seguem as instruções aplicáveis do usuário e dos arquivos AGENTS.md do projeto-alvo; campos não especificados usam o padrão do runtime.

## Fluxo

Checkpoint por lote → workers independentes iniciados antes da espera → produtor confere ambiente antes de efeitos → diff/evidência → um validator independente por lote/tentativa. Reuse owners por followup_task; autor não retorna apenas para gravar aprovação.

## Fontes no código

- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
