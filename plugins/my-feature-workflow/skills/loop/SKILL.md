---
name: loop
description: Controlador de resultado de uma feature ou épico em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/loop.md`. Garante o objetivo via `manifest` e `execute` na sessão raiz e replaneja/reexecuta o menor ponto até fechar. Use como `$my-feature-workflow:loop` para objetivo ponta a ponta, autopilot, decomposição, execução, worktrees, integração ou retomada.
---

# Feature Loop

## Runbook obrigatório

Run in order; never skip steps or compensate a child's failure:

1. Instruction paths (`../execute/SKILL.md`, `../manifest/SKILL.md`, `../../references/*`) are relative to this `loop/SKILL.md` dir, never cwd/project root/epic dir. Unreadable real package path → record `blocked`; never simulate the routine.
2. Confirme as ferramentas de colaboração conforme CODEX_ADAPTATION. Papéis e limites são contratos em message, não perfis de permissões da API.
3. Todo dispatch de execução usa literalmente as ferramentas do Codex e o contrato de `../../references/CODEX_ADAPTATION.md`:
   - worker: `spawn_agent({ task_name: "f01_t01_worker_i01_a01", message: "Papel: worker. Contexto mínimo, paths, write set e evidência exigida.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`;
   - validator: `spawn_agent({ task_name: "f01_t01_validator_i01_a01", message: "Papel: workflow-validator. Contexto mínimo, paths, write set e evidência exigida.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`;
   - outcome: `spawn_agent({ task_name: "epic01_root_guardian_i00_a01", message: "Papel: artifact-guardian. Contexto mínimo, paths, write set e evidência exigida.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`.
4. Root correction, before the worker: check ceiling/anti-thrash; persist/re-read outcome `pending`; iteration+ledger; plan/manifest/`State.Plan` `ready`; task/phase/evidence `pending`; line `manifest=ready`, `execute=fail`, `Verify=pending`, `Status=running`.
5. Correction child order: **worker → workflow-validator → artifact-guardian**; no child between worker and validator; outcome only after terminal closure, E2E, checkpoint.
6. Failed call, message sem contexto mínimo, `(no output)` or wrong child never authorizes manager product writes. Inspect the write set; wrong product → persist `fail`, dispatch a new valid worker. Without positively approved validator, never mark task/sub-feature/E2E/outcome pass/done/approved.
7. No máximo um dispatch por papel/task/tentativa. Never repeat a child for different output; real error opens a new persisted attempt; ambiguous return blocks.

## Runtime & Delegation

Leia `../../references/CODEX_ADAPTATION.md` (runtime Codex, delegação, isolamento, reconciliação de estado e checkpoints).

Result controller: given an objective, ensure it is achieved — decide decomposition, sequence/parallelism, integration; iterate (plan/replan/execute/reexecute) until closed with evidence. Outermost plugin layer: orchestrates `manifest` (authorship) and `execute` (execution); never writes `spec`/`ux`/`arch`/`plan` directly nor implements product code. Root manager: load both routines with `read`; not internal slash commands. See `../../references/CODEX_ADAPTATION.md`.

## Manager Tool Firewall — before every `write`/`edit`

Resolve the target before the call. Root-session closed allowlist: only the selected `loop.md`, sub-features' `manifest.md`/`plan.md` and each feature's `validation.md`. Any other path is product; call forbidden — also for one-byte trivial fixes, root gaps, empty/wrong workers, files at wrong path. Cancel and apply `execute`, which dispatches a `worker`. Manager never creates, edits, moves, copies or removes product.

No guesswork: objective met only with practical evidence on the affected path. Record as blocker any premise unconfirmable via file, command, log, test, browser or user answer.

## Workflow

1. Leia `AGENTS.md`, valide os paths e aplique o preflight de `../../references/CODEX_ADAPTATION.md` (ferramentas ativas e papéis disponíveis). Antes do **primeiro dispatch de cada papel**, deve existir preflight real; resumo nunca o substitui. Faça-o para `worker`, `workflow-validator`, `artifact-guardian` e, somente com autoria pendente, `delegate`.
2. Existing `loop.md`/epic dir → select, re-read state; **never create another dir**. New objective → identify project root, create `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/loop.md`.
3. Fix the **verifiable objective**: expected result + acceptance evidence at result level. Material ambiguity → question and `blocked`.
4. Decide or re-read decomposition (see `Decomposition`); persist DAG, write sets, dependencies, strategy.
5. Reconcile `loop.md`, each `manifest.md` and linked artifacts comparando cabeçalhos, guardians, tasks, resume points e Validation Progress. Downgrade optimistic indexes; file and gates beat summaries.
6. Each released **non-terminal** sub-feature with `execute`/`Status` not yet `done`/`done`: load `../manifest/SKILL.md` only if manifest not truly `ready`; manifest with first `Status: done` is valid terminal when its line is `done` — never reopen. Apply it inline, orchestrated: no `$my-feature-workflow:manifest` emission, no propagating its internal `Final Response`.
7. Re-read manifest, spec, ux/arch, plan. Accept authorship only when all literal statuses, gates, persisted guardians are valid and no material clarification. Questions → copy to user, record `blocked`, yield.
8. Autoria válida + `execute` `pending|running|fail` elegível → leia `../execute/SKILL.md` e aplique inline. Cada dispatch usa `spawn_agent` com `task_name` e `message` (papel, worktree, task, write set e evidência)` com `model: "gpt-6.1-sol"`, `reasoning_effort: "high"` e `fork_turns: "none"`; o child herda o cwd da sessão raiz — feature dir como `cwd` e valor efetivo divergente invalidam o dispatch. Antes do primeiro dispatch real de um run/resume, rode o canary de root/branch/acesso; modelo/esforço são parâmetros solicitados e orçamento fica na message e bloqueie com instrução de reiniciar o Codex no worktree correto quando o cwd divergir. Execução concluída → persista `Status: done` em `manifest.md` e `plan.md`. **Não termine pedindo ao usuário para rodar a fase.**
9. Batches: spawn independents first, wait later; serialize only dependents. Parallel features → isolated worktrees.
10. Closing a batch: releia `manifest.md`, `plan.md` e `validation.md` de cada subfeature; update its line atomically to `manifest=done`, `execute=done`, `Verify=pass`, `Status=done` only when the **first `Status:` field** of both and `manifest.md > State > Plan` e `State > Validation` persist done, all tasks/phases `done`, resume points show no work, evidence approved. Before execution `manifest=ready`; after, mirror terminal header as `done`. Local approval never updates epic `Integration`, `Outcome Guardian`, `Status` or `Iterations used`.
11. While any `Sub-features` line is not `done | done | pass | done`, continue to the next released sub-feature in the DAG. Root Outcome Guardian stays `pending`; no phase-final response.
12. Somente após os itens 1–3 do Root Completion Gate: faça merge dos worktrees quando aplicável, rode a aceitação end-to-end diretamente na sessão raiz, persista a prova em `loop.md` e cite o `validation.md` de cada feature em `Integration > E2E`. Não lance child para executar ou aprovar o E2E. Passou → nenhum dispatch até `artifact-guardian`; falhou → invalide o checkpoint e vá ao passo 14.
13. Após os itens 1–4: faça o `Pre-Guardian Checkpoint` e lance o `artifact-guardian` raiz via `spawn_agent({ task_name: "epic01_root_guardian_i00_a01", message: "Papel: artifact-guardian. Contexto mínimo, paths, write set e evidência exigida.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`, com objetivo literal de `loop.md`, todas as sub-features e a evidência `Integration > E2E` desta iteração.
14. **Gap → iterate:** integration/root outcome failure → diagnose smallest cause; before incrementing or reopening any state, apply `Ceiling` and `Anti-thrash`. No guard stops → record exactly one root iteration, fully apply `Root Correction Reopen`, then route to `manifest`, `execute` or decomposition. Root manager never fixes product; all product mutation stays in `execute`'s `worker`.
15. Repeat until a `Stop Condition`. Update `loop.md` before yielding.
16. Conclude per `Final Response`.

### Resume Dispatch

| Persisted state | Next action |
|---|---|
| Open material clarification | `blocked`; ask user |
| Manifest `ready` but `Scope confirmed by user` missing while spec has expansion beyond the literal request | `blocked`; present the User Scope Gate (spec `Scope Size Estimate` + plan `Size Estimate`) and ask the user |
| Non-terminal sub-feature + manifest missing/invalid/not `ready` | load `manifest/SKILL.md` inline |
| Valid manifest + `execute` `pending|running|fail` retry-eligible | load `execute/SKILL.md` inline |
| `execute` done + Verify pending | Releia validation: Status done e V# pass aprovados permitem ajustar somente Verify; caso contrário, retome execute no item incompleto, sem validator extra fora da tentativa |
| Sub-feature `done` but another incomplete | don't reopen the done one; continue next released, keep root outcome `pending` |
| All sub-features `done|done|pass|done` | run root end-to-end integration |
| Valid root integration + outcome `pending` | run root guardian |
| Root outcome rejected | record gap, open one root iteration |
| Root outcome approved for current evidence | `converged` |

### Root Completion Gate — fail-closed

Evaluate cumulatively: items 1–3 before root integration, 1–4 before Outcome Guardian, all before `converged`:

1. Every `Sub-features` line: `manifest=done`, `execute=done`, `Verify=pass`, `Status=done`, mirroring the first `Status:` of each `manifest.md`/`plan.md` and `manifest.md > State > Plan`/`Validation`; no incomplete task/phase or resume point.
2. Cada `validation.md` está `Status: done`; todos os itens V# estão `pass` com evidência atual e aprovação positiva do validator. Divergência falha o gate.
3. No open blocker in the epic or sub-features.
4. `Integration > E2E` holds concrete, current proof of the whole objective on the paths defined from project root, referencing each feature's `validation.md`; no isolated phase proof; never reinterpret paths from the feature dir.
5. Outcome Guardian `approved` for `Artifact: {epic-dir}/loop.md` resolving exactly to the selected root loop, current `Iteration` and same `Evidence` as `Integration > E2E`.

Any missing/divergent/ambiguous field fails the gate. Incompatible Outcome Guardian → downgrade `pending`; optimistic `Status: converged` → downgrade `running`, continue via `Resume Dispatch`. Never treat spec/UX/Arch/plan/task/phase/`workflow-validator`/sub-feature approval as epic approval.

### Root Correction Reopen

After root failure, before any increment or reopen mutation, evaluate `Ceiling`/`Anti-thrash` with persisted budget and ledger. Guard fires → record stop condition; no increment/reopen. Else: downgrade Outcome Guardian `pending`, increment `Iterations used` once, record one concrete ledger entry. Fix fits an already-planned task → reopen **only** the responsible sub-feature before `execute`:

- `plan.md`: first `Status: ready`; affected task/phase `pending`; `Evidence: pending`; resume points to the task; keep plan guardian/readiness `approved` (existing task doesn't change the plan);
- `validation.md`: `Status: ready`, itens afetados `pending` e evidências anteriores invalidadas; preserve guardian do roteiro quando o método não mudou;
- `manifest.md`: first `Status: ready`; `State > Plan: ready` e `State > Validation: ready` — nunca pending; resume points to the task's `execute`; preserve all other states/guardians;
- loop line: `manifest=ready`, `execute=fail`, `Verify=pending`, `Status=running`.

Persist and re-read the whole transition **before** any correction; divergent field blocks the worker. Preserve unlisted fields; never rewrite the whole document to reopen statuses. Then, no shortcuts:

1. Preflight real para `worker` e `workflow-validator` (ferramentas de colaboração e contratos comportamentais em message);
2. `execute`: checkpoint `running` → one worker → inspect write set/evidence;
3. child after that worker must be a single `workflow-validator`, never `artifact-guardian`; without positive approval the task doesn't close;
4. only then return task/phase, plan/manifest/`State.Plan`, resumes, loop line to terminal;
5. repeat root E2E, clean checkpoint, single `artifact-guardian`.

Rejected outcome/E2E → E2E `pass`, root guardian or `converged` jump is forbidden. Other sub-features stay terminal. Fix changes requirement/contract/solution/plan tasks → don't preserve approvals: invalidate downstream artifacts, route to `manifest`/replan.

### Pre-Guardian Checkpoint

Persist `Integration > E2E`, lines, resume point first. Then, in a new tool round, re-read only `loop.md`, each full `manifest.md`/`plan.md` and evidence referenced by `Integration > E2E`; confirme itens 1–4. Any `write`, `edit`, `bash` or child after those reads invalidates the checkpoint: mutate, repeat the whole reading round. Guardian must be the call immediately after the last `read` of a clean checkpoint.

## Decomposition

Decide by criteria, not convenience:

| Signal | Decision |
|---|---|
| Cohesive surface, small/medium, no independent increments | 1 feature (single manifest) |
| Independent surfaces, large, or increments that deliver/validate alone | N sub-features |
| Sub-feature B needs A's contract, or shares write set | sequential |
| Disjoint write sets + independent validation | parallel → 1 worktree per feature |

Same disjoint write-set rule as `plan` (task parallelism), raised to feature level. Never parallelize features sharing file, migration, contract or validation sequence.

## Stop Conditions

Stop when (preference order):

- **Converged**: `Root Completion Gate` fully satisfied; whole objective approved by root Outcome Guardian.
- **Blocked**: product decision or external dependency blocks safe progress; record exact blocker, ask the user.
- **Ceiling**: after a new root failure, before opening another correction, `Iterations used` ≥ `Iteration budget` (default 5), or 3 consecutive iterations produced no new evidence; stop, report state, remaining gap, next action. Record `Status: ceiling` in `loop.md`.

Never iterate silently or declare `converged` without evidence. Each iteration must change something measurable in artifact or verifiable evidence.

### Apoio consultivo do JEV

Quando um gap confirmado tiver causa/camada ambígua ou parecer repetição descrita com outras palavras, leia [../jev/SKILL.md](../jev/SKILL.md) durante o diagnóstico, antes de reabrir a correção. Envie objetivo, evidência da falha e as entradas relevantes do Convergence Ledger.

- Use Noul para comparar pares de falhas: descrevem o mesmo gap e causa? Use Choice entre `spec`, `ux`, `arch`, `plan`, `implementation`, `integration` e `unclear` para sugerir a camada a investigar.
- Registre o sinal em `loop.md`; confirme a causa nas fontes. Ceiling, contagem de iterações, Anti-thrash e Root Completion Gate mantêm suas regras, sem alteração por JEV.
- Execute consultas e registros antes do Pre-Guardian Checkpoint. Nenhuma chamada ao helper entre a releitura final e o guardian; preserve worker → validator → guardian e nunca introduza um child extra ou substitua E2E/Outcome Guardian.

### Anti-thrash

- Same `gap`+`cause` pair **2×** in Convergence Ledger → `Status: blocked` (no blind reexecution).
- Oscillation (e.g., `impl`→`integration`→`impl` on same gap) → `blocked` on 2nd lap.
- Iteration counts as progress only if ledger records new evidence (path, command, commit, test) distinct from previous.

### Iteration counting

- `Iterations used` belongs only to the root loop; starts `0`.
- Never increment on initial pass or for manifest, artifact, local guardian, sub-feature, batch, worker, validator, task or plan phase.
- After `Integration > E2E` failure or any root Outcome Guardian rejection (incl. premature metadata/status): check ceiling; with budget, increment exactly once before fixing or repeating the guardian.
- Each increment → one numbered Convergence Ledger entry with concrete `gap` and `cause`. `gap: none` lines are not iterations; must not exist.
- Initial pass converges → keep `Iterations used: 0` and `Convergence Ledger: - none`; no `0` entry, success summary or `gap: none`.
- On resume, reconcile `Iterations used` with those root entries before acting; task/phase-derived counts must be corrected, not preserved.

## Worktrees & Merge

- Leia `../worktree/SKILL.md`; respeite helpers do projeto e slots disponíveis. Batches maiores viram waves independentes.
- `spawn_agent` não configura cwd: informe o caminho canônico na message e exija esse workdir em todas as ferramentas do child.

- Parallel features with disjoint write sets → one isolated worktree each.
- Never let workers of different features write to the same working tree.
- After a parallel batch, merge worktrees in DAG order; resolve conflict as blocker (never overwrite a parallel change); only then run E2E integration.
- Integration fails → record gap, route fix to the right feature/layer; never fix inline.

## `loop.md` Template

```markdown
# {Objective} — Loop

Status: running | converged | blocked | ceiling
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}
Iteration budget: 5
Iterations used: {0}

## Objective

- Expected result: {what must be true at the end}
- Acceptance evidence: {observable proof at result level}

## Strategy

- Decomposition: single | decomposed(N)
- Execution: sequential | parallel
- Rationale: {why this strategy}

## Sub-features

| Feature | Dir | Batch | Depends on | Write set | Worktree | manifest | execute | Verify | Status |
|---|---|---|---|---|---|---|---|---|---|
| {name} | {dir} | {B#} | {features or none} | {paths} | {branch/path or none} | missing/running/ready/done/blocked | pending/running/done/fail | pending/pass/fail | pending/running/done/blocked |

`Dir` é uma feature dir canônica `{project-root}/.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`. Feature única pode usar a dir do epic. Cada subfeature de uma decomposição, sequencial ou paralela, recebe sua própria dir canônica irmã. Sequenciais podem compartilhar checkout, mas nunca os mesmos artefatos. Paralelas usam worktrees próprios. Não crie subdiretórios `{epic-dir}/{nome}/`.

## Convergence Ledger

- none (while `Iterations used: 0`)
- {iter >= 1} | gap: {concrete description} | cause: {spec/ux/arch/plan/impl/integration} | action: {replan/reexec/redecompose} | evidence: {ref} | result: {running/pass/fail/blocker}

## Integration

- Merge: {status/order}
- E2E: {cross-feature evidence or pending; validation: referência a `validation.md` de cada feature com `Validation Progress`}

## Outcome Guardian

Status: pending | approved | rejected
Artifact: {epic-dir}/loop.md
Iteration: {Iterations used}
Evidence: {same reference as Integration > E2E}
- {finding/question/critique blocking the objective, or none}

## Resume Point

- Last completed sub-feature: {none}
- Next action: {action}
- Blockers: {none}
```

## Outcome Guardian

Após os itens 1–4 e um Pre-Guardian Checkpoint limpo em rodada anterior, lance artifact-guardian via spawn_agent({ task_name: "epic01_root_guardian_i00_a01", message: "Papel: artifact-guardian. Contexto mínimo, paths, write set e evidência exigida.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" }), com contexto mínimo — objetivo literal do épico, AGENTS.md, loop.md, manifests/plans das sub-features e evidência raiz produzida. Campos literais; nenhum omitido:

```text
spawn_agent({ task_name: "epic01_root_guardian_i00_a01", message: "Papel: artifact-guardian. Contexto mínimo, paths, write set e evidência exigida.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })
```

Guardian never edits files nor validates isolated task/phase/sub-feature (that's `execute`'s). It validates the **end-to-end objective**: combined sub-feature result delivers the objective, integration/acceptance works, practical evidence — no guesswork. Any incomplete line or `Integration > E2E: pending` forces `rejected`, even single-feature.

Only this call's `DELEGATION_RESULT`, with `artifact` resolving to the selected root `loop.md` and evidence tied to current `Integration > E2E`, may update the root Outcome Guardian. In `evidence`, tie each objective criterion to `pass|fail` + checked proof; use `questions`, `blockers`, `resume` for decision, gap, smallest fix. Unprovable origin/scope keeps `pending`; `status: rejected` opens a root iteration.

## Rules

- Loop objective = result achieved with evidence, not docs written or code that "looks right".
- A invocação autoriza autoria, execução, validação e iteração no escopo pedido. Expansão, ação destrutiva, produção e publicação externa exigem autorização específica; não solicite novamente autorização já registrada.
- Delegate authorship to `manifest`, execution to `execute`; never write `spec`/`ux`/`arch`/`plan` directly nor implement product.
- Every sub-feature goes through `manifest` (authorship + guardians) before `execute`.
- Parallel batches as batches: spawn first, wait later; one worktree per parallel feature; merge only afterwards.
- Never parallelize features sharing file, migration, contract or validation.
- Each iteration fixes the smallest point closing the gap; don't replan everything out of habit.
- Before replan, reexecution or merge, downgrade Outcome Guardian to `pending`; prior approval doesn't survive mutation/new evidence.
- Never declare `converged` with `Integration > E2E: pending`; single feature → record end-to-end acceptance evidence there.
- Hard blocker (product decision/external dependency) → stop and ask; don't invent answers.
- Respect `Iteration budget`; count only corrections opened by root failure per `Iteration counting`.
- Resume via dir or `loop.md`: same epic, start from resume point, revalidate state before acting.
- Aprendizados duráveis são candidatos; editar AGENTS, skills, ADRs ou memory exige task autorizada via worker.

## Checkpoint (mandatory)

Before **each** delegation to `manifest`/`execute`, merge or yielding, record in `loop.md`: `Updated:`, `Iterations used`, resume point, last Convergence Ledger line, Outcome Guardian. Never delegate with stale `loop.md`.

## State & Memory

- Source of truth is the file, not context. Write the delta to `loop.md` (and feature docs) before the next step (write-before-forget).
- Working context holds only: epic dir, current sub-feature/iteration, open blockers, next action. Rest is pointers (path + resume point), re-read on demand.
- Before yielding/compacting: real resume point and evidence in the file; collapse ledger to last 10 + rollup per sub-feature; discard `manifest`/`execute` transcripts (keep only {docs, evidence, gap}).
- Compact = project into a pointer, never invent. Summary never upgrades status. Divergence → file wins; re-read.

## Context Isolation

- Each delegation (`manifest`/`execute`/guardian) receives only objective/sub-feature, paths, feature dir, worktree, needed docs.
- Never use full session history as delegation context.
- `spawn_agent` indisponível → siga `../../references/CODEX_ADAPTATION.md`, registre blocker e nunca simule autoria, guardian ou execução inline.

## Final Response

Conclude with:

- `Objective`: verifiable objective and status (`converged` | `blocked` | `ceiling`).
- `Strategy`: decomposition, parallel/sequential batches and worktrees used.
- `Executed`: completed sub-features, replan/reexec iterations, merge/integration.
- `Evidence`: end-to-end result proof approved by the outcome guardian.
- `Pending`: blockers, open decisions or `none`.
- `Resume`: epic dir, resume point and next action.
