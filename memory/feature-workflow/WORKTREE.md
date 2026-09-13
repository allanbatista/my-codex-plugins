# Worktree

## Responsabilidade

Isolar worktrees, banco SQLite temporário e portas para execução paralela de workers.

## Entidades

Worktree Git, slot, `.env.worktree`, `.tmp/dev.sqlite`, `WORKTREE_SLOT`, `PORT_OFFSET` e `DATABASE_URL`.

## Relações

É usado por `loop` e `execute` quando features independentes precisam de filesystem, estado e validação isolados.

## Fluxo

Criar worktree com o helper do repositório ou `scripts/wt.sh create` → inicializar slot/env → validar banco e porta → executar worker → integrar após o batch → remover somente o worktree concluído.

## Fontes no código

- `plugins/my-feature-workflow/skills/worktree/SKILL.md`
- `plugins/my-feature-workflow/skills/worktree/scripts/wt.sh`

