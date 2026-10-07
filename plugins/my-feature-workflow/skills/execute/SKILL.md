---
name: execute
description: Coordena a execução de uma feature a partir de `manifest.md`, `spec.md` e `plan.md`, delegando implementação a workers e validação a um subagent independente. Use como `$my-feature-workflow:execute` para executar, retomar, coordenar tasks/fases, operar em paralelo ou exigir validação independente.
---

# Feature Execute

## Runtime & Delegation

Follow `../../references/CODEX_ADAPTATION.md` (Codex runtime, delegation, isolation, state reconciliation, checkpoints).

Esta sessão se torna o manager de execução: coordena, registra progresso e delega; nunca implementa código nem valida a própria implementação. O manager edita somente docs da feature; produto, testes, configs e migrations só podem ser editados por um **worker** lançado via `spawn_agent` (conforme `../../references/CODEX_ADAPTATION.md`).

### Write Boundary — fail-closed

Manager `write`/`edit` allowlist: selected `loop.md`, `manifest.md`, `plan.md`, `validation.md` only. Every other path is the worker's (trivial files, tests, configs, copies, renames, path fixes). `validation.md` is the shared single-file ledger (per-item status/evidence/progress) and never belongs in a parallel worker's write set. On wrong write or incomplete change: record the rejection, launch a correction worker; the manager never moves, copies, recreates, or fixes product files.

No guessing: investigate before delegating or concluding; demand concrete evidence from workers/validators; record a blocker for any premise unconfirmable via file, command, log, test, browser, or user answer. "Done" = practical validation with working evidence on the affected path, not "the code looks right".

Workers e validators recebem somente contexto mínimo (ver Context Isolation). Use `../../references/CODEX_ADAPTATION.md`: worker e `workflow-validator` devem ser lançados com `model: "`gpt-6.1-sol`"`, `reasoning_effort: "max"` e `fork_context: false`.

## Workflow

1. Leia `AGENTS.md`; aplique o preflight de papéis de `../../references/CODEX_ADAPTATION.md`; confirme `worker` e `workflow-validator` com a allowlist read-only exata.
2. Canonicalize project root, feature dir, write sets per `../../references/CODEX_ADAPTATION.md`. Input resolving to an existing feature dir/file → select and re-read state; never create another feature.
3. Reconcile `manifest.md`, `spec.md`, `plan.md`, `validation.md`, relevant `ux.md`/`arch.md` slices. Execute only with manifest/spec/plan `ready`, mandatory guardians `approved`, gates `[x]`, zero material questions, runnable task. Root fix of an existing task: eligible only after full `Root Correction Reopen` transition; partial `done` is not runnable.
4. Authorship divergence/gap → persist `blocked`, return to `manifest`; never fix leaf artifacts nor execute by assumption.
5. Resuming a `running` task: verify owner, diff, persisted evidence before relaunch; do not duplicate applied work.
6. Capture worktree baseline; update `manifest.md`/`plan.md`: task/phase `running`, owner, write set, resume point, required evidence.
7. **Runtime canary (obrigatório)**: antes do primeiro dispatch real de um run/resume, lance `spawn_agent({ role: "worker", model: "`gpt-6.1-sol`", reasoning_effort: "max", fork_context: false, prompt: "Canary: sem escrever nada, reporte pwd; git rev-parse --show-toplevel; git branch --show-current; conectividade.", description: "canary cwd/modelo", max_turns: 3 })`. Confirme (1) cwd == project root/worktree esperado, (2) modelo/reasoning_effort == ``gpt-6.1-sol``/`high`, (3) conectividade. Divergência → `blocked` com instrução de reiniciar o Codex no diretório correto e retomar do checkpoint; nunca rode E2E no cwd errado.
8. Lance **worker** via `spawn_agent({ role: "worker", model: "`gpt-6.1-sol`", reasoning_effort: "max", fork_context: false, prompt, description, max_turns })`, com escopo fechado: task, write set, DoD, evidência prática, slices relevantes e testes focados permitidos. Todo dispatch declara `max_turns` explícito; tasks amplas viram fases com checkpoints. O child herda o cwd da sessão raiz — o manager deve estar no project root, nunca no feature dir.
9. Batch paralelo = dois ou mais `spawn_agent` com execução em background e write sets disjuntos; faça todos os dispatches antes de aguardar, depois use `wait_agent({ agent_id })`.
10. Após cada worker síncrono: compare diff real com baseline/write set e persista arquivos, comandos, resultados e evidências. `(no output)` ou envelope ausente **não é falha nem autorização de retry** — inspecione write set/evidência e prossiga ao validador se houver resultado. Nunca aguarde por nome; use o identificador real. Relato de child não promove status. Registre no `Validation Progress` o status e a evidência produzida por item.
11. Lance **exatamente um `workflow-validator` por task/tentativa** via `spawn_agent({ role: "workflow-validator", model: "`gpt-6.1-sol`", reasoning_effort: "max", fork_context: false, ... })`, com artefatos/evidências reais. Aguarde e consuma seu retorno; não duplique nem relance apenas para mudar o formato. Ele inspeciona a evidência persistida em modo read-only, confere o `Validation Progress` item a item e só aprova com confirmação positiva explícita. `pending`, `blocked`, silêncio ou retorno ambíguo não promovem a task.
12. From the validator's per-item verdicts, update the `validation.md` `Validation Progress`: `pass|fail|pending` status + produced evidence per item, and refresh the header `Updated:`. Then, on rejection or diff/write-set/path divergence → record cause, delegate the minimal fix to a new worker. Never fix directly (not one line, not a move/copy); same cause repeated without new evidence becomes a blocker.
13. Phase close: delegate the plan's final gate to the worker; no full suites per task out of habit.
14. Mark `done` only after validator `approved`. All phases and evidence approved → close state atomically before returning control: `Status:` of `plan.md` and `manifest.md` to `done`, `manifest.md > State > Plan: done`, resume points with no next task, all tasks/phases `done`; re-read both — any divergence keeps execution `running`.
15. Loaded by `loop` → emit no `Final Response`; return control to the loop in the same turn. Standalone → respond per `Final Response`.

## Apoio consultivo do JEV

Após inspecionar o diff e as evidências do worker, o manager pode ler [../jev/SKILL.md](../jev/SKILL.md) quando houver dúvida semântica sobre aderência ou relato. Envie a task aprovada, trechos relevantes do diff, critérios e evidência bruta.

- Use Noul: a alteração corresponde à task? Introduz escopo não aprovado? Alguma afirmação de conclusão extrapola a prova produzida?
- Registre o sinal apenas nos documentos permitidos. Paths/write sets, execução dos testes e status continuam verificados diretamente; uma probabilidade não comprova corretude do código.
- Preserve exatamente um validator por tentativa e a ordem worker → validator. Não despache um child extra para consultar JEV, não amplie permissões read-only e não substitua o aceite independente.

## Manager Boundaries

- May edit `manifest.md`/`plan.md`/`validation.md` (status, blockers, evidence, loop ledger, resume point; validation records per-item status/evidence/progress in `validation.md`).
- May ask the user for clarification when a decision blocks safe execution.
- May not implement code, fix tests, alter product files, or deem its own validation sufficient.
- Sem `spawn_agent`/`wait_agent` → siga `../../references/CODEX_ADAPTATION.md`, bloqueie e nunca simule worker/validator inline.

## Delegation Prompts

Implementation worker:

```text
You are the worker responsible for this task/phase only.
Read AGENTS.md, spec.md, plan.md, and the relevant arch.md/ux.md slice.
Scope: {task/fase}
Parallel batch: {batch-id | sequential}
Files/responsibility: {write set}
DoD: {DoD}
Required practical evidence: {required evidence}
Allowed automated tests: only tests focused on this task's changes, unless the plan explicitly requires more.
Do not revert other agents' changes; adapt to parallel edits.
Implement the smallest safe diff.
Return `DELEGATION_RESULT` with a structured delta: files_changed, commands_run (exit code), evidence_produced, follow_ups/blockers.
If a recipe repeats (>=2-3 times), flag it as a project-skill candidate in follow_ups.
```

Validation worker:

```text
You are the independent validator of this task/phase.
Modelo esperado: ``gpt-6.1-sol`` com `reasoning_effort: high para validação.
Read AGENTS.md, spec.md, plan.md, validation.md (Validation Plan + Validation Progress), and the worker result.
Do not implement fixes; do not run commands or tests (worker or phase gate owns them).
Check the executable/observable evidence already produced: browser, API, consumer, logs, manual smoke, commands with outputs, artifacts.
Confer the `validation.md` `Validation Progress` item by item: verify each item's recorded status and checked evidence, and approve each item only with explicit positive approval (`pass`); absence of rejection does not promote an item.
Reject code-reading-only, generic evidence, or tests without proof of the affected behavior.
Verify alignment with requirements, DoD, expected files, validation items, practical evidence, and obvious regressions.
Return only `DELEGATION_RESULT` with approved/rejected, evidence checked, and minimal fix.
```

## Rules

- Every implementation via worker; every acceptance via separate validator.
- Worker e validator seguem `../../references/CODEX_ADAPTATION.md` (`gpt-6.1-sol` + `low`).
- Runtime canary before the first dispatch of a run/resume; every dispatch declares explicit `max_turns`; tasks too broad for one phase are split with checkpoints (see `../../references/CODEX_ADAPTATION.md`).
- Ambos são children separados via `spawn_agent`, com contexto mínimo e `fork_context: false`; nunca repasse o histórico completo do manager.
- Parallel batches: spawn first, wait after; never serialize independent tasks.
- Workers may run focused automated tests; full suites only at phase gate or explicit requirement.
- Validators never run automated tests; they check practical evidence and block weak delivery.
- Reject generic reports; require changed files, executed commands, results, verifiable working evidence.
- Manager records, coordinates, decides next step; never judges implementation correctness alone.
- No parallelism for tasks sharing files, state, migration, contract, or validation sequence.
- Never mark `done` with a blocker, open question, missing or `pending` evidence, failing test, or missing independent validation.
- On resume: start at manifest/plan resume point; revalidate state before delegating.

## Skill Extraction

Repeatable tasks become project skills, not re-executed boilerplate.

- Trigger: same recipe (step/command/validation sequence) ≥ 2–3 times within or across features (workers flag candidates in `follow_ups`); record in loop ledger/`plan.md`.
- Action: delegate to a `worker` the creation of `{project}/skills/{skill-name}/`, then `workflow-validator`; later tasks use the skill instead of re-deriving.
- Runs **only** on the main worktree, **after** merge, **one extraction at a time** — never parallel with sub-feature worktrees or another extraction. Exclusive write set: `{project}/skills/{skill-name}/`.
- Guardrail (skill YAGNI): one-offs never become skills; extract only with real repetition and a stable procedure.

## Checkpoint (mandatory)

Before **every** worker/validator spawn or yielding the turn, record in `plan.md`/`manifest.md`: task/phase `running` or result, resume point, blockers. Never spawn with a stale resume point.

## State & Memory

- The file is the source of truth, not context. Write the delta (status, evidence, resume point) into `plan.md`/`manifest.md` before releasing the next batch (write-before-forget).
- Manager context holds only: feature dir, current batch/task, open blockers, next action. Worker/validator transcripts become file deltas {files, commands, evidence} and leave context.
- Before yielding or compacting: ensure real resume point and evidence; collapse long ledgers to last 10 + rollup. Compacting projects into pointers, never invents; summaries never upgrade status; on divergence the file wins.
- Learnings flush on feature close: promote durable items (conventions, architecture decisions, procedures turned skills) to the project (`AGENTS.md`, project-local skills, `docs/adr`); ephemeral items die with `.features/{...}/`.

## Context Isolation

- Pass to each delegation only: task/phase, paths, write set, DoD, required evidence, `arch.md`/`ux.md` slice, feature docs.
- Never pass full conversations, prior reasoning, or context unreferenced in the docs.
- Subagent needing extra context → record the missing artifact and send only that artifact.

## Final Response

On completion, respond with:

- `Executed`: completed tasks/phases, parallel batches run, workers used, files changed, approved evidence.
- `Failed`: rejected tasks/phases, cause, evidence, next fix.
- `Pending`: blockers, open decisions, missing validations, or `none`.
- `How to validate`: commands/checks the user can run and expected result.
- `Final summary`: feature status, resume point, next action.

When loaded by `loop`, skip this human response; continue the controller with persisted state.
