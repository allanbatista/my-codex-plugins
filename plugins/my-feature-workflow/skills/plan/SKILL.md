---
name: plan
description: Cria ou revisa plan.md compacto para mudanças locais, ou plano técnico completo a partir da spec e soluções aplicáveis. Use como `$my-feature-workflow:plan` para planejar; execução pertence a `$my-feature-workflow:execute`.
---

# Feature Plan

## Runtime & Delegation

Read and follow `../../references/CODEX_ADAPTATION.md` for Codex runtime, delegation, isolation, state reconciliation and checkpoints.

Autoria e guardian usam os parâmetros por papel de CODEX_ADAPTATION.

Escopo: plan.md; em autoria compacta standalone, também o registro literal user-instructions.md. Nunca produto, testes, configs ou migrations.

No guessing: investigate before concluding, cite concrete evidence, register as blocker any premise unconfirmable via file, command, log, test, browser or user answer.

Invoked by another feature-workflow skill? Run as child `delegate`, contexto mínimo (fresh) (see `../../references/CODEX_ADAPTATION.md`), receiving only request, project root, feature dir and needed docs.

## Perfil compacto

Resolva o perfil conforme CODEX_ADAPTATION antes dos pré-requisitos completos. Para `compact`, leia `../../references/COMPACT_PLAN.md`, confira elegibilidade e escreva o plano curto com contrato, tasks, ambiente, V#, orçamento e retomada. Spec/UX/Arch/validation separados não são pré-requisitos.

Planeje no checkout/branch atuais quando adequados. Proposta de branch/worktree novo não autoriza sua criação: exige pedido específico ou resposta afirmativa do usuário a uma pergunta explícita. Registre esse pré-requisito antes de planejar execução dependente; não interprete desenvolvimento, isolamento ou paralelismo como autorização.

Orquestrado: retorne draft e a revisão produzida; o manager executa o guardian e registra a aprovação sem chamar novamente o autor. Standalone: faça uma conferência independente e persista seu veredito. Correção substantiva volta à autoria; o validator da execução aprova os resultados, não o guardian do roteiro. Depois encerre esta skill e retorne a execute pelo manager.

As seções restantes descrevem o perfil `full`.

## Workflow

1. Read project `AGENTS.md`.
2. Determine mode: **standalone** (direct invocation) or **orchestrated** (child of `manifest`). If input is a feature dir or file, read existing artifacts before deciding status.
3. Locate the feature `spec.md`. If missing, register blocker and return to manager; do not emit `$my-feature-workflow:spec`. Read `ux.md` and `arch.md` when present (solution sources: usability/architecture); reconcile contract conflicts, register blocker if unresolvable.
4. Review existing state: open questions, contradictory decisions, weak DoD, missing contract/persistence/validation handoff, spec/plan/manifest divergence, missing evidence.
5. If `spec.md` is `draft` or `blocked`, do not invent product decisions; record the block.
6. Preflight before planning implementation: AGENTS, Graphify when present, worktree, affected contracts, existing/new files, available validation commands.
7. Produce `Impact Map` before phases/tasks: affected surfaces, evidence, files/owners, need for change, validation, risk. Backend tasks derive from `arch.md` decisions; frontend tasks from `ux.md`. The plan reconciles both parallel solutions.
8. Each task/phase derives from one or more `Impact Map` rows.
9. Build a DAG of phases/tasks: dependencies, write sets, shared validations, sync points.
10. Group parallel batches when tasks/phases are independent, have disjoint write sets and own validation.
11. If contract, persistence, validation handoff, Impact Map or target files are ambiguous, register blocker in `plan.md` with `Escalation: spec | ux | arch | manifest` and return to manager — this skill never edits `spec.md`/`ux.md`/`arch.md`; never create an executable plan by guessing.
12. Create/update only `plan.md`.
13. Orquestrado: retorne draft/blocked; o manager executa o guardian e persiste os campos administrativos na revisão aprovada. Standalone: delegue a rubrica ao guardian. Não exija reinvocação para gravar aprovação.
14. Após `plan.md` ficar `ready` com guardian `approved`, encerre esta skill. O manager despacha `validation`; standalone indica essa próxima etapa. Esta skill não escreve nem delega `validation.md`. Execução permanece bloqueada até o plano de validação estar `ready` e aprovado.
15. Rejeição exige ajuste mínimo dentro do orçamento da fase, incluindo autoria e preparo. Siga ceiling/blocked de CODEX_ADAPTATION.
16. Durante execução, `execute` atualiza status e evidência antes/depois de cada task.
17. Orchestrated: return only the `Delegation Result` (see `../../references/CODEX_ADAPTATION.md`); else respond per `Final Response`.

## Apoio consultivo do JEV

Quando a reconciliação de soluções ou cobertura de tarefas deixar dúvida semântica, leia [../jev/SKILL.md](../jev/SKILL.md) antes do guardian. Envie os requisitos aprovados, trechos de UX/Arch, Shared Contract, Impact Map e tarefas candidatas.

- Use Noul por requisito: há tarefa que entrega seu resultado? A tarefa adiciona escopo não aprovado? A solução contradiz UX, Arch ou o contrato compartilhado?
- Use o resultado para investigar a divergência e escalar ao artefato responsável; não para inventar uma decisão pendente.
- DAG, interseção de write sets, paths, contagens e Scope Budget Gate continuam com checks determinísticos. JEV não aprova o plano nem autoriza paralelismo ou expansão.

## Template

```markdown
# {Feature} Execution Plan

Workflow profile: full
Status: draft | ready | blocked | running | done | fail | ceiling
Spec: ./spec.md
Updated: {YYYY-MM-DD HH:MM}

## Execution Rules

- Update status before and after each task.
- Never mark `done` without practical working evidence.
- Record real files when they diverge from planned.
- Record blockers with cause, impact and next action.
- Do not start implementation if contract, persistence, validation handoff or target files require guessing.
- Focused automated tests belong to the task worker; the broad suite belongs to the phase-final gate.

## Readiness Gates

- [ ] `AGENTS.md` read.
- [ ] Solution consumed: applicable `ux.md`/`arch.md` read and reconciled (or `not-applicable`).
- [ ] Graphify checked and used when configured.
- [ ] Dirty worktree recorded, with rule not to overwrite parallel changes.
- [ ] Public/internal contracts and persistence defined or marked `none`.
- [ ] Existing/new target files verified.
- [ ] Impact Map complete, with evidence per surface.
- [ ] `Size Estimate` per phase filled and consistent with the Impact Map; the Scope Budget Gate passed or the plan is `blocked` with `Escalation: manifest`.
- [ ] `validation.md` defined as the source of the validation harness/evidence (single source of truth) once authored by `validation`.
- [ ] Guardian approved the plan against spec and applicable solutions (`ux`/`arch`).

## Impact Map

| Surface / R# / AC# | Evidence | Why it matters | Files/Owners | Change? | Validation | Risk/Notes |
|---|---|---|---|---|---|---|
| {backend/frontend/job/infra/API/browser/etc.} | {file, command, log, test, browser or decision} | {impact on requirement} | {paths/owners} | {yes/no/pending} | {concrete check} | {risk or blocker} |

## Size Estimate

| Phase | Product files/lines | Tests files/lines | Preparation helpers/files/lines | New surfaces | Vs literal request |
|---|---|---|---|---|---|
| {Phase N} | {n/n} | {n/n} | {n/n/n; reutilização existente} | {APIs/tables/jobs/screens/packages/workflows} | {same magnitude / expansion} |
| **Total** | {n/n} | {n/n} | {n/n/n} | {count} | {verdict} |

Preparação declara método existente, resultado esperado, custo/limite e write set. Sandbox/cópia de dependências/wrappers novos precisam de risco concreto e do menor mecanismo suficiente; não são requisitos padrão. Inclua esse trabalho na fase, sem orçamento paralelo oculto.

## Phase Budget and Timing

- Correction budget per phase: {limite proporcional; default 3}
- Corrections used: {inclui autoria, ambiente, código e revisão; preservar ao retomar}
- Antes da primeira execução, incorpore as rodadas de autoria já registradas pelo manifest; não zere o contador ao criar este plano.

| Etapa/fase | Início | Fim | Duração observada | Rodada / causa / próximo passo |
|---|---|---|---|---|
| {planejamento/preparação/implementação/testes/revisão} | {timestamp} | {timestamp/pending} | {duração/pending} | {none ou rodada consolidada} |

Use CODEX_ADAPTATION para contagem, medição e ceiling. Registre só dados observados, sem executar outro agent ou teste para produzir telemetria.

Scope Budget Gate: compare produto, testes e preparo com a autorização registrada. Mais de 2.000 linhas executáveis estimadas, 8 arquivos executáveis novos ou 3 superfícies novas exige revisar tamanho/decomposição e necessidade do preparo. Tamanho isolado não exige nova autorização quando o escopo já está coberto; expansão real não autorizada mantém blocked e retorna ao manifest.

## Phase 0: Preflight

Status: pending | running | done | fail
Owner/Subagent: main
Dependencies: none
DoD:
- [ ] Execution can start without guessing decisions.
Required Evidence:
- `AGENTS.md` read, Graphify/worktree verified, Impact Map complete, target files verified, validation commands defined → pointer to `./validation.md` (single source of truth for the harness/evidence).
Produced Evidence:
- {pending}
Blockers:
- {none}

## Phase 1: {Name}

Status: pending | running | done | fail
Owner/Subagent: {main | subagent-name | unassigned}
Dependencies: {none | phase/task}
Parallel Group: {sequential | batch-id}
DoD:
- [ ] {Verifiable phase outcome}
Required Evidence:
- Pointer to `./validation.md` (single source of truth for the harness/required evidence; DAG/write sets/DoD remain in this plan).
Produced Evidence:
- {pending}
Blockers:
- {none}

### Task 1.1: {Name}

Requirements: {R# / AC#}

Status: pending | running | done | fail
Owner/Subagent: {main | subagent-name | unassigned}
Parallel Group: {sequential | batch-id}
Planned Files:
- {path}
Write Set:
- {paths/patterns owned by this task}
Actual Files:
- {pending}
DoD:
- [ ] {Verifiable task outcome}
Required Evidence:
- Pointer to `./validation.md` (single source of truth for the harness/required evidence; DAG/write sets/DoD remain in this plan).
Produced Evidence:
- {pending}
Blockers:
- {none}

## Parallelism

- Batch 1: {independent tasks/phases that can start together}
- Batch 2: {tasks/phases released after Batch 1}
- Must stay sequential: {tasks/phases with dependency, shared write set or blocking validation}
- Synchronization points: {where to wait for validation before the next batch}

## Validation Harness

Pointer to `./validation.md` (single source of truth for the validation harness and required evidence, authored by the `validation` delegate): baseline, task-scoped tests, integration/API/consumer, browser/UI, phase-final validation, practical evidence, Graphify and the regression loop are defined there, not in this plan. This plan keeps DAG, write sets, DoD and the Impact Map.

## Loop Ledger

- {timestamp} | Command: {cmd} | Result: {pass/fail/blocker} | Next action: {action}

## Guardian Review

Status: pending | approved | rejected
Evidence:
- {critério: pass|fail — prova inspecionada}
Questions:
- {none | questions blocking execution}
Critiques:
- {none | critiques blocking execution}
Required Changes:
- {none | mandatory adjustments}

## Resume Point

- Last completed task: {none}
- Next task: {task}
- Current blockers: {none}
```

## Artifact Guardian

Standalone runs `artifact-guardian` after updating `plan.md`; orchestrated leaves the guardian to the manager after receiving the artifact.

Guardian never edits files. It validates adherence to spec and applicable solutions (`ux`/`arch`), Impact Map, target files, write sets, DAG, parallel batches, sync points, validation handoff, DoD, blockers, resume point and evidence without guessing.

Mandatory rubric; record each result in the `evidence` field of the canonical `DELEGATION_RESULT`:

- [pass/fail] Cada R#/AC# tem Impact Map e task/fase correspondente ou not-applicable justificado; toda task referencia seus R#/AC#.
- [pass/fail] Impact Map covers all `Validation surfaces` of the spec (or justifies `not-applicable`).
- [pass/fail] Frontend tasks derive from `ux.md`; backend tasks from `arch.md` (or spec when solution N/A).
- [pass/fail] `ux`↔`arch`↔`Shared Contract` conflicts resolved in the plan or escalated with explicit `Escalation`.
- [pass/fail] Write sets, DAG, batches and sync points are explicit and safe.
- [pass/fail] Estimativa inclui produto, testes e preparo; método e custo são proporcionais. Escopo expandido sem autorização bloqueia; orçamento de correções inclui toda a fase.
- [pass/fail] O plano mapeia requisitos/superfícies para o futuro `validation.md`, com aplicabilidade e resultado observável esperado. Esse arquivo não precisa existir durante o guardian do plano.

Any `fail` forces `status: rejected`. Copy `evidence`, `questions`, `blockers` and `resume` to `Guardian Review`; fix `plan.md` when the answer is available or register blocker with `Escalation` when decision/evidence is missing. Use `Status: ready`/`done` only with guardian `approved`.

## Rules

- Allowed statuses: `draft`, `ready`, `blocked`, `running`, `done`, `fail`, `ceiling`.
- Never plan files/commands/harness/dependencies/parallelism by assumption; confirm in repo or register blocker.
- Never mark `plan.md` executable without a complete `Impact Map` and a complete `Size Estimate`.
- Scope Budget Gate distingue tamanho de expansão real; autorização existente cobre seu envelope. Guardian não autoriza expansão nem preparo fora do escopo.
- Every task/phase must reference a mapped surface; surface without evidence becomes blocker/pending.
- Prefer parallelizable plans when safe: split tasks by disjoint write set, independent contract and own validation.
- Do not serialize independent tasks for convenience; record an explicit parallel batch.
- Do not parallelize tasks sharing files, migrations, state, contract, critical fixtures or sequential validation.
- Even on "fix"/"implement"/"execute" requests, create/refine `plan.md` and return to the manager; only standalone points to `$my-feature-workflow:execute`. No product patches.
- Every phase/task needs own DoD, owner/subagent, planned/actual files, required/produced evidence and blockers.
- Every feature needs `Phase 0: Preflight` and `Readiness Gates`.
- The validation harness/evidence (baseline, focused tests, integration, browser, phase-final validation, practical evidence, regression loop) live in `validation.md` (single source of truth), authored by the `validation` delegate; `plan.md` only points to `./validation.md` and keeps DAG/write sets/DoD.
- A referenced test that does not exist yet must appear as a planned new file.
- After `plan.md` is `ready` + `approved`, the next authorship stage is `validation` (delegate that authors `validation.md` with its own guardian); do not start execution while `validation.md` is absent or its guardian is `pending`/`rejected`.
- No full suite per task: focused automated tests per task; broad suite/final checks at phase close.
- Done requires practical working evidence, not code review or diff reading.
- Parallelize only independent tasks; record dependencies, write sets and sync points.
- For long-running work, keep checkpoints, evidence and resume point.
- On receiving an existing file/dir, treat as review: fix/refine `plan.md` before concluding; never accept inherited ready status unchecked.
- If review reveals a pending product decision, register blocker in `plan.md` with `Escalation: spec` (or `ux`/`arch`) and return to `manifest` — do not edit other artifacts.
- Never mark `done` if any phase/task still has a blocker, `pending` evidence, unproven DoD or unapproved guardian.
- Não edite `manifest.md`; retorne status, blockers e resume point ao manager.
- Execution, operational resume or worker coordination requests: forward to `$my-feature-workflow:execute`.
- Do not accept a generic guardian; it must list verified evidence or block with objective question/critique.

## Skill Extraction

Repetitive work becomes a project skill, not boilerplate copied into the plan.

- Trigger: the same recipe (sequence of steps/commands/validation) appears in ≥ 2–3 tasks/phases of the plan, or in previous features. Record the candidate as a note in `plan.md`.
- Ação: registre somente o candidato. Task de extração exige autorização específica, write set exclusivo e worker → validator.
- Extraction runs **only** in the main worktree (base branch), **after** merging parallel features, **one at a time** — never parallel to another extraction or sub-feature worktrees. Exclusive write set: `{project}/skills/{skill-name}/`.
- Guardrail (skill YAGNI): one-off does not become a skill. Plan extraction only with real repetition and a stable procedure.

## Checkpoint (mandatory)

Antes do lote/guardian/handoff, registre o delta relevante em plan.md, incluindo tempo observado e orçamento da fase. Leituras e atualizações administrativas não invalidam aprovações.

## State & Memory

- File is the source of truth, not context. Write the delta to `plan.md` (status, evidence, loop ledger, resume point) before proceeding (write-before-forget).
- Context holds only: feature dir, current phase/task, open blockers, next action. Everything else is a pointer (path + resume point) re-read on demand.
- Before handing off/compacting: ensure real resume point/evidence in file; collapse `Loop Ledger` to last 10 + per-phase rollup; discard subagent transcripts (keep only {files, commands, evidence}).
- Compact = project into pointers, never invent. A summary never upgrades status (pending→done). On divergence, the file wins; re-read.
- Registre candidatos duráveis no plano; promoção para documentação ou skills de projeto exige task autorizada.

## Context Isolation

- With a manager, accept orchestrated invocation as child `delegate`, contexto mínimo (fresh) (see Runtime & Delegation).
- Do not inherit irrelevant manager-session context.
- Pass only minimal artifacts: request, paths, `AGENTS.md`, `spec.md`, applicable `ux.md`/`arch.md`, feature docs.
- Orchestrated mode: no guardian, no user conversation; return the `Delegation Result` (step 16).

## Final Response

Reply with:

- `Summary`: technical goal of the plan and status.
- `Will do`: main phases/tasks, parallel batches and sync order.
- `Mapped impact`: affected surfaces and main evidence.
- `Planned validation`: superfícies e resultado observável esperado, com próximo passo em `./validation.md`; não duplique comandos.
- `Open items`: blockers, open decisions or `none`.
- `Evidence`: files read/updated and confirmed facts supporting the plan.

Orchestrated mode: replace the human answer with the `DELEGATION_RESULT`.
