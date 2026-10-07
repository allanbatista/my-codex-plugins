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

Workers e validators recebem somente contexto mínimo (ver Context Isolation). Use `../../references/CODEX_ADAPTATION.md`: worker e `workflow-validator` devem ser lançados com `model: "gpt-6.1-sol"`, `reasoning_effort: "high"` e `fork_turns: "none"`.

## Workflow

1. Leia `AGENTS.md`; confirme as ferramentas de colaboração conforme `../../references/CODEX_ADAPTATION.md`. Declare o write set do worker e o contrato read-only do validator em `message`; o runtime não seleciona permissões por papel. Capture baseline e confira o diff após cada child.
2. Canonicalize project root, feature dir, write sets per `../../references/CODEX_ADAPTATION.md`. Input resolving to an existing feature dir/file → select and re-read state; never create another feature.
3. Reconcilie todos os artefatos. Novo dispatch exige manifest, spec, soluções aplicáveis, plan e validation `ready`, guardians obrigatórios `approved`, gates preenchidos, Shared Contract `closed|none`, escopo confirmado ou `not-required` e nenhuma pergunta material. Em retomada, manifest/plan/validation podem estar `running` com owner, target, baseline, evidência e resume point confirmados. Correção raiz exige a transição completa `Root Correction Reopen`, com task e itens `V#` afetados em `pending`; estado `done` parcial não autoriza execução.
4. Authorship divergence/gap → persist `blocked`, return to `manifest`; never fix leaf artifacts nor execute by assumption.
5. Resuming a `running` task: verify owner, diff, persisted evidence before relaunch; do not duplicate applied work.
6. Capture worktree baseline; update `manifest.md`/`plan.md`: task/phase `running`, owner, write set, resume point, required evidence.
7. Antes do primeiro dispatch de cada worktree em um run/resume, lance `spawn_agent({ task_name: "f01_worktree_canary_r01_a01", message: "Papel: canary read-only. Sem escrever, reporte pwd, git rev-parse --show-toplevel, git branch --show-current e disponibilidade das ferramentas do plano. Encerre após estes checks.", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`. Confirme root/branch e acesso necessários. Registre modelo/esforço solicitados; autorrelato não comprova modelo efetivo. Divergência de diretório ou rejeição do dispatch mantém `blocked`.
8. Lance worker com `spawn_agent({ task_name: "f01_t01_worker_i01_a01", message: "{prompt de implementação abaixo, preenchido com root, task, write set, DoD, evidência e limite de trabalho}", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`. Use nome único por task/tentativa. Informe o caminho canônico; o child deve confirmar o diretório antes de qualquer escrita. Tasks amplas viram fases com checkpoints.
9. Confira slots disponíveis com `list_agents`. Batch paralelo exige write sets, bancos/schemas, fixtures, outputs, portas e operações Git disjuntos. Capture baseline por task, dispare todo o lote e só depois use `wait_agent({ timeout_ms: 30000 })`. Persista targets retornados e correlacione updates pelo remetente.
10. Após cada worker, compare diff com baseline/write set e persista arquivos, comandos, resultados e evidência sem segredos. Silêncio ou envelope ausente não autorizam retry: inspecione o resultado e confira o owner antes de relançar. Registre itens produzidos como `pending` para conferência independente.
11. Lance exatamente um validator por task/tentativa com `spawn_agent({ task_name: "f01_t01_validator_i01_a01", message: "{prompt de validação abaixo; read-only; artefatos e evidências reais}", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none" })`. Só aprovação positiva explícita promove itens; `pending`, `blocked`, silêncio ou mutação pelo validator invalidam o aceite.
12. Atualize `Validation Progress` e `Updated:` com o veredito por item. Rejeição exige causa e correção mínima via `followup_task` no worker disponível; novo owner só com motivo registrado. Nova evidência exige um validator da nova tentativa. Três tentativas com a mesma causa sem avanço de evidência mantêm `blocked`; o manager nunca corrige produto.
13. Fechamento de fase: um worker executa o gate final aplicável do plano, incluindo E2E quando houver comportamento executável; persista a evidência como `pending` e submeta a um validator próprio dessa tentativa. Não repita suites amplas por task sem necessidade.
14. Marque task/fase `done` somente após o aceite correspondente. Todos os itens `V#` em `pass` e nenhum blocker → feche `validation.md`, `plan.md`, `manifest.md` e `State > Plan`/`Validation` como `done`, com tasks/fases completas e resume points sem trabalho. Releia todos; divergência mantém execução `running`.
15. Loaded by `loop` → emit no `Final Response`; return control to the loop in the same turn. Standalone → respond per `Final Response`.

## Validation Correction Reopen

Quando validação standalone rejeitar um produto já planejado, a autorização existente deve cobrir a correção. O manager de execute confirma a causa, a task original e guardians válidos; sem task/artefatos aprovados, retorne à autoria via manifest. Novo requisito, contrato ou método invalida aprovações downstream e exige revisão da origem.

Para a mesma task e método já aprovados, persista e releia: plan/manifest/validation em `ready`; State > Plan/Validation em `ready`; task/fase e V# afetados em `pending`; evidências anteriores invalidadas; resume apontando para a correção. Preserve guardians apenas se o roteiro/contrato não mudou. Depois use worker → validator e o fechamento normal, sem escrita de produto pelo manager. Esta transição também é exigida no handoff standalone; `fail` não autoriza dispatch direto.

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
Leia AGENTS.md, spec.md, plan.md, validation.md e os slices relevantes de arch.md/ux.md.
Root/worktree: {caminho canônico}; confirme-o antes de escrever.
Efeitos externos autorizados: {nenhum | operações aprovadas}. Preserve mudanças preexistentes fora do write set; não faça ações destrutivas, produção, commit/push/PR/merge/tag/deploy ou mensagens sem autorização específica.
Limite de trabalho/checkpoint: {task delimitada}; não amplie o escopo. Redija segredos nas evidências.
Scope: {task/fase}
Parallel batch: {batch-id | sequential}
Files/responsibility: {write set}
DoD: {DoD}
Required practical evidence: {required evidence}
Allowed automated tests: only tests focused on this task's changes, unless the plan explicitly requires more.
Implement the smallest safe diff.
Return `DELEGATION_RESULT` with a structured delta: files_changed, commands_run (exit code), evidence_produced, follow_ups/blockers.
If a recipe repeats (>=2-3 times), flag it as a project-skill candidate in follow_ups.
```

Validation worker:

```text
You are the independent validator of this task/phase.
Modelo esperado: `gpt-6.1-sol` com `reasoning_effort: high` para validação.
Read AGENTS.md, spec.md, plan.md, validation.md (Validation Plan + Validation Progress), and the worker result.
Não edite arquivos, implemente correções, execute testes ou comandos de mutação. Inspeção read-only de arquivos, diffs e evidências persistidas é permitida.
Check the executable/observable evidence already produced: browser, API, consumer, logs, manual smoke, commands with outputs, artifacts.
Confer the `validation.md` `Validation Progress` item by item: verify each item's recorded status and checked evidence, and approve each item only with explicit positive approval (`pass`); absence of rejection does not promote an item.
Reject code-reading-only, generic evidence, or tests without proof of the affected behavior.
Verify alignment with requirements, DoD, expected files, validation items, practical evidence, and obvious regressions.
Return only `DELEGATION_RESULT` with approved/rejected, evidence checked, and minimal fix.
```

## Rules

- Every implementation via worker; every acceptance via separate validator.
- Worker e validator seguem `../../references/CODEX_ADAPTATION.md` (`gpt-6.1-sol` + `high`).
- Canary antes do primeiro dispatch de cada worktree em run/resume; limites de trabalho ficam em `message` e nos artefatos, nunca em parâmetros inexistentes da API. Divida tasks amplas com checkpoints.
- Ambos são children separados via `spawn_agent`, com contexto mínimo e `fork_turns: "none"`; nunca repasse o histórico completo do manager.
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
- Ação: registre somente o candidato em `follow_ups`. Criar uma skill de projeto exige task explicitamente aprovada no plano, write set exclusivo e worker → validator.
- Runs **only** on the main worktree, **after** merge, **one extraction at a time** — never parallel with sub-feature worktrees or another extraction. Exclusive write set: `{project}/skills/{skill-name}/`.
- Guardrail (skill YAGNI): one-offs never become skills; extract only with real repetition and a stable procedure.

## Checkpoint (mandatory)

Before **every** worker/validator spawn or yielding the turn, record in `plan.md`/`manifest.md`: task/phase `running` or result, resume point, blockers. Never spawn with a stale resume point.

## State & Memory

- The file is the source of truth, not context. Write the delta (status, evidence, resume point) into `plan.md`/`manifest.md` before releasing the next batch (write-before-forget).
- Manager context holds only: feature dir, current batch/task, open blockers, next action. Worker/validator transcripts become file deltas {files, commands, evidence} and leave context.
- Before yielding or compacting: ensure real resume point and evidence; collapse long ledgers to last 10 + rollup. Compacting projects into pointers, never invents; summaries never upgrade status; on divergence the file wins.
- No fechamento, registre candidatos duráveis no ledger. Promoção para `AGENTS.md`, skills de projeto ou `docs/adr` exige task e autorização específicas.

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
