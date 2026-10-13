---
name: loop
description: Conduz um objetivo até aceite independente e E2E, com plano compacto para mudanças locais ou fluxo completo para mudanças estruturais. Use como `$my-feature-workflow:loop` para execução ponta a ponta e retomada.
---

# Feature Loop

## Entrada e perfil

Leia `../../references/CODEX_ADAPTATION.md`, resolvendo paths contra esta instalação. Confirme root, autorização, colaboração e perfil antes de criar artefatos.

- `compact`: use a feature dir e seu plan.md como fonte única de contrato/execução/V#. Carregue manifest somente se houver autoria pendente, depois execute; não crie loop/manifest/spec/UX/Arch/validation redundantes. Conclua com plan done somente com aceite independente explícito de todo o objetivo e menor E2E aplicável. Mantenha orçamento/tempo no plano.
- `full`: use as seções abaixo. Feature existente sem perfil mantém esse modo. Não converta nem reescreva artefatos válidos por rotina.
- Toda mutação de produto pertence ao worker. Modelo/esforço e política de evidências seguem o runtime; ausência de colaboração não autoriza simular independência.

## Runtime & Delegation

Leia `../../references/CODEX_ADAPTATION.md` (runtime Codex, delegação, isolamento, reconciliação de estado e checkpoints).

Controlador de resultado na sessão raiz: coordena manifest e execute por leitura dos SKILL.md. Não escreve conteúdo substantivo das folhas nem implementa produto; registra somente estado, índices e metadados de aprovação permitidos no runtime.

## Manager Tool Firewall — before every `write`/`edit`

O manager pode registrar instrução literal, estado em plan/ledger V#, índices loop/manifest existentes e metadados administrativos de aprovação nas folhas, conforme CODEX_ADAPTATION. Conteúdo substantivo de autoria pertence ao delegate; produto, testes, configs e helpers ao worker. Essa exceção administrativa não autoriza corrigir conteúdo ou produto inline.

No guesswork: objective met only with practical evidence on the affected path. Record as blocker any premise unconfirmable via file, command, log, test, browser or user answer.

## Workflow — perfil full

1. Leia AGENTS.md e confira as ferramentas/paths necessários. O primeiro worker verifica root/branch e pré-requisitos mutáveis antes de escrever; não faça dispatch exclusivo de canary ou por papel.
2. Retome a mesma feature dir/loop existente; novo objetivo estrutural cria loop.md na feature dir canônica. Fixe objetivo verificável, autorização e aceite esperado.
3. Releia/defina decomposição, DAG, write sets e orçamento das fases. Cada subfeature registra seu próprio perfil; mudanças locais independentes podem ter plano compacto dentro de um objetivo integrado completo.
4. Derive o estado de cada subfeature de plan e do ledger V# selecionado. Corrija índices desatualizados diretamente; falta de evidência ou decisão material na fonte permanece bloqueante.
5. Para autoria ausente/inválida, aplique manifest no primeiro ponto realmente afetado. Respeite dependências antes do dispatch; preserve aprovações de revisões inalteradas.
6. Para plano aprovado com tarefas pendentes, aplique execute no mesmo turno. Produto e preparo vão a workers; aceite por lote a validator independente. Registre seus resultados na fonte antes do próximo lote dependente.
7. Dispare independentes antes de aguardar, com write sets/estado/portas isolados. Entre features, use worktrees existentes autorizados; criar novos ou suas branches requer pedido específico ou resposta afirmativa do usuário. Sem isso, execute sequencialmente no checkout atual quando seguro, ou pergunte se a criação for necessária.
8. Atualize o índice da subfeature a partir da fonte: done exige tasks concluídas e V# aplicáveis pass com evidência/aceite atuais. Não exija igualdade de campos duplicados de manifest/loop como gate funcional.
9. Enquanto houver subfeature incompleta e orçamento, continue no próximo ponto liberado. Não execute outcome de um objetivo parcialmente entregue.
10. Após concluir subfeatures, integre worktrees quando aplicável. Reuse E2E de fase somente se a prova atual já cobrir código, ambiente e objetivo integrado completos. Se houver mudança relevante/cobertura faltante, um worker coleta o menor E2E integrado necessário no checkout correto.
11. Faça o checkpoint por revisão dos inputs relevantes. Reuse o aceite final como Outcome Guardian somente quando ele conferir explicitamente todo o objetivo e a mesma evidência integrada. Caso contrário, peça essa conferência complementar ao validator independente existente; use novo guardian apenas se não houver owner independente adequado.
12. Falha retorna ao menor responsável, com uma rodada corretiva registrada na fase e refletida no total raiz. Preserve resultados não afetados. Replaneje somente quando requisito/contrato/método precisar mudar.
13. Conclua apenas pelo Root Completion Gate, ou registre blocked/ceiling com causa e retomada. Registre tempos observados por etapa e orçamento no plan; loop só consolida o total, sem somar execuções paralelas como tempo decorrido.

### Resume Dispatch

| Estado da fonte | Próxima ação |
|---|---|
| Decisão material ou pré-requisito externo ausente | blocked com necessidade concreta |
| Autoria/roteiro ausente ou invalidado por mudança substantiva | manifest no menor ponto afetado |
| Plano aprovado; task/lote incompleto | execute no owner/ponto de retomada |
| Índice divergente; fonte completa e aprovada | corrigir o índice sem nova autoria/teste |
| Subfeatures completas; prova integrada insuficiente | coleta do E2E afetado por worker |
| Prova integrada atual; aceite sem cobertura do objetivo inteiro | conferência complementar independente |
| Objetivo inteiro comprovado e aprovado | converged |

### Root Completion Gate

1. Cada plan está done, com tasks concluídas e nenhum blocker ou trabalho restante no objetivo autorizado.
2. Todos os V# aplicáveis estão pass no ledger correto (plan compacto ou validation completo), com evidência inspecionável e aceite positivo independente.
3. Integration > E2E aponta para prova atual de todo o objetivo integrado e identifica seus inputs. Uma prova local que não cobre a integração é insuficiente.
4. Outcome Guardian registra veredito independente com escopo explícito do objetivo inteiro, revisão/inputs e a mesma evidência de Integration. Pode referenciar o aceite final de execute que já cumpra esses requisitos; não promova por silêncio nem por um aceite limitado à task.

Índices derivados não acrescentam gates. Divergência da fonte/evidência mantém o objetivo incompleto; reconcilie somente o alcance afetado.

### Root Correction Reopen

Antes de corrigir, confira o orçamento da fase e o total raiz. Registre a rodada uma vez; não incremente novamente porque a mesma falha apareceu no outcome.

- No plan responsável, reabra a task/lote afetado, registre causa/owner/retomada e preserve guardian de contrato inalterado.
- No ledger V#, invalide somente critérios dependentes, preservando a evidência anterior como histórico.
- No loop, invalide a cobertura integrada afetada e derive o novo estado da subfeature; não reabra outras features válidas.
- Worker corrige/coleta → validator independente confere o lote → integração afetada é executada ou reutilizada com prova de validade → aceite do objetivo completo. Reuse owners por followup_task.
- Mudança de requisito/contrato/método retorna à autoria responsável. Nenhum índice ou aprovação antiga compensa evidência nova ausente.

### Pre-Guardian Checkpoint

Persista o delta relevante e confira revisão/identidade dos inputs e referências usados pelo aceite. Leituras, comandos read-only, timestamps e atualização administrativa não invalidam esse checkpoint. Mutação relevante ou drift de ambiente invalida somente a prova dependente; confira novamente esse alcance antes do veredito. Não exija releitura integral de documentos nem guardian imediatamente após uma ferramenta específica.

## Decomposition

Decide by criteria, not convenience:

| Signal | Decision |
|---|---|
| Cohesive surface, small/medium, no independent increments | 1 feature (single manifest) |
| Independent surfaces, large, or increments that deliver/validate alone | N sub-features |
| Sub-feature B needs A's contract, or shares write set | sequential |
| Write sets disjuntos e validação independente | paralelo se houver worktrees autorizados; criação depende de autorização explícita do usuário |

Same disjoint write-set rule as `plan` (task parallelism), raised to feature level. Never parallelize features sharing file, migration, contract or validation sequence.

## Stop Conditions

Stop when (preference order):

- **Converged**: `Root Completion Gate` fully satisfied; whole objective approved by root Outcome Guardian.
- **Blocked**: product decision or external dependency blocks safe progress; record exact blocker, ask the user.
- **Ceiling**: orçamento da fase ou total raiz esgotado; registre estado, causa e menor próximo passo. Inclua preparo/autoria/revisão e preserve contadores. Limite inicial raiz é a soma dos orçamentos das fases conhecidas; expansão exige decisão registrada, sem reset automático.

Never iterate silently or declare `converged` without evidence. Each iteration must change something measurable in artifact or verifiable evidence.

### Apoio consultivo do JEV

Quando um gap confirmado tiver causa/camada ambígua ou parecer repetição descrita com outras palavras, leia [../jev/SKILL.md](../jev/SKILL.md) durante o diagnóstico, antes de reabrir a correção. Envie objetivo, evidência da falha e as entradas relevantes do Convergence Ledger.

- Use Noul para comparar pares de falhas: descrevem o mesmo gap e causa? Use Choice entre `spec`, `ux`, `arch`, `plan`, `implementation`, `integration` e `unclear` para sugerir a camada a investigar.
- Registre o sinal em `loop.md`; confirme a causa nas fontes. Ceiling, contagem de iterações, Anti-thrash e Root Completion Gate mantêm suas regras, sem alteração por JEV.
- Consulta não altera revisão/inputs por si; registre o sinal sem invalidar prova inalterada nem criar child adicional. E2E e aceite independente continuam baseados em evidência direta.

### Anti-thrash

- Same `gap`+`cause` pair **2×** in Convergence Ledger → `Status: blocked` (no blind reexecution).
- Oscillation (e.g., `impl`→`integration`→`impl` on same gap) → `blocked` on 2nd lap.
- Iteration counts as progress only if ledger records new evidence (path, command, commit, test) distinct from previous.

### Iteration counting

- As rodadas corretivas são registradas nas fases do plan, incluindo autoria, preparo, implementação, testes e revisão. Loop agrega IDs únicos; uma correção não é contada novamente no gate raiz.
- Primeiro despacho, aprovação administrativa e reconciliação de índice não consomem rodada. Mudança de causa/owner/perfil não reinicia o orçamento.
- Em retomada legada, reconcilie as rodadas identificáveis no histórico e explicite lacunas; não invente duração/contagem nem descarte tentativas anteriores.
- Convergence Ledger liga cada rodada ao plan responsável, causa, ação e nova evidência. Sucesso inicial sem correções mantém contador zero e ledger none.

## Worktrees & Merge

- Leia `../worktree/SKILL.md`. Não crie branch/worktree por iniciativa própria: somente com pedido específico ou resposta afirmativa do usuário à pergunta sobre a criação. Desenvolvimento, isolamento e paralelismo não autorizam implicitamente; ausência de resposta não permite executar.
- `spawn_agent` não configura cwd: informe o caminho canônico na message e exija esse workdir em todas as ferramentas do child.

- Features paralelas usam worktrees isolados já disponíveis/autorizados ou cuja criação foi especificamente autorizada. Sem ambiente adequado, ajuste para execução sequencial segura ou pergunte antes de criar.
- Never let workers of different features write to the same working tree.
- After a parallel batch, merge worktrees in DAG order; resolve conflict as blocker (never overwrite a parallel change); only then run E2E integration.
- Integration fails → record gap, route fix to the right feature/layer; never fix inline.

## `loop.md` Template

```markdown
# {Objective} — Loop

Status: running | converged | blocked | ceiling
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}
Correction budget total: {soma dos limites das fases}
Corrections used: {soma das rodadas únicas nas fases}

## Objective

- Expected result: {what must be true at the end}
- Acceptance evidence: {observable proof at result level}

## Strategy

- Decomposition: single | decomposed(N)
- Execution: sequential | parallel
- Rationale: {why this strategy}

## Sub-features

| Feature | Dir / profile | Batch | Depends on | Write set | Worktree | Fonte de estado | Estado derivado |
|---|---|---|---|---|---|---|---|
| {name} | {dir / compact ou full} | {B#} | {features or none} | {paths} | {branch/path or none} | {plan + ledger V#} | {estado da fonte} |

`Dir` é uma feature dir canônica `{project-root}/.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`. Feature única pode usar a dir do epic. Cada subfeature de uma decomposição, sequencial ou paralela, recebe sua própria dir canônica irmã. Sequenciais podem compartilhar checkout, mas nunca os mesmos artefatos. Paralelas usam worktrees próprios autorizados, sem criação implícita de branch/worktree. Não crie subdiretórios `{epic-dir}/{nome}/`.

## Convergence Ledger

- none (enquanto não houver correção)
- {fase/rodada única} | gap: {descrição} | cause: {autoria/preparo/impl/testes/revisão/integração} | action: {ação} | evidence: {ref} | result: {running/pass/fail/blocker}

## Integration

- Merge: {status/order}
- E2E: {prova integrada ou pending; código/ambiente/escopo/método e ledger V# de cada feature; reuso justificado ou nova execução}

## Outcome Guardian

Status: pending | approved | rejected
Artifact: {epic-dir}/loop.md
Scope: {objetivo integrado completo}
Reviewed inputs: {código, ambiente e critérios conferidos}
Verdict: {referência ao aceite final/complementar}
Evidence: {mesma referência de Integration > E2E}
- {finding/question/critique blocking the objective, or none}

## Resume Point

- Last completed sub-feature: {none}
- Next action: {action}
- Blockers: {none}
```

## Outcome Guardian

A conferência é independente da implementação e relaciona cada critério do objetivo inteiro à prova integrada atual. Um aceite final já produzido por execute pode ser registrado aqui quando tiver essa cobertura explícita e os mesmos inputs; caso contrário, encaminhe a lacuna ao validator existente com contexto mínimo. Novo guardian só quando necessário para obter independência/cobertura ausente, com parâmetros do runtime.

O veredito read-only identifica artefatos, revisão/inputs, critérios conferidos, prova, resultado e menor correção. Aceite de tarefa isolada não equivale a outcome, mesmo em feature única; o objetivo completo precisa estar comprovado.

## Rules

- Loop objective = result achieved with evidence, not docs written or code that "looks right".
- A invocação autoriza autoria, execução, validação e iteração no escopo pedido. Expansão, ação destrutiva, produção e publicação externa exigem autorização específica; não solicite novamente autorização já registrada.
- Manifest coordena autoria; execute coordena workers. Manager só altera estado, índices e metadados administrativos permitidos, nunca conteúdo substantivo ou produto.
- Cada subfeature tem plano aprovado conforme seu perfil antes da execução; reutilize autoria válida.
- Dispare lotes independentes antes de aguardar. Worktrees de features paralelas precisam estar autorizados; integração ocorre depois, sem criar branch/worktree implicitamente.
- Never parallelize features sharing file, migration, contract or validation.
- Each iteration fixes the smallest point closing the gap; don't replan everything out of habit.
- Mudança relevante de contrato/código/ambiente/cobertura reabre o aceite dependente. Índices, leituras e metadados administrativos não invalidam prova por si.
- Never declare `converged` with `Integration > E2E: pending`; single feature → record end-to-end acceptance evidence there.
- Hard blocker (product decision/external dependency) → stop and ask; don't invent answers.
- Respeite orçamento por fase e total agregado, incluindo preparação e revisões; não conte uma rodada duas vezes.
- Resume via dir or `loop.md`: same epic, start from resume point, revalidate state before acting.
- Aprendizados duráveis são candidatos; editar AGENTS, skills, ADRs ou memory exige task autorizada via worker.

## Checkpoint (mandatory)

Antes do lote/handoff, registre deltas na fonte de estado e derive o índice do loop. Confira impacto de merge/alterações antes de reutilizar evidência; nenhuma nova rodada é necessária apenas para atualizar timestamp.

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
