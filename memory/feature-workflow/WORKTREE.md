# Worktree

## Responsabilidade

Isolar worktrees, banco SQLite temporário e portas para execução paralela de workers.

## Entidades

Worktree Git, slot, `.env.worktree`, `.tmp/dev.sqlite`, `WORKTREE_SLOT`, `PORT_OFFSET` e `DATABASE_URL`.

## Relações

Implementação, correção, testes, isolamento, paralelismo ou entrega não autorizam criar branch/worktree. Use o checkout/branch atuais quando adequados; se a criação for necessária, pergunte e aguarde autorização.

É usado pelo agente e por `execute` quando features independentes precisam de filesystem, estado e validação isolados.

## Fluxo

Pedido específico de criação ou resposta afirmativa do usuário (incluindo a branch criada pelo helper) → operação autorizada → `wt.sh create <nova-branch> <branch-base> <repo>` delega exclusivamente a `mkworktree` → inicializar slot/env somente se SQLite já for suportado → executar migração explícita e inspecionar banco/porta → executar worker. Remoção é uma operação separadamente autorizada via `rmworktree`, sem fallback destrutivo.

## Fontes no código

- `plugins/my-feature-workflow/skills/worktree/SKILL.md`
- `plugins/my-feature-workflow/skills/worktree/scripts/wt.sh`

