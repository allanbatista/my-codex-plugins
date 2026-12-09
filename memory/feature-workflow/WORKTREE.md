# Worktree

## Responsabilidade

Isolar worktrees, banco SQLite temporário e portas para execução paralela de workers.

## Entidades

Worktree Git, slot, `.env.worktree`, `.tmp/dev.sqlite`, `WORKTREE_SLOT`, `PORT_OFFSET` e `DATABASE_URL`.

## Relações

A criação local de branches e worktrees está sempre autorizada. Priorize o worktree conforme `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`.

É usado pelo agente e por `execute` quando features independentes precisam de filesystem, estado e validação isolados.

## Fluxo

`wt.sh create <nova-branch> <branch-base> <repo>` delega exclusivamente a `mkworktree` → inicializar slot/env somente se SQLite já for suportado → executar migração explícita e inspecionar banco/porta → executar worker. Remoção é uma operação separadamente autorizada via `rmworktree`, sem fallback destrutivo.

## Fontes no código

- `plugins/my-feature-workflow/skills/worktree/SKILL.md`
- `plugins/my-feature-workflow/skills/worktree/scripts/wt.sh`

