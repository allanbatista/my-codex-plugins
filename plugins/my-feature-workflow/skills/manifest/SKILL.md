---
name: manifest
description: Orquestra e revisa o workflow completo de feature em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`, criando e mantendo `manifest.md`, `spec.md` e `plan.md`. Use como `$my-feature-workflow:manifest` quando o usuário pedir o fluxo completo, plano de execução persistido, criação ou revisão de feature, coordenação entre spec e plan, status geral, retomada, long-running work ou paralelismo. Para execução, use `$my-feature-workflow:execute`.
---

# Feature Manifest

Use esta skill como entrada padrão do plugin. Ela coordena `$my-feature-workflow:spec` e `$my-feature-workflow:plan`; execução operacional fica em `$my-feature-workflow:execute`.

Esta skill só pode editar documentos de workflow da feature. Não edite código de produto, testes, configs, migrations ou arquivos fora da pasta da feature.

Não use achismo: investigue antes de concluir, cite evidência concreta para fatos e registre como blocker/pending qualquer premissa que não puder confirmar por arquivo, comando, log, teste, browser ou resposta do usuário.

Esta skill atua como manager. Execute `$my-feature-workflow:spec` e `$my-feature-workflow:plan` em subagents isolados com `model: gpt-5.5`, `reasoning_effort: xhigh` e `fork_context: false`, passando apenas pedido do usuário, project root, feature dir/arquivo alvo e documentos necessários.

## Workflow

1. Leia o `AGENTS.md` do projeto.
2. Se o input for um diretório de feature ou arquivo (`manifest.md`, `spec.md` ou `plan.md`), use-o como fonte: leia os arquivos existentes da feature antes de decidir status.
3. Identifique o project root e crie ou selecione `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`.
4. Revise o estado existente: perguntas pendentes, decisões contraditórias, DoD fraco, contrato/persistência/harness ausentes, divergência entre spec/plan/manifest e evidência faltante.
5. Crie ou atualize `manifest.md` com links, status e ponto de retomada.
6. Use `$my-feature-workflow:spec` em subagent isolado para criar ou atualizar `spec.md`.
7. Se o subagent de spec devolver `Status: blocked` com `Clarifications Needed`, apresente as perguntas ao usuário em lote na ordem priorizada, colete as respostas e re-invoque `$my-feature-workflow:spec` no subagent isolado passando feature dir + respostas (`C#`). Repita até `ready` ou bloqueio duro. Não responda por suposição.
8. Depois do subagent de spec, confirme aprovação do guardian da spec; se faltar, dispare guardian ou devolva para a spec corrigir.
9. Só use `$my-feature-workflow:plan` em subagent isolado quando `spec.md` estiver `ready` e aprovado pelo guardian.
10. Depois do subagent de plan, confirme aprovação do guardian do plan; se faltar, dispare guardian ou devolva para o plan corrigir.
11. Durante execução longa, mantenha `manifest.md` como índice curto e `plan.md` como fonte do progresso detalhado.
12. Antes de marcar `ready`, confirme que spec e plan não deixam contrato, persistência, harness, ponto de retomada ou guardian ambíguos.
13. Ao final, responda ao usuário com um resumo curto do workflow criado/refinado e do que será feito.

## `manifest.md` Template

```markdown
# {Feature} Manifest

Status: draft | ready | running | done | fail | blocked
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}

Spec: ./spec.md
Plan: ./plan.md

## State

- Spec: missing | draft | ready | blocked
- Plan: missing | pending | running | done | fail
- Spec Guardian: missing | pending | approved | rejected
- Plan Guardian: missing | pending | approved | rejected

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

- `manifest.md` é índice, não substitui `spec.md` nem `plan.md`.
- Não consolide status, resume point, blockers ou evidência por suposição; confirme nos documentos/comandos ou registre pendência.
- Mesmo se o usuário disser "corrija", "implemente" ou "execute", esta skill deve criar/refinar `manifest.md`, `spec.md` e `plan.md` e encaminhar execução para `$my-feature-workflow:execute`; não faça patch de produto.
- Não coloque detalhe técnico extenso no manifesto.
- Quando a spec devolver `Clarifications Needed`, relé as perguntas ao usuário e re-invoque a spec com as respostas; nunca marque `ready` com clarificações abertas nem responda por achismo.
- Se `spec.md` bloquear por decisão de produto, deixe `plan.md` ausente ou marcado como bloqueado.
- Se `plan.md` divergir de `spec.md`, pare e atualize a spec primeiro.
- Ao finalizar, o manifesto deve apontar evidências suficientes para validar o DoD.
- Não marque `ready` quando a próxima execução ainda precisar adivinhar contrato, persistência, harness ou arquivos alvo.
- Não marque `ready` sem guardian aprovado para `spec.md` e `plan.md`.
- Ao receber arquivo ou diretório existente, trate a tarefa como revisão: corrija/refine `manifest.md`, `spec.md` e/ou `plan.md` antes de concluir e não aceite status pronto herdado sem checagem.
- Não marque `done` se spec, plan ou manifesto ainda tiver pergunta pendente, blocker, evidência `pending`, guardian rejeitado/pendente ou ponto de retomada indefinido.
- Quando o usuário pedir execução, retomada operacional ou coordenação de workers, encaminhe para `$my-feature-workflow:execute`.

## Context Isolation

- O manager não deve executar spec/plan inline quando puder delegar.
- Usar `spawn_agent` com `model: gpt-5.5`, `reasoning_effort: xhigh` e `fork_context: false` para spec, plan e guardians.
- Passar contexto mínimo: pedido, paths, `AGENTS.md`, feature dir e docs relevantes.
- Se subagents não estiverem disponíveis, registrar blocker/pending e declarar na resposta final.

## Final Response

Ao concluir, responda com:

- `Resumo`: spec/plan/manifest criados ou refinados e status geral.
- `Será feito`: escopo planejado em linguagem de produto, sem detalhe excessivo.
- `Próxima ação`: execução com `$my-feature-workflow:execute`, clarificação necessária ou `none`.
- `Pendências`: blockers, perguntas abertas ou `none`.
- `Evidência`: arquivos lidos/atualizados e fatos confirmados.
