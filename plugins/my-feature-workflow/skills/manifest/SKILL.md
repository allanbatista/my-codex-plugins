---
name: manifest
description: Orquestra a autoria e revisão de manifest, spec, ux, arch, plan e validation em uma feature persistida. Use como `$my-feature-workflow:manifest` para criar, revisar ou retomar o planejamento completo; execução pertence a `$my-feature-workflow:execute`.
---

# Feature Manifest

## Runtime & Delegation

Leia `../../references/CODEX_ADAPTATION.md` para runtime Codex, delegação, isolamento, reconciliação de estado e checkpoints.

O manager de autoria coordena `spec`, `ux`, `arch`, `plan` e `validation` via children `delegate` usando `spawn_agent`, sem emitir invocações textuais entre skills. Execução: `execute`. Entry point externo: `$my-feature-workflow:loop`.

Escopo: somente os documentos de workflow da feature — nunca produto, testes, configs, migrations ou arquivos fora da pasta da feature.

Sem achismo: investigue primeiro, cite evidência concreta e registre como blocker/pending toda premissa não confirmada por arquivo, comando, log, teste, browser ou resposta do usuário.

## Workflow

1. Leia `AGENTS.md`, valide os paths e aplique o preflight de `../../references/CODEX_ADAPTATION.md` para `delegate` e `artifact-guardian`.
2. Input com diretório/arquivo de feature existente → selecione e releia os artefatos; não crie outra feature. Novo pedido → crie `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`. Orquestrado → use exatamente o diretório recebido; nunca derive subpastas novas.
3. Reconcilie status, perguntas, gates, guardians e evidências conforme a reconciliação de estado; o arquivo específico vence o manifesto.
4. Crie/atualize `manifest.md` com links, estado real e ponto de retomada.
5. Faça dispatch a partir do primeiro artefato ausente/bloqueado/inválido ou do ponto de retomada; não reinicie spec já `ready` e aprovada.
6. `spec`: handshake Autor → Guardian. Em `blocked`, persista `Clarifications Needed`, apresente ao usuário e ceda o turno; nunca responda por suposição.
7. Valid spec → apply **Solution Gate**: `Shared Contract` closed|none; UX/Arch recorded `not-applicable` or `draft` before delegation.
8. Each applicable solution: `Author → Guardian Handshake`; Dispare `ux` e `arch` com duas chamadas antes de aguardar, cada uma com write set exclusivo. Pass the spec's `Discovery Ledger` (`D#`). Product/contract questions return to spec.
9. Plan only when: spec + applicable solutions `ready` with guardian `approved`, non-applicable solutions explicitly `not-applicable`, shared contract closed|none.
10. `plan`: `Author → Guardian Handshake`. Product/contract blocker reopens the smallest source skill; manager never edits the leaf artifact.
10b. **User Scope Gate**: a autorização vive em `spec.md > Questions and Decisions` (`C#`) e o manifest espelha a referência com timestamp, ou `not-required`. Não peça novamente se o plano estiver dentro do envelope já autorizado. Expansão adicional ou `plan blocked` por Scope Budget exige evidência e confirmação sobre o resultado concreto; persista a decisão na spec via delegate e redespache o plano. Guardian não confirma escopo pelo usuário.
11. `validation`: write `validation.md` (Validation Plan before any validation; `Validation Progress` item a item) — `Author → Guardian Handshake`. Only when plan is `ready` with guardian `approved` AND (no expansion OR `Scope confirmed by user` recorded). Product/contract blocker reopens the smallest source skill; manager never edits the leaf artifact.
12. Re-read all artifacts; mark `ready` only with states/gates/guardians persisted and zero material questions.
13. Loaded by `loop` → no `Final Response`; return control to the loop's next step in the same turn. Standalone → respond per `Final Response`.

### Apoio consultivo do JEV

Quando artefatos válidos estruturalmente apresentarem possível divergência semântica, leia [../jev/SKILL.md](../jev/SKILL.md) durante a reconciliação, antes do próximo handshake. Envie somente os trechos conflitantes, requisito e decisões de origem.

- Use Noul: os documentos descrevem o mesmo comportamento/contrato? Uma solução ou tarefa altera escopo aprovado?
- Use o sinal para investigar e encaminhar a lacuna ao menor artefato responsável; o manager não corrige a folha nem resolve decisão do usuário por probabilidade.
- Resume Dispatch, precedência das superfícies, statuses e invalidações permanecem determinísticos. Registre o sinal no manifesto sem promover gates; guardian e User Scope Gate continuam obrigatórios.

### Resume Dispatch

| Real state | Next action |
|---|---|
| Spec missing/draft/blocked/rejected | `spec` |
| Spec ready; applicable UX/Arch incomplete | `ux`/`arch` |
| Solutions ready; plan incomplete | `plan` |
| Plan ready+approved; user scope gate open | manifest `blocked`; ask the user |
| Plan ready+approved; validation missing/draft/blocked ou guardian pending/rejected | `validation` no primeiro blocker corrigível; decisão material retorna à origem |
| Validation running/done/fail | Reconcilie com execute; não promova autoria nem reinicie validação por suposição |
| Material question open | manifest `blocked`; ask the user |
| All ready and approved | manifest `ready`; return to `loop` |

### Author → Guardian Handshake

1. Resolva o `SKILL.md` exato desta instalação; delegue a folha via `spawn_agent({ task_name: "f01_spec_author_i01_a01", message: "Papel: delegate. Leia o SKILL.md exato; edite somente a folha selecionada; receba paths, gates, contexto e evidência exigida.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`, com contexto mínimo e cwd da sessão raiz, conforme `../../references/CODEX_ADAPTATION.md`; nunca escolha skill somente pelo nome.
2. Re-read the artifact. Material question → persist `blocked` in the manifest, skip the guardian.
3. No questions, internal gates complete (except the self-referential approval gate) → delegate the rubric to `artifact-guardian`; it never edits files.
4. Rejeição → incremente somente a tentativa corretiva do artefato/causa e retorne feedback ao autor; decisão/evidência ausente mantém `blocked`.
5. Aprovado → reinvoque o autor somente para persistir o veredito, marcar o gate e promover `ready`. Compare o conteúdo com a revisão aprovada: mudança substantiva invalida o aceite e exige novo guardian. O estado no manifesto apenas espelha o guardian persistido na folha.

## Solution Gate

Precedence (apply in this order):

1. **`Validation surfaces`** define the technical scope. Mapping:
   - `frontend` → `$my-feature-workflow:ux`
   - `backend`, `API`, `job`, `consumer`, `infra`, `data`, `database`, `integration` → `$my-feature-workflow:arch`
   - `browser` without UI change → validation in `plan`/`execute` (harness); does not trigger `ux`
   - `browser` with UI/flow change → also triggers `ux`
2. **`Intent Classification`** only reduces the solution when **both** hold:
   - `User intent: punctual/localized`
   - `Coverage expectation: only affected flow`
   - And the relevant surfaces are a minimal subset (e.g., one handler, one component, one endpoint) with no new shared contract in `Shared Contract`
3. If `Intent Classification` and surfaces diverge, **surfaces win** — run applicable `ux`/`arch` or reopen the spec.
4. `Shared Contract` must be `closed` or `none` before spawning `ux`/`arch`; `pending` → re-invoke `spec`. Never parallelize a solution with an open shared contract.

Reference cases:

| Case | UX | Arch |
|---|---|---|
| Frontend only | `ux` | `not-applicable` |
| Backend/infra only | `not-applicable` | `arch` |
| Fullstack | `ux` ∥ `arch` | `ux` ∥ `arch` |
| Pure infra/config | `not-applicable` | `arch` |
| Correção pontual | Conforme superfícies afetadas | Conforme superfícies afetadas; somente sem superfície aplicável vai direto ao plan |

## `manifest.md` Template

```markdown
# {Feature} Manifest

Status: draft | ready | running | done | fail | blocked
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}

Spec: ./spec.md
UX: ./ux.md
Arch: ./arch.md
Plan: ./plan.md
Validation: ./validation.md
User Instructions: ./user-instructions.md
Iteration budget per artifact and repeated cause: 3
Iterations used: {Spec: 0, UX: 0, Arch: 0, Plan: 0, Validation: 0}

## State

- Spec: missing | draft | ready | blocked
- UX: missing | not-applicable | draft | ready | blocked
- Arch: missing | not-applicable | draft | ready | blocked
- Plan: missing | draft | ready | blocked | running | done | fail
- Validation: missing | draft | ready | blocked | running | done | fail
- Scope confirmed by user: {not-required | spec:C# @ timestamp | missing}
- Spec Guardian: missing | pending | approved | rejected
- UX Guardian: missing | not-applicable | pending | approved | rejected
- Arch Guardian: missing | not-applicable | pending | approved | rejected
- Plan Guardian: missing | pending | approved | rejected
- Validation Guardian: missing | not-applicable | pending | approved | rejected

## Current Resume Point

- Next action: {action}
- Owner/Subagent: {main | subagent-name | unassigned}
- Blockers: {none | blocker}
- Open clarifications: {none | {n} (ver spec.md)}
- Last resume check: {timestamp, command, or none}

## Evidence Index

- {link or command evidence}

## Latest Evidence

- {latest produced evidence or pending}
```

## Rules

- `manifest.md` is an index, not a substitute for `spec.md` or `plan.md`.
- Never assume status, resume point, blockers or evidence; confirm in docs/commands or record pending.
- User says "fix"/"implement"/"execute" → still refine artifacts via subagents and return to `loop`; only standalone invocation points to `$my-feature-workflow:execute`. No product patch.
- No extensive technical detail in the manifest.
- Spec returns `Clarifications Needed` → relay questions to user, re-invoke spec with answers; never `ready` with open clarifications nor answer by guessing.
- `spec.md` blocked on a product decision → leave `plan.md` missing or marked blocked.
- `plan.md` diverges from `spec.md` → stop and update the spec first.
- On completion, the manifest must point to enough evidence to validate the DoD.
- Never `ready` when the next run would have to guess contract, persistence, harness or target files.
- Apply the `Solution Gate` with surfaces > intent precedence; record `not-applicable` in the manifest when the skill creates no file.
- `not-applicable` in the manifest satisfies the solution gate; `missing` after the solution step is a blocker.
- Spec, applicable ux/arch, plan and validation guardians are always mandatory and independent (validation guardian required when a `validation.md` applies).
- **User Scope Gate** is mandatory on any spec expansion beyond the literal request: never dispatch `validation` or execution without `Scope confirmed by user` recorded in the manifest. Guardian approval never replaces user confirmation.
- **Iteration budget**: conte apenas tentativas corretivas por artefato/causa. Dispatch inicial e persistência normal de aprovação não consomem o budget; três tentativas sem nova evidência mantêm `blocked`.
- Spec changes invalidate UX/Arch/Plan/Validation and their guardians; UX/Arch changes invalidate Plan/Validation and their guardians; plan (or spec) substantive changes invalidate `validation.md` (draft + guardian `pending`) and its guardian. Persist the resets before the next dispatch.
- Registre candidatos duráveis no manifesto; promoção para AGENTS, skills ou ADR exige task autorizada via worker.
- Existing file/dir input → review mode: fix/refine `manifest.md`, `spec.md` and/or `plan.md` before concluding; never accept inherited `ready` unchecked.
- Never mark `done` with a pending question, blocker, `pending` evidence, rejected/pending guardian or undefined resume point in spec, plan or manifest.
- Execution, operational resumption or worker-coordination requests → route to `$my-feature-workflow:execute`.

## Checkpoint (mandatory)

Antes de cada chamada `spawn_agent` ou de ceder o turno, escreva em `manifest.md`: `Updated:`, status de Spec/UX/Arch/Plan/Validation e guardians, resume point e blockers. Nunca delegue com `manifest.md` desatualizado.

## State & Memory

- Source of truth is the file, not the context. Write the delta (status, resume point) to `manifest.md` before proceeding (write-before-forget).
- Context keeps only: feature dir, current artifact/step, open blockers, next action. Everything else is a pointer (path + resume point), re-read on demand.
- Before yielding the turn or compacting: ensure `manifest.md` reflects real state; discard subagent transcripts (keep only {produced docs, status, evidence}).
- Compacting = projecting into pointers, never inventing. A summary never upgrades status. On divergence, the file wins; re-read.
- No fechamento, retorne candidatos duráveis; não edite arquivos fora da feature.

## Context Isolation

- Never run spec/ux/arch/plan/validation inline when delegation is possible.
- Delegue spec, ux, arch, plan, validation e guardians via `spawn_agent` com `model: "gpt-6.1-sol"`, `reasoning_effort: "high"` e `fork_turns: "none"`, sempre com contexto mínimo (prompt por path; o child herda o cwd da sessão raiz).
- Run applicable `ux`/`arch` in parallel when supported; otherwise serialize; pass only the spec as anchor contract plus needed docs.
- Pass minimal context: request, paths, `AGENTS.md`, feature dir and relevant docs.
- `spawn_agent` indisponível → siga `../../references/CODEX_ADAPTATION.md`, registre blocker e nunca simule guardian ou autoria inline.

## Final Response

On completion, respond with:

- `Summary`: spec/plan/manifest created or refined and overall status.
- `Will be done`: planned scope in product language, no excessive detail.
- `Next action`: standalone → execution with `$my-feature-workflow:execute`; loaded by the loop → return to the controller; or needed clarification.
- `Pending`: blockers, open questions or `none`.
- `Evidence`: files read/updated and confirmed facts.
