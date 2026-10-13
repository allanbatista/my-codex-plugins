---
name: manifest
description: Orquestra planejamento compacto ou completo conforme o risco, com revisão independente. Use como `$my-feature-workflow:manifest` para criar, revisar ou retomar o planejamento; execução pertence a `$my-feature-workflow:execute`.
---

# Feature Manifest

## Runtime & Delegation

Leia `../../references/CODEX_ADAPTATION.md` para runtime Codex, delegação, isolamento, reconciliação de estado e checkpoints.

O manager de autoria coordena `spec`, `ux`, `arch`, `plan` e `validation` via children `delegate` usando `spawn_agent`, sem emitir invocações textuais entre skills. Execução: `execute`. Entry point externo: `$my-feature-workflow:loop`.

Escopo: somente os documentos de workflow da feature — nunca produto, testes, configs, migrations ou arquivos fora da pasta da feature.

Sem achismo: investigue primeiro, cite evidência concreta e registre como blocker/pending toda premissa não confirmada por arquivo, comando, log, teste, browser ou resposta do usuário.

## Perfil e entrada

Selecione `compact` ou `full` pelos critérios de `../../references/CODEX_ADAPTATION.md` antes de criar documentos. Registre a instrução literal em `user-instructions.md`, preservando entradas anteriores.

- `compact`: delegue somente `plan` com pedido, fatos, paths, escopo e perfil. Após o autor, faça um guardian com a rubrica de `../../references/COMPACT_PLAN.md`; persista o veredito conforme o handshake abaixo e entregue o mesmo `plan.md` a execute. Não crie manifest/spec/UX/Arch/validation/loop paralelos.
- `full`: aplique o workflow abaixo. Artefatos existentes sem perfil mantêm esse modo. Migração de compacto para completo preserva registros e invalida apenas os critérios afetados.
- A fonte do progresso é plan; o manifesto completo é índice derivado. Divergência apenas de índice é corrigida pelo manager, sem dispatch de autoria.

## Workflow — perfil full

1. Leia AGENTS.md e confirme ferramentas/paths conforme o runtime; isso não exige child de preflight.
2. Input com diretório/arquivo de feature existente → selecione e releia os artefatos; não crie outra feature. Novo pedido → crie `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`. Orquestrado → use exatamente o diretório recebido; nunca derive subpastas novas.
3. Reconcilie status, perguntas, gates, guardians e evidências conforme a reconciliação de estado; o arquivo específico vence o manifesto.
4. Crie/atualize `manifest.md` com links, estado real e ponto de retomada.
5. Faça dispatch somente quando os pré-requisitos da folha estiverem válidos. Reuse aprovação vinculada ao conteúdo atual; não despache autores dependentes antecipadamente para invalidar status ou aguardar outra folha.
6. `spec`: handshake Autor → Guardian. Em `blocked`, persista `Clarifications Needed`, apresente ao usuário e ceda o turno; nunca responda por suposição.
7. Valid spec → apply **Solution Gate**: `Shared Contract` closed|none; UX/Arch recorded `not-applicable` or `draft` before delegation.
8. Each applicable solution: `Author → Guardian Handshake`; Dispare `ux` e `arch` com duas chamadas antes de aguardar, cada uma com write set exclusivo. Pass the spec's `Discovery Ledger` (`D#`). Product/contract questions return to spec.
9. Plan only when: spec + applicable solutions `ready` with guardian `approved`, non-applicable solutions explicitly `not-applicable`, shared contract closed|none.
10. Plan: Author → Guardian Handshake. Blocker de produto/contrato retorna à menor origem; manager só persiste metadados administrativos na folha.
10b. **User Scope Gate**: a autorização vive em `spec.md > Questions and Decisions` (`C#`) e o manifest espelha a referência com timestamp, ou `not-required`. Não peça novamente se o plano estiver dentro do envelope já autorizado. Expansão adicional ou `plan blocked` por Scope Budget exige evidência e confirmação sobre o resultado concreto; persista a decisão na spec via delegate e redespache o plano. Guardian não confirma escopo pelo usuário.
11. Validation: formule roteiro e progresso antes dos testes, após plan aprovado e escopo autorizado; aplique o handshake. Blocker substantivo retorna à origem; manager só persiste metadados administrativos.
12. Confira revisões e gates das fontes pertinentes; derive ready somente com aprovações válidas e zero decisão material pendente. Não releia documentos inalterados fora do alcance.
13. Loaded by `loop` → no `Final Response`; return control to the loop's next step in the same turn. Standalone → respond per `Final Response`.

### Apoio consultivo do JEV

Quando artefatos válidos estruturalmente apresentarem possível divergência semântica, leia [../jev/SKILL.md](../jev/SKILL.md) durante a reconciliação, antes do próximo handshake. Envie somente os trechos conflitantes, requisito e decisões de origem.

- Use Noul: os documentos descrevem o mesmo comportamento/contrato? Uma solução ou tarefa altera escopo aprovado?
- Use o sinal para investigar e encaminhar a lacuna ao menor artefato responsável; o manager não corrige a folha nem resolve decisão do usuário por probabilidade.
- Resume Dispatch, precedência das superfícies, statuses e invalidações permanecem determinísticos. Registre o sinal no manifesto sem promover gates; guardian e User Scope Gate continuam obrigatórios.

### Resume Dispatch — full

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

1. Resolva o SKILL.md desta instalação; delegue a folha com papel, paths, write set, perfil e evidência exigida. Preencha os parâmetros de spawn_agent pela tabela de CODEX_ADAPTATION; não selecione a skill apenas pelo nome.
2. Confira o artefato. Questão material → blocked na fonte selecionada, sem guardian nem criação de manifesto no compacto.
3. No questions, internal gates complete (except the self-referential approval gate) → delegate the rubric to `artifact-guardian`; it never edits files.
4. Rejeição → consolide os achados em uma rodada corretiva da fase, incluindo autoria e preparo; retorne feedback ao autor e respeite o orçamento comum. Decisão/evidência ausente mantém `blocked`.
5. Aprovado → confira a revisão e persista diretamente os campos administrativos de aprovação na folha, conforme CODEX_ADAPTATION. Não reinvoque o autor. Alteração substantiva retorna ao autor e reabre os critérios afetados; o manifesto apenas deriva o estado da fonte.

## Solution Gate

No perfil full, as superfícies da spec localizam o impacto; a decisão pendente determina a necessidade do documento:

- UX: fluxo/estado/interação/acessibilidade novo ou materialmente alterado que demande desenho. Ajuste localizado com solução estabelecida pode referenciar o padrão existente no plan.
- Arch: decisão material de contrato, persistência/migração, autorização/segurança, fronteira de componentes ou integração. Usar um handler/backend existente não exige, por si, um arch separado.
- Registre `not-applicable` com motivo e fonte quando a solução existente bastar. Incerteza relevante exige investigar/desenhar a solução; não use o perfil para omitir decisão necessária.
- Shared Contract deve estar `closed|none` antes de UX/Arch paralelos. Cada folha escreve seu arquivo; divergência de contrato volta à spec.
- O plan consome spec e soluções aplicáveis aprovadas. Não crie documento vazio para satisfazer uma superfície nominal.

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
Workflow profile: full
Execution state: ./plan.md
Authorship budget: {limite e rodadas da fase de planejamento; transferir ao plan sem duplicar}

## Derived Index

| Artefato | Referência | Estado derivado / motivo de not-applicable |
|---|---|---|
| {spec/ux/arch/plan/validation} | {path} | {estado da fonte ou motivo} |

- Scope confirmed by user: {not-required | spec:C# | missing}
- Next action/source: {folha de autoria ou plan:resume}
- Blockers: {referência à fonte ou none}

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
- Aplique Solution Gate pelas decisões materiais necessárias, registrando fonte/motivo para not-applicable.
- `not-applicable` in the manifest satisfies the solution gate; `missing` after the solution step is a blocker.
- No full, guardians independentes cobrem spec, soluções aplicáveis, plan e validation. No compacto, uma conferência do plan cobre contrato, solução local e roteiro.
- **User Scope Gate** is mandatory on any spec expansion beyond the literal request: never dispatch `validation` or execution without `Scope confirmed by user` recorded in the manifest. Guardian approval never replaces user confirmation.
- **Orçamento**: use o limite da fase de planejamento de CODEX_ADAPTATION, incluindo correções de todos os artefatos e do preparo. Troca de artefato/causa não zera o contador; transfira-o ao plan quando disponível.
- Aplique a invalidação por impacto de CODEX_ADAPTATION: requisito/decisão/método alterado reabre somente artefatos e critérios dependentes. Aprovações não afetadas permanecem válidas; alterações administrativas não exigem nova autoria.
- Registre candidatos duráveis no manifesto; promoção para AGENTS, skills ou ADR exige task autorizada via worker.
- Input existente → confira revisão, escopo, aprovações e evidência. Reuse fontes válidas; corrija somente divergências confirmadas, sem reescrita ou novo guardian por rotina.
- Never mark `done` with a pending question, blocker, `pending` evidence, rejected/pending guardian or undefined resume point in spec, plan or manifest.
- Execution, operational resumption or worker-coordination requests → route to `$my-feature-workflow:execute`.

## Checkpoint (mandatory)

Antes do lote/handoff, registre o delta na fonte de estado: plan no compacto; manifesto durante autoria completa até existir plan. Atualize índices em conjunto, sem nova rodada por timestamp ou leitura. Registre duração observada de autoria/revisão e rodadas da fase.

## State & Memory

- Fonte de execução é plan; autoria vive na folha pertinente. Manifest é índice derivado. Grave somente o delta necessário, sem promover status por resumo.
- Context keeps only: feature dir, current artifact/step, open blockers, next action. Everything else is a pointer (path + resume point), re-read on demand.
- Antes do handoff, persista fontes e referências de resultado; derive o índice quando existir. No compacto, não crie manifesto.
- Compacting = projecting into pointers, never inventing. A summary never upgrades status. On divergence, the file wins; re-read.
- No fechamento, retorne candidatos duráveis; não edite arquivos fora da feature.

## Context Isolation

- Never run spec/ux/arch/plan/validation inline when delegation is possible.
- Delegue folhas e guardians com os parâmetros por papel de CODEX_ADAPTATION e contexto mínimo. Passe o slice necessário e links para consulta; não imponha releitura de artefatos inalterados fora do escopo.
- Run applicable `ux`/`arch` in parallel when supported; otherwise serialize; pass only the spec as anchor contract plus needed docs.
- Pass minimal context: request, paths, `AGENTS.md`, feature dir and relevant docs.
- `spawn_agent` indisponível → siga `../../references/CODEX_ADAPTATION.md`, registre blocker e nunca simule guardian ou autoria inline.

## Final Response

On completion, respond with:

- `Summary`: perfil, artefatos efetivamente necessários e estado da fonte.
- `Will be done`: planned scope in product language, no excessive detail.
- `Next action`: standalone → execution with `$my-feature-workflow:execute`; loaded by the loop → return to the controller; or needed clarification.
- `Pending`: blockers, open questions or `none`.
- `Evidence`: files read/updated and confirmed facts.
