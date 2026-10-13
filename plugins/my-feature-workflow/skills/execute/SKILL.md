---
name: execute
description: Executa planos compactos ou completos com workers e aceite independente por lote. Use como `$my-feature-workflow:execute` para implementar ou retomar tarefas planejadas, incluindo validação prática.
---

# Feature Execute

## Runtime & Delegation

Follow `../../references/CODEX_ADAPTATION.md` (Codex runtime, delegation, isolation, state reconciliation, checkpoints).

Esta sessão se torna o manager de execução: coordena, registra progresso e delega; nunca implementa código nem valida a própria implementação. O manager edita somente docs da feature; produto, testes, configs e migrations só podem ser editados por um **worker** lançado via `spawn_agent` (conforme `../../references/CODEX_ADAPTATION.md`).

### Write Boundary — fail-closed

O manager altera somente plan.md e o ledger de validação selecionado; no full, também os índices loop/manifest existentes. No compacto, o ledger V# está no próprio plan. Esses ledgers não entram no write set de workers paralelos. Produto, testes, configs, cópias e helpers pertencem ao worker; falha retorna ao owner responsável, sem correção pelo manager.

No guessing: investigate before delegating or concluding; demand concrete evidence from workers/validators; record a blocker for any premise unconfirmable via file, command, log, test, browser, or user answer. "Done" = practical validation with working evidence on the affected path, not "the code looks right".

Workers e validators recebem o slice da task/lote, paths e evidências pertinentes. Modelo/esforço seguem exclusivamente a tabela por papel de CODEX_ADAPTATION; não herde o esforço do manager por omissão.

## Workflow

1. Leia AGENTS.md e resolva perfil, root, branch, paths e fontes de estado conforme CODEX_ADAPTATION. Confirme ferramentas e capture baseline; não crie canary separado.
   Use o checkout/branch atuais. Criar branch/worktree depende de pedido específico ou resposta afirmativa do usuário, inclusive quando sugerido por isolamento, paralelismo ou preparação; repasse a autorização ao worker ou pergunte antes de criar.
2. No compacto, exija plan ready com guardian aprovado, contrato/aceite e roteiro V# completos. No full, exija spec, soluções aplicáveis, plan e roteiro validation aprovados. Índices manifest/loop não são gates independentes. Decisão material ou lacuna de autoria retorna ao manifest; não implemente por suposição.
3. Ao retomar, confira somente owner, revisão, diff e evidência relevantes. Plan running/fail com task pendente é retomável dentro da autorização/orçamento; reabra os V# afetados antes da correção. Não duplique trabalho aplicado nem apague histórico.
4. Registre no plan o lote, tasks, write sets, owners, validação exigida, orçamento e próxima ação. O primeiro worker verifica root/branch, ferramentas, acesso, portas/DB/outputs autorizados antes de escrever; divergência bloqueia seus efeitos.
5. Despache todos os workers independentes dentro dos slots disponíveis antes de aguardar. Write sets, fixtures, bancos, outputs, portas e operações Git devem ser disjuntos. Reuse owners existentes por followup_task; parâmetros seguem a tabela do runtime.
6. Após cada worker, confira diff/write set e registre evidência como pending. Retorno vazio exige inspecionar artefatos/owner, não relançar automaticamente. Monte o lote de aceite apenas com tasks concluídas e inputs estáveis.
7. Submeta esse lote a um único workflow-validator independente, read-only. O veredito deve cobrir cada task/V# explicitamente; aprovação parcial não promove os demais. O mesmo aceite pode fechar a fase quando cobrir o gate final e seu E2E.
8. Rejeição consolidada abre uma rodada corretiva da fase, incluindo ambiente e evidência. Retorne os achados ao worker responsável; o mesmo validator independente pode conferir o delta por followup_task. Respeite orçamento/ceiling; não zere contadores ao trocar causa ou owner.
9. Para fechar a fase, reúna a suite ampla aplicável e o menor E2E completo após a última mudança relevante. Reuse execução já válida conforme CODEX_ADAPTATION. Se faltar coleta, delegue-a ao worker existente e faça uma conferência do lote final; não repita suites ou validators já suficientes.
10. Tasks concluídas, todos V# aplicáveis pass, E2E/aceite final atual e nenhum blocker → plan done. No compacto, registre no Resultado final o veredito independente sobre todo o objetivo. No full, feche validation e derive os índices. Ausência de prova funcional não é divergência administrativa.
11. Grave tempo observado de preparação/implementação/testes/revisão e rodadas da fase. Carregado por loop → retorne controle no mesmo turno; standalone → relatório final.

## Validation Correction Reopen

Uma falha reabre no plan somente a task/lote responsável e, no ledger selecionado, os V# dependentes. Preserve evidência histórica como invalidada e aponte a causa/próxima ação. Índices são derivados depois; não exija regravar a mesma transição em três documentos antes de despachar.

Contrato/método aprovado e inalterado preserva guardian; mudança substantiva retorna à origem e invalida o alcance identificado. A autorização existente pode cobrir a correção. Orçamento da fase inclui esse retrabalho; esgotamento não autoriza repetir nem declarar done.

## Apoio consultivo do JEV

Após inspecionar o diff e as evidências do worker, o manager pode ler [../jev/SKILL.md](../jev/SKILL.md) quando houver dúvida semântica sobre aderência ou relato. Envie a task aprovada, trechos relevantes do diff, critérios e evidência bruta.

- Use Noul: a alteração corresponde à task? Introduz escopo não aprovado? Alguma afirmação de conclusão extrapola a prova produzida?
- Registre o sinal apenas nos documentos permitidos. Paths/write sets, execução dos testes e status continuam verificados diretamente; uma probabilidade não comprova corretude do código.
- Preserve uma conferência independente por lote/tentativa, após os workers produtores. Não crie child para JEV nem substitua o aceite por probabilidade.

## Manager Boundaries

- Pode registrar progresso em plan e no ledger V# selecionado, derivando os índices existentes. No compacto, ambos vivem em plan.md.
- May ask the user for clarification when a decision blocks safe execution.
- May not implement code, fix tests, alter product files, or deem its own validation sufficient.
- Sem `spawn_agent`/`wait_agent` → siga `../../references/CODEX_ADAPTATION.md`, bloqueie e nunca simule worker/validator inline.

## Delegation Prompts

Implementation worker:

```text
You are the worker responsible for this task/phase only.
Leia AGENTS.md e o slice recebido de plan/contrato/V#. Consulte apenas as fontes adicionais necessárias; spec/validation separados só existem no full.
Root/worktree: {caminho canônico}; antes de escrever, confirme root/branch e os pré-requisitos mutáveis de ambiente/ferramentas/alvos desta task.
Efeitos autorizados: {nenhum | operações aprovadas e origem da autorização}. Preserve mudanças preexistentes fora do write set; não crie branch/worktree nem faça ações destrutivas, produção, commit/push/PR/merge/tag/deploy ou mensagens sem autorização específica. Criação de branch/worktree requer pedido específico ou resposta afirmativa do usuário; autorização genérica de desenvolvimento não basta.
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
Você é o validator independente deste lote/fase; não implementou seus itens.
Parâmetros de modelo/esforço: tabela de CODEX_ADAPTATION.
Leia os critérios/tasks/V# do lote, as fontes necessárias e os resultados dos workers. No compacto, contrato e validação estão no plan.
Não edite arquivos, implemente correções, execute testes ou comandos de mutação. Inspeção read-only de arquivos, diffs e evidências persistidas é permitida.
Check the executable/observable evidence already produced: browser, API, consumer, logs, manual smoke, commands with outputs, artifacts.
Confira cada task/V# do lote e a validade dos inputs da evidência; conceda pass individualmente. Se este é o lote final, relacione todos os critérios do objetivo integrado à prova atual e declare explicitamente a cobertura; não infira outcome de testes isolados.
Reject code-reading-only, generic evidence, or tests without proof of the affected behavior.
Verify alignment with requirements, DoD, expected files, validation items, practical evidence, and obvious regressions.
Return only `DELEGATION_RESULT` with approved/rejected, evidence checked, and minimal fix.
```

## Rules

- Implementação via worker; aceite por validator independente do lote, sem participação na implementação dos itens.
- Parâmetros e política de reutilização seguem CODEX_ADAPTATION, incluindo worker low e revisão independente high por default.
- Verificação de ambiente pertence ao primeiro worker; confirmação proporcional na retomada. Limites ficam na message/plano, nunca em parâmetros inexistentes da API.
- Workers e validator são children distintos com contexto mínimo e fork_turns none. Use followup_task para continuidade do mesmo papel/owner.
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

Antes do lote/handoff, registre o delta na fonte plan.md e no ledger V# quando necessário. Um checkpoint cobre todos os dispatches independentes do lote; não duplique estado em índices nem repita leitura por timestamp.

## State & Memory

- Plan é a fonte de execução; resultados V# ficam no ledger selecionado. Manifest/loop são índices derivados para o estado das tasks. Registre só deltas relevantes.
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
