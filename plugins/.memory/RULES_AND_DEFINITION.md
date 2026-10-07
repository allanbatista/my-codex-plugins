# Regras duráveis do My Feature Workflow

## Runtime e entry point

- O entry point é `$my-feature-workflow:loop`; as skills são invocadas pelo usuário com `$my-feature-workflow:<skill>`.
- `loop`, `manifest` e `execute` atuam como managers na sessão raiz. Eles carregam outras skills por leitura de arquivo, nunca por invocação textual entre skills.
- Delegação usa `spawn_agent`, `wait_agent`, `followup_task` e `send_message`, sempre com `fork_context: false` e contexto mínimo.
- Se as ferramentas de colaboração estiverem indisponíveis, grave `blocked`; nunca simule worker, validator ou guardian inline.

## Modelo e papéis

- Autoria, planejamento e guardians usam `gpt-6.1-sol` com `reasoning_effort: high.
- Implementação, correção e validação prática usam ``gpt-6.1-sol`` com `reasoning_effort: high.
- Worker pode escrever produto e executar checks focados; `workflow-validator` e `artifact-guardian` são read-only e só aprovam com evidência positiva explícita.

## Fonte da verdade e escopo

- O estado vive nos artefatos da feature em `.features/{...}/`; o arquivo específico vence o contexto e o resumo não promove status.
- Ao receber diretório ou arquivo existente, toda skill faz revisão antes de aceitar `ready`/ `done`.
- `user-instructions.md` guarda a instrução literal dentro da pasta da feature; nunca a mova para a raiz.
- `manifest`, `spec`, `ux`, `arch` e `plan` só criam/refinam documentos de workflow. Produto, testes, configs e migrations só mudam por worker via `execute`.
- Antes de cada dispatch ou handoff, persista `Updated:`, status, resume point, blockers e evidência (write-before-forget).

## Autoria e gates

- `spec` percorre discovery rastreável (contratos/APIs, persistência, rotas, jobs/filas, configs, testes, dependências, telemetria e owners), traça um fluxo atual ponta a ponta e registra achados `D#`.
- Requisitos usam EARS; critérios usam Dado/Quando/Então; fatos apontam para `D#` ou decisão registrada.
- Clarificações materiais são priorizadas por impacto × incerteza, no máximo 5 por rodada; em modo orquestrado, `Status: blocked` e retorno ao manager.
- `Shared Contract` deve ser `closed` ou `none` antes de `ux` e `arch` paralelos. O `manifest` usa as Validation surfaces da spec para decidir aplicabilidade.
- Guardians aplicam rubrica verificável e minimalismo; qualquer falha rejeita o artefato. Só `ready` com guardian `approved`.

## Planejamento, execução e validação

- `plan` produz Impact Map, Size Estimate, DAG, write sets, batches e harness concreto; o Scope Budget Gate bloqueia expansão não confirmada.
- `validation` mantém `validation.md` como fonte única do Validation Plan/Progress. Cada `V#` tem alvo, método executável e evidência observável; só vira `pass` com aprovação independente.
- `execute` faz spawn de todo batch independente antes de aguardar; cada task tem um worker e exatamente um validator por tentativa. Falha volta ao worker; o manager não corrige produto.
- `loop` integra batches, roda E2E raiz, aplica anti-thrash/ceiling e só converge com Outcome Guardian aprovado.
- Worktrees paralelos exigem write sets disjuntos, isolamento de estado/porta e merge somente após validação.

## Skills auxiliares

- `incident` exige CloudWatch/observability, causa raiz confirmada, correção enxuta, validação, deploy versionado e monitoramento pós-deploy antes do gate “tudo corrigido”.
- `ship-pr-to-deploy` acompanha `head_sha`, `reviewed_sha` e `green_sha`; não faz merge bypass; cria tag no SHA incorporado e publica release note profissional e padronizada em `releases`.
- `discord-webhook-messages` publica via bot em threads por sessão; não usa webhook, não expõe segredos e restringe menções.
- `websearch` usa apenas `scripts/websearch.py`, cita o conteúdo retornado e trata erro da API como blocker.
- `jev` consulta OpenRouter Decisions com perguntas tipadas e probabilidades; erros ou incerteza não aprovam ações, e o julgamento não substitui autorização nem validação determinística.
- As skills usam `jev` como apoio consultivo em dúvidas semânticas de aderência, cobertura, contradição e classificação, por leitura do `../jev/SKILL.md`; preservam permissões, write sets, checkpoints, budgets e aceite independente. A consulta não promove statuses nem cria um gate obrigatório; `worktree` mantém verificações determinísticas sem consulta rotineira.
- `memory` mantém `memory/<dominio>/README.md` e um arquivo por componente com paths reais.
- `worktree` usa SQLite e portas isoladas; o helper do repositório (`mkworktree`, quando disponível) tem precedência para criar worktrees.

## Extração de skills

Uma receita repetida 2–3 vezes pode virar skill project-local, mas somente no worktree principal, após merge, uma por vez e com guardian. Não crie abstrações para one-off.

