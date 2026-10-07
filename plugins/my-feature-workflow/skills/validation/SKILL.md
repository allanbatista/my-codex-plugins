---
name: validation
description: Cria ou revisa validation.md, audita evidências ou executa validações quando solicitado. Use `$my-feature-workflow:validation` para planejamento, checklist, execução de API/E2E e conferência independente. Orquestrada por manifest, escreve somente o plano; falhas de produto retornam a execute dentro da autorização existente.
---

# Feature Validation

## Runtime & Delegation

Leia e siga `../../references/CODEX_ADAPTATION.md` para delegação, isolamento, reconciliação de estado e checkpoints no Codex.

### Modos de Operação

1. **Modo Orquestrado (Child de `manifest`):**
   - Roda como child `delegate` com contexto mínimo via `spawn_agent({ task_name: "f01_validation_author_i01_a01", model: "gpt-6.1-sol", reasoning_effort: "high", fork_turns: "none", message: "Papel: delegate; escreva somente validation.md com o contexto e critérios recebidos." })`.
   - Escopo: formulação exclusiva do artefato de planejamento `validation.md` da feature (nunca edita código de produto nem roda validações inline).
   - Retorna apenas o envelope canônico `DELEGATION_RESULT` para o manager.

2. **Modo standalone:** classifique a intenção como `author-review`, `evidence-audit` ou `execute` antes de delegar.
   - `author-review`: monte/revise o checklist em `validation.md` e rode somente seu guardian; não execute testes nem corrija produto.
   - `evidence-audit`: delegue somente a conferência read-only de evidências existentes ao validator.
   - `execute`: quando solicitado, um worker executa itens `V#` no ambiente autorizado e um validator confere cada tentativa.
   - Intenção ambígua assume planejamento. Falha que exigir mudança de produto retorna a `execute`; a autorização já existente pode cobrir a correção, mas um pedido só de teste/revisão não a concede.
   - Efeitos destrutivos e produção exigem autorização específica, sem perguntar novamente por ações já autorizadas.

### Fronteira de Escrita e Segurança (Fail-Closed)

- **Manager de Validação (sessão raiz):** edita apenas `validation.md` (status, progresso, evidências registradas, resume point e `Updated:`). Jamais edita código de produto, testes ou configurações diretamente.
- **Worker:** executa somente métodos e coleta de evidência autorizados, com write set explícito; não corrige produto nesta skill.
- **Validador:** contrato read-only declarado em `message`; não edita nem executa testes/mutações. Confira o diff após o retorno; o runtime não impõe permissões por papel.
- Sem adivinhação: toda conclusão deve ser sustentada por evidência concreta (stdout/stderr observável sem segredos, exit code, log, response de API, DOM/screenshot de frontend). Sem evidência reproduzível = blocker.

---

## Preflight e Runtime Canary

Antes do primeiro dispatch de subagent no modo standalone:

1. Confirme as ferramentas de colaboração e contratos comportamentais de papéis conforme `../../references/CODEX_ADAPTATION.md`.
2. Persista o `Execution Context`: ambiente/URL, conta ou entidade de teste, entrada, etapas aplicáveis, resultado esperado, ferramentas, correlação e autorização dos efeitos. Pré-requisito ausente mantém `blocked` em modo execute; não bloqueia a autoria do roteiro quando a lacuna está registrada.
3. **Runtime Canary (somente no modo execute):** execute um canary read-only antes de iniciar as validações:
   ```text
  spawn_agent({
    task_name: "f01_validation_canary_r01_a01",
    model: "gpt-6.1-sol",
    reasoning_effort: "high",
    fork_turns: "none",
    message: "Canary: sem escrever nada, reporte pwd; git rev-parse --show-toplevel; git branch --show-current; conectividade. Retorne DELEGATION_RESULT com evidence.",
   })
   ```
   Confirme root/branch e acesso às superfícies necessárias. Modelo/esforço são os parâmetros solicitados no dispatch; autorrelato não comprova modelo efetivo. Divergência de diretório, falta de acesso ou rejeição da ferramenta mantém `blocked`. Use task_name único por item/tentativa, sem hífens.

---

## Workflow

### 1. Descoberta e Determinação do Modo
1. Leia o `AGENTS.md` do projeto.
2. Identifique o modo de execução: **standalone** (invocado diretamente pelo usuário) ou **orquestrado** (child `delegate` invocado pelo `manifest`).
3. Localize a pasta da feature em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/` ou o escopo indicado pelo usuário. Se já existirem `spec.md`, `plan.md` e `validation.md`, leia todos os artefatos existentes.
4. No modo orquestrado, o `validation.md` só é formulado **após** `spec.md` e `plan.md` estarem `ready` com seus guardians `approved`.

### 2. Formulação do Checklist / Validation Plan
Monte ou atualize o `Validation Plan` em `validation.md` **antes** de qualquer execução de validação. Cada item `V#` deve cobrir uma superfície ou requisito da feature/escopo e conter obrigatoriamente os três pilares:

1. **O que será validado:**
   - Descrição clara do comportamento, endpoint, componente visual, fluxo de usuário ou regra de negócio sendo validada.
   - Vínculo direto com o requisito EARS (`R#`) e critério de aceite (Dado/Quando/Então) da spec.
   - Superfície técnica afetada (ex: `API`, `Frontend/E2E`, `CLI`, `Database`, `Integration`).

2. **O que precisa ser feito:**
   - Roteiro passo a passo e comandos executáveis exatos.
   - Para **Validação por API:** comandos `curl`/scripts com método HTTP, URL/endpoint, headers (autenticação, Content-Type), payload de request JSON, query params e parâmetros de rota.
   - Para **Validação E2E (incluindo Frontend):** passos do fluxo de interface (abertura de rota/URL, renderização de elementos UI, preenchimento de inputs, cliques em botões, disparo de ações assíncronas, navegação entre telas, validação de responsividade e comportamento visual).
   - Para **Testes Automatizados:** comando exato de teste focado (ex.: `npm test -- ...`, `pytest ...`, `cargo test ...`).

3. **O que precisa ser confirmado para passar com sucesso:**
   - Critérios de aceite objetivos e mensuráveis.
   - Saída observável esperada: exit code `0`, HTTP Status Code esperado (ex: `200 OK`, `201 Created`, `400 Bad Request` em caso de erro esperado).
   - Assertividade no payload retornado (campos, tipos e valores obrigatórios).
   - Estado visual e DOM no frontend (componentes visíveis, mensagens de sucesso/erro renderizadas, estado reativo atualizado, ausência de erros no console do navegador).
   - Integridade de persistência (dados gravados corretamente no banco/armazenamento).

### Apoio consultivo do JEV

Quando houver dúvida semântica sobre cobertura ou suficiência do roteiro, o autor/manager lê [../jev/SKILL.md](../jev/SKILL.md) antes do guardian do plano. Envie os requisitos/AC, itens `V#`, passos e resultados esperados; use Noul por critério: o roteiro exercita o comportamento e observa o resultado final exigido, inclusive erros relevantes?

Depois da coleta prática, o manager pode usar Noul para identificar afirmações do relatório que extrapolem as evidências brutas, registrando o sinal consultivo em `validation.md`. O `workflow-validator` continua sem executar comandos ou chamar o helper; verifica as evidências de forma independente. JEV não executa E2E nem promove um item a `pass`; em fluxo controlado por `loop`, preserve a ordem dos children e o checkpoint raiz.

### 3. Guardião do Plano de Validação (Artifact Guardian)

`author-review` encerra após esta etapa com `Status: ready` e guardian aprovado. `evidence-audit` usa o roteiro existente e vai à conferência, sem iniciar testes. Apenas `execute` segue à coleta prática.
- No modo standalone, antes de iniciar a execução dos testes, submeta o `validation.md` ao `artifact-guardian`:
 ```text
 spawn_agent({
   task_name: "f01_validation_guardian_i01_a01",
   model: "gpt-6.1-sol",
   reasoning_effort: "high",
   fork_turns: "none",
   message: "Audite o validation.md em {path} aplicando a rubrica de validação. Verifique se todos os itens V# possuem: o que será validado, o que precisa ser feito (método/comandos concretos) e o que precisa ser confirmado para passar (evidência esperada observável), cobrindo as superfícies aplicáveis e seu resultado final. Retorne DELEGATION_RESULT.",
  })
  ```
- Aprovado: persista `Artifact Guardian: approved`, evidência da rubrica e `Status: ready`. Rejeição exige ajuste mínimo; três tentativas sem avanço ou decisão/evidência ausente mantêm `blocked`.

### 4. Delegação da Execução da Validação para o Subagent `worker`
Para cada item `V#` (ou lote de itens independentes):
1. Atualize o `Validation Progress` em `validation.md` com status `running`.
2. Dispare o subagent `worker` com escopo fechado para executar a validação prática:
   ```text
   spawn_agent({
     task_name: "f01_v01_worker_i01_a01",
     model: "gpt-6.1-sol",
     reasoning_effort: "high",
     fork_turns: "none",
     message: "Você é o worker responsável por executar a validação prática do item {V#}.\nLeia validation.md e execute estritamente os passos do método:\n- O que fazer: {passos/comandos de API, E2E/front ou testes}\n- O que confirmar: {critérios de sucesso e saída esperada}\nColete a evidência observável relevante, com segredos e dados sensíveis redigidos (stdout/stderr relevante e sanitizado, exit codes, responses de API, logs de execução, estados de UI/DOM).\nNão edite código de produto durante a execução do teste.\nRetorne DELEGATION_RESULT com a evidência detalhada e arquivos afetados.",
   })
   ```
3. Registre no `validation.md` (`Validation Progress`) a evidência prática sanitizada produzida pelo worker e marque o status preliminar (`pending` para conferência do validador).

### 5. Delegação da Checagem Independente para o Subagent `workflow-validator`
Para cada validação executada:
1. Dispare exatamente um subagent `workflow-validator` (read-only):
   ```text
   spawn_agent({
     task_name: "f01_v01_validator_i01_a01",
     model: "gpt-6.1-sol",
     reasoning_effort: "high",
     fork_turns: "none",
     message: "Você é o validador independente da validação do item {V#}.\nLeia AGENTS.md, spec.md, plan.md, validation.md e a evidência produzida pelo worker.\nVocê é estritamente read-only: não altere arquivos nem execute testes/comandos mutantes; inspeção read-only é permitida.\nConfira os critérios de sucesso das superfícies aplicáveis até o resultado final, com evidência correlacionada.\nExija saída observável real, exit codes, status HTTP e estados de UI comprovados.\nConceda aprovação positiva explícita ('pass') somente se comprovado; ausência de erro não é aprovação.\nRetorne DELEGATION_RESULT com approved/rejected, itens conferidos e causa mínima se rejeitado.",
   })
   ```
2. Analise o retorno do validador:
   - **Aprovado (`approved` / `pass`):** registre a conferência positiva na tabela `Validation Progress` do `validation.md` e promova o item para `pass`.
   - **Rejeitado (`rejected` / `fail`):** registre o motivo da falha, aponte a discrepância e promova o item para `fail`, iniciando o loop de correção.

### 6. Falha e Revalidação

1. Persista causa observada, evidência, impacto e itens `V#` afetados; diferencie falha de produto, ambiente, dados, ferramenta e evidência insuficiente.
2. Alteração de produto exige handoff ao manager/`execute`, com task e write set dentro do escopo autorizado. Sem autorização de correção, registre `fail`/`blocked` e entregue o diagnóstico concreto; esta skill não cria um worker de correção de produto.
3. Após correção por `execute`, invalide os itens afetados, reexecute o menor fluxo completo e submeta nova evidência ao validator.
4. Tentativas sem novo avanço respeitam o budget existente ou três por causa; ao esgotá-lo, mantenha `blocked`.

### 7. Fechamento e Sincronização
1. Atualize o cabeçalho `Status:` do `validation.md` para `done` (se todos os itens forem `pass` com conferência aprovada) ou `fail`/`blocked`.
2. Atualize o timestamp `Updated: {YYYY-MM-DD HH:MM}`.
3. No modo standalone, apresente o relatório final consolidado ao usuário.
4. No modo orquestrado, retorne o `DELEGATION_RESULT` canônico ao manager chamador.

---

## Template de `validation.md`

```markdown
# {Feature} — Plano e Progresso de Validação

Status: draft | ready | running | done | fail | blocked
Artifact Guardian: pending | approved | rejected
Guardian evidence: {referência ao veredito e rubrica | none}
Spec: ./spec.md
Plan: ./plan.md
Updated: {YYYY-MM-DD HH:MM}

> `Validation Plan` formulado **antes** de qualquer validação; `Validation Progress` rastreado item a item.
> Cada item contém: o que será validado, o que precisa ser feito e o que precisa ser confirmado para passar.

## Execution Context

- Ambiente/URL e conta/entidade de teste: {alvo autorizado}
- Entrada, etapas aplicáveis e resultado final esperado: {fluxo}
- Ferramentas, acesso e efeitos autorizados: {prérequisitos}
- Correlação e referências: {request/run/entity ID e artefatos}

## Validation Plan

Itens `V#` derivados dos requisitos da spec e tasks do plano, cobrindo as superfícies aplicáveis e testes pertinentes. HTTP 2xx/healthcheck isolado não comprova processamento; correlacione API, workers/consumers, persistência, storage e UI somente quando existirem no fluxo.

### V1 — {Nome do item / Funcionalidade}

- **O que será validado:** {descrição do comportamento/funcionalidade, componente, endpoint ou fluxo afetado}
- **Requisito/AC:** {R#} ({AC Given/When/Then})
- **Superfície:** API | Frontend/E2E | CLI | Integration
- **O que precisa ser feito:**
  - Passo 1: `{comando concreto / chamada de API / ação no front}`
  - Passo 2: `{comando concreto / verificação de estado}`
- **O que precisa ser confirmado para passar com sucesso:**
  - Saída observável: `{saída esperada no terminal / log}`
  - Exit code esperado: `0`
  - Status HTTP / Resposta API: `{ex: 200 OK com payload schema { id, status: "active" }}`
  - Estado visual / Frontend: `{ex: componente renderizado com texto X, sem erros no console}`
  - Persistência: `{ex: registro gravado na tabela Y com status Z}`
- **Fase/task produtora:** {Phase/task do plan.md ou standalone}

### V2 — {Nome do item de API}

- **O que será validado:** Validação de endpoint de API `{METHOD /path}` sob condições normais e casos de erro.
- **Requisito/AC:** {R#}
- **Superfície:** API
- **O que precisa ser feito:**
  - `curl -s -X POST http://localhost:PORT/api/v1/... -H "Content-Type: application/json" -d '{"key":"value"}'`
- **O que precisa ser confirmado para passar com sucesso:**
  - HTTP `200 OK` (ou `201 Created`), JSON contendo campos obrigatórios, exit code `0`.

### V3 — {Nome do item E2E / Frontend}

- **O que será validado:** Fluxo de ponta a ponta na interface do usuário (Frontend UI + integração Backend).
- **Requisito/AC:** {R#}
- **Superfície:** Frontend/E2E
- **O que precisa ser feito:**
  - Navegar até `{URL/rota}`, interagir com `{elementos/botões}`, preencher formulário `{dados}`, submeter.
- **O que precisa ser confirmado para passar com sucesso:**
  - Renderização visual correta, mensagem de sucesso visível na UI, dados refletidos na tela e na API, sem erros no console.

## Validation Progress

Rastreamento item a item. O subagent `worker` produz as evidências práticas e o subagent independente `workflow-validator` audita e confere cada item antes de promover para `pass`.

| Item | Superfície | Status | Evidência prática produzida | Conferido pelo workflow-validator |
|---|---|---|---|---|
| V1 — {Nome} | Integration | pending | pending | pendente |
| V2 — {Nome} | API | pending | pending | pendente |
| V3 — {Nome} | Frontend/E2E | pending | pending | pendente |

## Registro de Correções e Retestes (Fix & Re-validation Log)

| Item | Falha identificada | Correção aplicada (Worker) | Novo reteste | Veredicto Validator |
|---|---|---|---|---|
| - | Nenhuma falha até o momento | - | - | - |

## Regras de Promoção e Invalidação

- **Promoção:** um item só vira `pass` com evidência prática registrada (saída observável + exit code / HTTP / estado UI) e conferência positiva explícita do `workflow-validator`.
- **Falha e Correção:** registre fail; mudança de produto exige handoff autorizado a execute e sua Validation Correction Reopen. Após correção, reabra os itens afetados e revalide.
- **Bloqueio:** itens `pending`/`fail` bloqueiam `Status: done`, `converged` e merge.
- **Cascata (C2/D6):** mudança substantiva em `spec.md` ou `plan.md` rebaixa `validation.md` para `draft` e o guardian para `pending`, resetando itens `pass` anteriores para `pending`.
- **Limite de escrita:** autoria orquestrada pertence ao delegate exclusivo; progresso pertence ao manager. Este arquivo nunca entra no write set de workers paralelos.

## Resume Point

- Last completed item: {none}
- Next item: {V# | none}
- Current blockers: {none | lista}
```

---

## Artifact Guardian

O `artifact-guardian` é invocado no modo standalone após a formulação de `validation.md` (e no modo orquestrado pelo manager). Recebe contrato read-only em message; mutação invalida o veredito.

### Rubrica Obrigatória

Registre cada critério como `pass/fail` no campo `evidence` do `DELEGATION_RESULT`:

- [pass/fail] Cada R#/AC# tem V# que observa seu resultado final ou not-applicable justificado.
- [pass/fail] `Validation Plan` formulado antes de executar as validações, cobrindo todas as superfícies da feature/escopo.
- [pass/fail] Cada item `V#` detalha com clareza os 3 pilares: (1) o que será validado (com vínculo a `R#`), (2) o que precisa ser feito (método/comandos concretos, requests de API ou passos E2E) e (3) o que precisa ser confirmado para passar (saída observável, exit code, HTTP status, estado visual).
- [pass/fail] Cobertura expressa de **API** e **E2E (incluindo Frontend)** quando aplicáveis ao escopo.
- [pass/fail] `Validation Progress` contém um registro por item `V#`, rastreando evidências práticas e status de conferência pelo `workflow-validator`.
- [pass/fail] `Status` e `Updated:` consistentes; nenhum `pass` sem veredito explícito positivo do validador.

Qualquer `fail` exige `status: rejected`. O manager aplica o ajuste mínimo em `validation.md` e revalida com o guardian.

---

## Regras

- Status permitidos: `draft`, `ready`, `running`, `done`, `fail`, `blocked`.
- Separação: manager não edita produto nem executa testes; worker coleta evidência e validator a audita. Correção de produto usa execute conforme autorização existente.
- Formulário prévio obrigatório: nunca execute validações sem o `Validation Plan` estruturado.
- A cobertura deriva das superfícies da spec/escopo. Comportamento executável exige o menor E2E completo; API, browser, workers, banco e storage só quando aplicáveis. CLI usa execução e artefatos reais. Documentação usa conteúdo final e diff. Registre `not-applicable` com motivo.
- Frontend aplicável usa Browser real com URL, ações, DOM/screenshot e efeitos observados. Backend correlaciona requisição HTTP até processamento e persistência final.
- Redija tokens, cookies, credenciais, URIs e dados pessoais antes de persistir evidência.
- Evidência real obrigatória: "parece certo", leitura de diff ou resumo genérico não são evidências. Exija stdout/stderr relevante e sanitizado, exit codes, responses de API e confirmação de estado de tela.
- Falhas de produto retornam a execute para correção autorizada; depois, revalide os itens afetados. Não amplie escopo para obter aprovação.
- Sem promoção por silêncio: o `workflow-validator` deve aprovar positivamente cada item de forma inequívoca.
- No modo orquestrado: retorna apenas `DELEGATION_RESULT` e não executa validação inline.

---

## Skill Extraction

Receitas de validação repetitivas tornam-se skills de projeto:
- **Gatilho:** mesma sequência de validação/comandos repetida em ≥ 2–3 itens ou features.
- **Ação:** registre o candidato; extração exige task autorizada e write set próprio.
- Roda apenas no worktree principal, após merge, uma extração por vez.

---

## Checkpoint (obrigatório)

Antes de qualquer chamada de subagent, guardian ou encerramento de turno, registre em `validation.md`: `Updated:`, ponto de retomada, status dos itens, evidências coletadas e blockers.

---

## Estado e Memória

- O arquivo `validation.md` é a fonte da verdade, não o contexto efêmero da sessão. Escreva deltas antes de prosseguir (write-before-forget).
- O contexto retém apenas: diretório da feature, item atual em validação, blockers e próxima ação.
- Divergência entre contexto e arquivo: o arquivo sempre vence.

---

## Isolamento de Contexto

- Subagents (`worker`, `workflow-validator`, `artifact-guardian`, `delegate`) recebem apenas o contexto mínimo necessário para sua tarefa específica.
- Nunca repasse conversas inteiras ou históricos de sessões passadas.

---

## Resposta Final

No encerramento standalone, respeite a intenção:

- `author-review`: status ready/blocked, roteiro, guardian, pré-requisitos e próxima ação; não declare testes executados.
- `evidence-audit`: referências auditadas e veredito, sem afirmar nova execução.
- `execute`: use o relatório abaixo de execução, correções/retestes via execute e evidências efetivamente obtidas.

Relatório do modo execute:

- **Sumário da Validação:** objetivo da validação e status consolidado (`done` | `fail` | `blocked`).
- **Checklist de Validações Executadas:** itens `V#` detalhando o que foi validado, passos executados e confirmações obtidas (API, E2E/Frontend, Testes).
- **Evidências Práticas:** comandos executados, exit codes, responses de API e validações visuais de UI registradas.
- **Relatório de Correções e Retestes:** problemas encontrados, correções aplicadas pelo worker e revalidações aprovadas pelo workflow-validator.
- **Veredito do Validador Independente:** confirmação explícita do `workflow-validator` atestando o sucesso de cada item.
- **Itens Abertos / Bloqueios:** blockers pendentes ou `nenhum`.

No **modo orquestrado**, substitua a resposta humana pelo envelope canônico `DELEGATION_RESULT`.
