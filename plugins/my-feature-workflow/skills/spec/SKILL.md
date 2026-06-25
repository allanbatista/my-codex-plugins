---
name: spec
description: Cria, revisa e mantém apenas o `spec.md` de uma feature em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/spec.md`. Use como `$my-feature-workflow:spec` quando o usuário pedir spec, especificação, contrato de produto, Definition of Done, classificação da intenção do usuário, esclarecimento de requisitos, revisão de uma feature existente, ou quando uma feature precisar de perguntas antes do plano técnico.
---

# Feature Spec

Use esta skill para fechar o contrato de produto antes de qualquer plano técnico.

Esta skill só pode editar documentos de workflow da feature. Não edite código de produto, testes, configs, migrations ou arquivos fora da pasta da feature.

Não use achismo: investigue antes de concluir, cite evidência concreta para fatos e registre como `pending` qualquer afirmação que não puder confirmar por arquivo, comando, log, teste, browser ou resposta do usuário.

Quando esta skill for chamada por outra skill do `my-feature-workflow`, execute em subagent isolado com `fork_context: false`, recebendo apenas pedido do usuário, project root, feature dir/arquivo alvo e documentos da feature necessários. Não dependa do contexto acumulado da sessão manager.

## Workflow

1. Leia o `AGENTS.md` do projeto.
2. Identifique o project root. Se houver dúvida real, pergunte.
3. Se o input for um diretório de feature ou arquivo (`manifest.md`, `spec.md` ou `plan.md`), use-o como fonte: leia os arquivos existentes da feature antes de decidir status.
4. Antes de escrever escopo, reflita e registre a intenção real do usuário: alteração pontual/localizada ou feature ponta a ponta. Se isso mudar escopo, validação ou contrato, pergunte.
5. Use uma pasta existente `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/` quando indicada; senão crie uma nova com data/hora local e `short-desc` em kebab-case ASCII.
6. Revise o estado existente: perguntas pendentes, decisões contraditórias, DoD fraco, contrato/persistência/harness ausentes, divergência entre spec/plan/manifest e evidência faltante.
7. Faça perguntas até entender objetivo, escopo, fora de escopo, usuários afetados, restrições, riscos e DoD.
8. Feche explicitamente contrato, persistência, evidência obrigatória e fora de escopo antes de `Status: ready`.
9. Não infira requisito não óbvio. Registre como `pending` e pare quando bloquear a especificação.
10. Escreva ou atualize somente `spec.md`. Não escreva `plan.md`.
11. Ao final, responda ao usuário com um resumo curto do que foi especificado e do que a execução futura deve fazer.

## Template

```markdown
# {Feature}

Status: draft | ready | blocked
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}

## Objective

{O que deve existir ou mudar do ponto de vista do usuário/sistema.}

## Context

{Por que isso é necessário, estado atual conhecido e restrições relevantes.}

## Intent Classification

- User intent: {pontual/localizada | feature ponta a ponta | pending}
- Rationale: {por que essa classificação é correta}
- Coverage expectation: {somente fluxo afetado | contrato completo end-to-end | pending}

## Scope

- {Incluído}

## Out of Scope

- {Excluído}

## Questions and Decisions

- Q: {pergunta}
  A: {resposta ou pending}

## Contract and Persistence

- Changed contracts: {public/internal contracts or none}
- Persistence: {where state/config/data lives, or none}
- Validation surfaces: {frontend/backend/job/infra/browser/API/consumer}
- Ambiguities: {none | pending decision}

## Acceptance Criteria

- {Critério observável}

## Definition of Done

- [ ] Resultado de produto completo.
- [ ] Contratos públicos/internos alterados estão listados.
- [ ] Validação automatizada ou bloqueio exato registrado.
- [ ] Evidência real exigida para frontend/backend/job/infra está definida.
```

## Rules

- Mantenha o conteúdo sem detalhes técnicos de implementação.
- Não marque requisitos, escopo, contratos, persistência ou validação como definidos sem evidência ou decisão registrada.
- Mesmo se o usuário disser "corrija", "implemente" ou "execute", esta skill deve criar/refinar `spec.md` e parar; não faça patch de produto.
- Comece pelo menor escopo fiel ao pedido. Não transforme correção localizada em feature ponta a ponta sem evidência ou decisão explícita.
- Se a intenção real do usuário estiver ambígua entre ajuste pontual e feature end-to-end, registre `pending` em `Intent Classification` e pergunte antes de `Status: ready`.
- Use `Status: ready` só quando `plan.md` puder ser escrito sem decisões de produto pendentes.
- Não use `Status: ready` se contrato, persistência, harness, usuário afetado ou fora de escopo estiver ambíguo.
- Quando uma ambiguidade bloquear execução segura, pergunte ao usuário ou registre `pending` em `Questions and Decisions`.
- Ao receber arquivo ou diretório existente, trate a tarefa como revisão: corrija/refine o `spec.md` antes de concluir e não aceite status pronto herdado sem checagem.
- Se `plan.md` ou `manifest.md` revelarem lacuna de produto, puxe a lacuna para `spec.md` como pergunta/decisão pendente.
- Se existir `manifest.md`, atualize apenas links/status da spec quando isso for necessário para manter consistência.

## Context Isolation

- Preferir executar esta skill em subagent isolado quando houver um manager/orquestrador.
- Usar `fork_context: false` para evitar herdar contexto irrelevante.
- Passar somente artefatos mínimos: pedido, paths, `AGENTS.md` e documentos da feature.
- Se subagents não estiverem disponíveis, declarar isso na resposta final e não usar contexto oculto como evidência.

## Final Response

Ao concluir, responda com:

- `Resumo`: intenção classificada, objetivo e escopo acordado.
- `Será feito`: resultados esperados do ponto de vista do usuário/sistema.
- `Pendências`: perguntas, blockers ou `none`.
- `Evidência`: arquivos lidos/atualizados e fatos confirmados que sustentam a spec.
