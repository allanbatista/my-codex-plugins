---
name: plan
description: Cria, revisa e mantém apenas o `plan.md` técnico de uma feature em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/plan.md`, sempre a partir de `spec.md`. Use como `$my-feature-workflow:plan` quando o usuário pedir plano técnico, mapa de impacto, investigação técnica, fases, tasks, subagents, paralelismo, plano paralelizável, validação, harness, loop engineering ou revisão de uma feature existente. Para executar o plano, use `$my-feature-workflow:execute`.
---

# Feature Plan

Use esta skill para transformar uma spec pronta em plano técnico executável.

Esta skill só pode editar documentos de workflow da feature. Não edite código de produto, testes, configs, migrations ou arquivos fora da pasta da feature.

Não use achismo: investigue antes de concluir, cite evidência concreta para fatos e registre como blocker qualquer premissa que não puder confirmar por arquivo, comando, log, teste, browser ou resposta do usuário.

Quando esta skill for chamada por outra skill do `my-feature-workflow`, execute em subagent isolado com `fork_context: false`, recebendo apenas pedido do usuário, project root, feature dir/arquivo alvo e documentos da feature necessários. Não dependa do contexto acumulado da sessão manager.

## Workflow

1. Leia o `AGENTS.md` do projeto.
2. Se o input for um diretório de feature ou arquivo (`manifest.md`, `spec.md` ou `plan.md`), use-o como fonte: leia os arquivos existentes da feature antes de decidir status.
3. Localize o `spec.md` da feature. Se não existir, use `$my-feature-workflow:spec` primeiro.
4. Revise o estado existente: perguntas pendentes, decisões contraditórias, DoD fraco, contrato/persistência/harness ausentes, divergência entre spec/plan/manifest e evidência faltante.
5. Se `spec.md` estiver `draft` ou `blocked`, não invente decisões de produto; registre o bloqueio.
6. Antes de planejar implementação, faça preflight: AGENTS, Graphify quando existir, worktree, contratos afetados, arquivos existentes/novos e comandos de validação disponíveis.
7. Produza `Impact Map` antes de fases/tasks: superfícies afetadas, evidência, arquivos/owners, necessidade de mudança, validação e risco.
8. Cada task/fase deve nascer de uma ou mais linhas do `Impact Map`.
9. Monte um DAG de fases/tasks: dependências, write sets, validações compartilhadas e pontos de sincronização.
10. Agrupe em batches paralelos sempre que tasks/fases forem independentes, tiverem write sets disjuntos e validação própria.
11. Se contrato, persistência, harness, Impact Map ou arquivos alvo estiverem ambíguos, pare e atualize `spec.md` ou registre blocker; não crie plano executável por chute.
12. Crie ou atualize somente `plan.md`.
13. Atualize status antes e depois de cada task durante execução.
14. Ao final, responda ao usuário com um resumo curto do plano e do que será feito.

## Template

```markdown
# {Feature} Execution Plan

Status: pending | running | done | fail
Spec: ./spec.md
Updated: {YYYY-MM-DD HH:MM}

## Execution Rules

- Atualizar status antes e depois de cada task.
- Não marcar `done` sem evidência produzida.
- Registrar arquivos reais quando divergirem dos planejados.
- Registrar blocker com causa, impacto e próxima ação.
- Não iniciar implementação se contrato, persistência, harness ou arquivos alvo exigirem adivinhação.

## Readiness Gates

- [ ] `AGENTS.md` lido.
- [ ] Graphify verificado e usado quando configurado.
- [ ] Worktree sujo registrado, com regra para não sobrescrever mudanças paralelas.
- [ ] Contratos públicos/internos e persistência definidos ou marcados como `none`.
- [ ] Arquivos alvo existentes/novos conferidos.
- [ ] Impact Map completo, com evidência para cada superfície.
- [ ] Harness mínimo definido com baseline, teste focado e validação final.

## Impact Map

| Surface | Evidence | Why it matters | Files/Owners | Change? | Validation | Risk/Notes |
|---|---|---|---|---|---|---|
| {backend/frontend/job/infra/API/browser/etc.} | {arquivo, comando, log, teste, browser ou decisão} | {impacto no requisito} | {paths/owners} | {yes/no/pending} | {check concreto} | {risco ou blocker} |

## Phase 0: Preflight

Status: pending | running | done | fail
Owner/Subagent: main
Dependencies: none
DoD:
- [ ] Execução consegue começar sem adivinhar decisões.
Required Evidence:
- `AGENTS.md` lido, Graphify/worktree verificados, Impact Map completo, arquivos alvo conferidos, comandos de validação definidos.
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
- [ ] {Resultado verificável da fase}
Required Evidence:
- {comando, teste, screenshot, log, HTTP check, consumer check}
Produced Evidence:
- {pending}
Blockers:
- {none}

### Task 1.1: {Name}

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
- [ ] {Resultado verificável da task}
Required Evidence:
- {evidência mínima}
Produced Evidence:
- {pending}
Blockers:
- {none}

## Parallelism

- Batch 1: {tasks/fases independentes que podem iniciar juntas}
- Batch 2: {tasks/fases liberadas após Batch 1}
- Must stay sequential: {tasks/fases com dependência, write set compartilhado ou validação bloqueante}
- Synchronization points: {onde esperar validação antes do próximo batch}

## Validation Harness

- Baseline: {comando antes do patch ou motivo para pular}
- Unit/static: {tests, typecheck, lint, build commands}
- Integration/API/consumer: {commands, probes, logs, fixtures}
- Browser/UI: {URL, steps, selectors, screenshot/console/network evidence}
- Final validation: {menor conjunto que prova o DoD}
- Graphify: {update/sync command when source architecture changed, or none}
- Regression loop: {run -> inspect failure -> patch smallest point -> rerun -> record evidence}

## Loop Ledger

- {timestamp} | Command: {cmd} | Result: {pass/fail/blocker} | Next action: {action}

## Resume Point

- Last completed task: {none}
- Next task: {task}
- Current blockers: {none}
```

## Rules

- Status permitido: `pending`, `running`, `done`, `fail`.
- Não planeje arquivos, comandos, harness, dependências ou paralelismo por suposição; confirme no repo ou registre blocker.
- Não marque `plan.md` como executável sem `Impact Map` completo.
- Cada task/fase deve referenciar uma superfície mapeada; superfície sem evidência vira blocker/pending.
- Prefira plano paralelizável quando seguro: dividir tasks por write set disjunto, contrato independente e validação própria.
- Não serialize tasks independentes por conveniência; registre batch paralelo explícito.
- Não paralelize tasks que compartilham arquivo, migração, estado, contrato, fixture crítica ou validação sequencial.
- Mesmo se o usuário disser "corrija", "implemente" ou "execute", esta skill deve criar/refinar `plan.md` e encaminhar execução para `$my-feature-workflow:execute`; não faça patch de produto.
- Cada fase e task deve ter DoD próprio, owner/subagent, arquivos planejados/reais, evidência exigida/produzida e blockers.
- Toda feature deve ter `Phase 0: Preflight` e `Readiness Gates`.
- O harness deve citar comandos concretos ou registrar blocker; placeholders genéricos não bastam para execução.
- Teste referenciado que ainda não existe deve aparecer como arquivo novo planejado.
- Paralelize apenas tasks independentes e registre dependências, write sets e pontos de sincronização.
- Para long-running work, mantenha checkpoints, evidência e ponto de retomada.
- Ao receber arquivo ou diretório existente, trate a tarefa como revisão: corrija/refine o `plan.md` antes de concluir e não aceite status pronto herdado sem checagem.
- Se a revisão revelar decisão de produto pendente, registre blocker no `plan.md` e atualize/solicite atualização do `spec.md` antes de marcar `running` ou `done`.
- Não marque `done` se qualquer fase/task ainda tiver blocker, evidência `pending` ou DoD sem prova.
- Se existir `manifest.md`, atualize apenas status/resume point quando necessário.
- Quando o usuário pedir execução, retomada operacional ou coordenação de workers, encaminhe para `$my-feature-workflow:execute`.

## Context Isolation

- Preferir executar esta skill em subagent isolado quando houver um manager/orquestrador.
- Usar `fork_context: false` para evitar herdar contexto irrelevante.
- Passar somente artefatos mínimos: pedido, paths, `AGENTS.md`, `spec.md` e documentos da feature.
- Se subagents não estiverem disponíveis, declarar isso na resposta final e não usar contexto oculto como evidência.

## Final Response

Ao concluir, responda com:

- `Resumo`: objetivo técnico do plano e status.
- `Será feito`: fases/tasks principais, batches paralelos e ordem de sincronização.
- `Impacto mapeado`: superfícies afetadas e evidência principal.
- `Validação planejada`: comandos, browser/API/consumer checks e evidências esperadas.
- `Pendências`: blockers, decisões abertas ou `none`.
- `Evidência`: arquivos lidos/atualizados e fatos confirmados que sustentam o plano.
