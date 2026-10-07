---
name: ux
description: Cria, revisa e mantém apenas o documento `ux.md` de usabilidade da feature em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/ux.md`, a partir de `spec.md`, quando há superfície de frontend afetada. Use como `$my-feature-workflow:ux` para fluxos, estados de tela, prevenção de erros, feedback, acessibilidade ou revisão da experiência.
---

# Feature UX

## Runtime & Delegation

- Follow `../../references/CODEX_ADAPTATION.md` for Codex runtime, delegation, isolation, state reconciliation and checkpoints.
- Autoria e guardian usam `spawn_agent` com `model: "gpt-6.1-sol"`, `reasoning_effort: "high"` e `fork_turns: "none"`.
- Close feature **usability** before the technical plan, when frontend is affected. Usabilidade somente; estética, tokens e pixels ficam para a implementação autorizada conforme ferramentas e instruções disponíveis no projeto.
- Edite somente `ux.md`. Never product code, tests, configs, migrations or files outside the feature dir.
- No guessing: investigate first, cite concrete evidence; mark `pending` any claim unconfirmed by file, command, log, test, browser or user answer.
- Invoked by another feature-workflow skill → run as child `delegate` with contexto mínimo (fresh) (see `../../references/CODEX_ADAPTATION.md`), receiving only request, project root, feature dir and needed docs.

## Applicability

- Create `ux.md` only when `spec.md` shows an affected frontend/UI surface (spec's `Validation surfaces`).
- Sem frontend afetado → não crie o arquivo. Standalone: informe `not-applicable` com evidência; orquestrado: retorne `DELEGATION_RESULT` com esse status para o manager persistir.
- Runs in parallel with `$my-feature-workflow:arch`; both anchor on the same spec contract.

## Workflow

1. Read the project `AGENTS.md`.
2. Determine mode: **standalone** (user invoked directly) or **orchestrated** (`manifest` subagent — don't ask mid-run). See `Clarification Protocol`.
3. Confirme `spec.md` em `ready` com guardian aprovado. Caso contrário, não crie nem promova `ux.md`; se já existir, marque `blocked` e retorne o motivo ao manager.
4. Confirm applicability (frontend surface in spec). Not applicable → stop per `Applicability`.
5. Input is an existing `ux.md` → treat as review: read before deciding status.
6. **Usability Discovery**: start from the spec `Discovery Ledger` (`D#` received via manifest). Trace usage flows, screens/routes, reusable components, states and a11y baseline. Log UX findings not covered by the spec in the `Usability Ledger` as `U#` with source and evidence. Spec ledger insufficient for the design decision → full discovery, escalate with `Open Questions`. Quando `graphify-out/graph.json` existir, leia-o como evidência auxiliar; não presuma ferramenta Graphify disponível.
7. For each spec frontend requirement (EARS form), design usability aligned to the spec `Shared Contract`: efficient task flow, states (empty/loading/error/success), error prevention and recovery, feedback and state visibility, consistency, cognitive load, accessibility.
8. Build traceability: cada decisão ligada a requisito EARS e base `D#`, `U#` ou decisão registrada.
9. Close states, a11y and out of scope before `Status: ready`. Product doubt → orchestrated: `Open Questions` + `Status: blocked`; standalone: ask.
10. Write or update only `ux.md`.
11. Orchestrated: save `draft` (or `blocked`) and return without guardian; only a re-invocation with a real verdict `approved` may persist the gate and promote to `ready`. Standalone: delegue a rubrica ao guardian e aplique o menor ajuste; três tentativas sem avanço ou decisão/evidência ausente mantêm `blocked`.
12. Respond per `Final Response`; orchestrated: return only the `Delegation Result` from `../../references/CODEX_ADAPTATION.md`.

## Apoio consultivo do JEV

Quando a cobertura textual de um fluxo deixar dúvida semântica, leia [../jev/SKILL.md](../jev/SKILL.md) antes do guardian. Envie o requisito, Shared Contract, passos, inventário de estados e os `U#` relevantes.

- Use Noul por requisito: o fluxo permite concluir a tarefa? Define feedback e recuperação para os estados aplicáveis? A descrição contradiz o contrato ou adiciona decisão de produto?
- Examine separadamente a definição textual de teclado, foco e rótulos. JEV não inspeciona pixels nem comprova acessibilidade ou funcionamento da interface.
- Registre lacunas para revisão; decisões de produto continuam bloqueadas e a validação visual continua no Browser. O guardian permanece independente.

## Template

```markdown
# {Feature} — UX

Status: draft | ready | blocked
Spec: ./spec.md
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}
Guardian: pending | approved | rejected
Guardian evidence: {referência ao veredito e à rubrica | none}

## Applicability

- Frontend affected: {yes | no} — evidence: {spec surfaces}

## Usability Ledger

| ID | Source | Finding | Evidence | Impact | Status |
|---|---|---|---|---|---|
| U1 | {screen/route/component/flow/doc/response} | {usability fact or gap} | {path, excerpt, screenshot, command} | {how flow/state changes} | confirmed/pending |

## Affected Screens & Flows

- Screens/routes: {list}
- Target task flow: {efficient step-by-step for the user to complete}

## Component & State Inventory

- Components: {reused/new}
- Estados por tela: classifique empty/loading/error/success como definidos ou `not-applicable` com motivo; inclua estados de domínio aplicáveis, como denied/partial/offline.

## Usability Traceability

| Requirement (EARS front) | Usability decision | Covered states | Accessibility | Validation | Basis | Status |
|---|---|---|---|---|---|---|
| {spec requirement} | {flow/interaction/feedback} | {empty/loading/error/success} | {concrete a11y} | {browser/step/probe} | {D# / U# / decisão registrada} | defined/pending |

## Error Prevention & Recovery

- Prevention: {how the design avoids the error}
- Recovery: {how the user recovers}

## Accessibility

- {keyboard navigation, focus, contrast, labels, roles — concrete per screen}

## Out of Scope

- Estética/tokens/pixels: implementação autorizada, conforme ferramentas e instruções do projeto.
- {other exclusions}

## UX Decisions

- [Q1] Question: {pergunta}
  Answer: {resposta}
  Basis: {D# | U# | decisão da spec | resposta do usuário}

## Open Questions

- {none | Q# com owner ux/spec, pergunta e fluxo/estado/contrato bloqueado}

## Readiness Gates

- [ ] `AGENTS.md` and `spec.md` read.
- [ ] Cada requisito frontend tem fluxo, estados e a11y ligados a `D#`, `U#` ou decisão registrada.
- [ ] `Open Questions` = none.
- [ ] Error prevention and recovery covered.
- [ ] Estados empty/loading/error/success definidos ou justificados como `not-applicable` por tela; demais estados aplicáveis definidos.
- [ ] Guardian approved `ux.md`.

## Definition of Done

- [ ] Usability of every frontend requirement closed with traceability.
- [ ] States and accessibility defined with evidence or decision.
- [ ] Practical validation (browser/steps) defined for each flow.
- [ ] Guardian approved.
```

## Artifact Guardian

- Standalone: after updating `ux.md`, run `artifact-guardian`. Orchestrated: the manager runs the guardian after receiving the artifact.
- The guardian never edits files; it validates usability only, without guessing.
- Mandatory rubric; record each result in the `evidence` field of the canonical `DELEGATION_RESULT`:

- [pass/fail] Each spec frontend requirement has an efficient task flow defined.
- [pass/fail] Estados por tela definidos ou `not-applicable` com evidência, incluindo estados de domínio pertinentes.
- [pass/fail] Erros preveníveis têm prevenção, falhas recuperáveis têm recuperação e falhas terminais têm feedback visível e próxima ação.
- [pass/fail] Concrete accessibility per screen (keyboard, focus, contrast, labels).
- [pass/fail] Each usability decision referencia um `D#`, `U#` ou decisão registrada.
- [pass/fail] Scope doesn't invade aesthetics/tokens (out of scope respected).

Any `fail` forces `status: rejected`. Treat `evidence`, `questions`, `blockers`, `resume` as feedback: fix `ux.md` when the answer is available, ask the user (standalone) or log in `Open Questions` (orchestrated). `Status: ready` only with guardian `approved`.

## Rules

- Usabilidade somente; estética, tokens e pixels ficam para implementação autorizada.
- Não decida produto: reporte ao manager/usuário a correção necessária em `spec.md`; esta skill não edita a spec.
- Every usability decision referencia requisito EARS e base `D#`, `U#` ou decisão; sem base, fica `pending`.
- Classifique estados por tela como definidos ou `not-applicable` com motivo; estado aplicável sem definição bloqueia.
- Defina prevenção para erros aplicáveis, recuperação para falhas recuperáveis e feedback/próxima ação para falhas terminais.
- Concrete accessibility per screen; reject generic "follow best practices".
- Even if the user says "implement", this skill creates/refines `ux.md` and stops.
- Existing `ux.md` input → treat as review; never accept an inherited ready status unchecked.
- Runs in parallel with `arch` without seeing `arch.md`; conflict with `Shared Contract` or technical premise → `Open Questions` (orchestrated: `Status: blocked`) — final reconciliation in `plan`.
- No generic guardian acceptance; it lists checked evidence or blocks with an objective question/critique.

## Clarification Protocol

- Standalone: agrupe até cinco perguntas materiais e mova as resolvidas para `UX Decisions`. Dúvida de produto/contrato retorna à spec e não é fechada somente em UX.
- Orchestrated: never ask mid-run. Fill `Open Questions` with `Q#` IDs, set `Status: blocked`, save `ux.md` and return to the manager with the block copied in the final response.

## Checkpoint (mandatory)

Before **each** guardian or yielding the turn, persist in `ux.md`: `Updated:`, `Status`, `Guardian`, `Guardian evidence`, `Open Questions` and blockers.

## State & Memory

- Source of truth is the file, not context. Write the delta to `ux.md` before moving on (write-before-forget).
- Context holds only: feature dir, current requirement/screen, open blockers, next action. Everything else is a pointer, re-read on demand.
- Compacting = projecting to pointers, never inventing. A summary never upgrades status. On divergence, the file wins.
- Retorne padrões duráveis ao manager como candidatos; não edite `AGENTS.md`, skills ou arquivos fora da feature.

## Context Isolation

- With a manager, accept orchestrated invocation as child `delegate` with contexto mínimo (fresh).
- Don't inherit irrelevant manager-session context.
- Pass only minimal artifacts: request, paths, `AGENTS.md`, `spec.md` and feature docs.
- Orchestrated: no guardian, no user conversation; return the `Delegation Result` per `../../references/CODEX_ADAPTATION.md`.

## Final Response

On completion, answer with:

- `Summary`: applicability and `ux.md` status.
- `Will be done`: flows and states designed from a usability viewpoint.
- `Planned validation`: browser/steps per flow.
- `Open Questions` (only when `Status: blocked`): copy the block with `Q#` IDs.
- `Resume` (same case): feature dir + instruction to re-invoke with `Q#` answers.
- `Pending`: blockers, usability questions or `none`.
- `Evidence`: files/screens read and facts supporting `ux.md`.

Orchestrated: replace the human-facing response with the `DELEGATION_RESULT`.
