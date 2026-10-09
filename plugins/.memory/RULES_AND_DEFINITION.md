# Regras duráveis do My Feature Workflow

## Runtime e entry point

- O entry point é `$my-feature-workflow:loop`; as skills são invocadas pelo usuário com `$my-feature-workflow:<skill>`.
- `loop`, `manifest` e `execute` atuam como managers na sessão raiz. Eles carregam outras skills por leitura de arquivo, nunca por invocação textual entre skills.
- Delegação usa `spawn_agent`, `wait_agent`, `followup_task` e `send_message`, sempre com `fork_turns: "none"` e contexto mínimo.
- Se as ferramentas de colaboração estiverem indisponíveis, grave `blocked`; nunca simule worker, validator ou guardian inline.

## Modelo e papéis

- Autoria, planejamento e guardians usam `gpt-6.1-sol` com `reasoning_effort: high`.
- Implementação, correção e validação prática usam `gpt-6.1-sol` com `reasoning_effort: high`.
- Papéis são contratos em `message`, não perfis selecionáveis da API; use task_name/message/fork_turns e confira o diff. Modelo/esforço efetivo só com confirmação do runtime, nunca autorrelato.
- Worker pode escrever produto e executar checks focados; `workflow-validator` e `artifact-guardian` são read-only e só aprovam com evidência positiva explícita.

## Fonte da verdade e escopo

- A atualização local via `scripts/update-plugin-cache.sh` só confirma sucesso após conferir versão, habilitação, fonte e igualdade dos arquivos e bits de execução no cache. Corrige o registro do marketplace local quando necessário e tenta recuperar uma instalação divergente removendo/reinstalando somente o plugin solicitado; falha persistente retorna erro. Sessões existentes exigem recarga; no desktop, reinicie o app.
- O estado vive nos artefatos da feature em `.features/{...}/`; o arquivo específico vence o contexto e o resumo não promove status.
- Ao receber diretório ou arquivo existente, toda skill faz revisão antes de aceitar `ready`/ `done`.
- `user-instructions.md` guarda a instrução literal dentro da pasta da feature; nunca a mova para a raiz.
- `manifest`, `spec`, `ux`, `arch` e `plan` só criam/refinam documentos de workflow. Produto, testes, configs e migrations só mudam por worker via `execute`.
- Antes de cada dispatch ou handoff, persista `Updated:`, status, resume point, blockers e evidência (write-before-forget).

## Autoria e gates

- `spec` percorre discovery rastreável (contratos/APIs, persistência, rotas, jobs/filas, configs, testes, dependências, telemetria e owners), traça fluxo atual ponta a ponta quando existir; greenfield confirmado registra none — greenfield com base D#. Registra achados D#.
- Requisitos usam EARS; critérios usam Dado/Quando/Então; fatos apontam para `D#` ou decisão registrada.
- Clarificações materiais são priorizadas por impacto × incerteza, no máximo 5 por rodada; em modo orquestrado, `Status: blocked` e retorno ao manager.
- `Shared Contract` deve ser `closed` ou `none` antes de `ux` e `arch` paralelos. O `manifest` usa as Validation surfaces da spec para decidir aplicabilidade.
- Guardians aplicam rubrica verificável e minimalismo; qualquer falha rejeita o artefato. Só `ready` com guardian `approved`.

## Planejamento, execução e validação

- `plan` produz Impact Map, Size Estimate, DAG, write sets, batches e handoff de validação (superfícies, aplicabilidade e resultado observável; comandos concretos pertencem a validation); o Scope Budget Gate bloqueia expansão não confirmada.
- `validation` distingue autoria/revisão, auditoria de evidências e execução solicitada; falhas de produto retornam a execute no escopo autorizado. Mantém `validation.md` como fonte única do Validation Plan/Progress. Cada `V#` tem alvo, método executável e evidência observável; só vira `pass` com aprovação independente.
- `execute` faz spawn de todo batch independente antes de aguardar; cada task tem um worker e exatamente um validator por tentativa. Falha volta ao worker; o manager não corrige produto.
- `loop` integra batches, roda E2E raiz, aplica anti-thrash/ceiling e só converge com Outcome Guardian aprovado.
- Worktrees paralelos exigem write sets disjuntos, isolamento de estado/porta e merge somente após validação.

## Skills auxiliares

- `stakeholder-doc` cria DOCX editável de uma página para alinhamento de funcionalidade em alto nível, com ilustrações opcionais e revisão visual após renderização; opera independentemente do workflow técnico e não altera seus artefatos ou status.
- `incident` exige CloudWatch/observability, causa raiz confirmada, correção enxuta, validação, deploy versionado e monitoramento pós-deploy antes do gate “tudo corrigido”.
- `ship-pr-to-deploy` acompanha `head_sha`, `reviewed_sha` e `green_sha`; exige squash com título/corpo profissionais, sem bypass; cria tag no SHA incorporado, publica GitHub Release com descrição profissional mesmo quando deploy não se aplica e divulga a release confirmada em `releases`. Política incompatível com squash ou Release ausente mantém bloqueio.
- `discord-webhook-messages` publica exatamente uma mensagem terminal por tarefa, somente pelo principal, via bot em thread própria; não usa webhook, não expõe segredos e restringe menções.
- `jev` consulta OpenRouter Decisions com perguntas tipadas e probabilidades; erros ou incerteza não aprovam ações, e o julgamento não substitui autorização nem validação determinística.
- As skills usam `jev` como apoio consultivo em dúvidas semânticas de aderência, cobertura, contradição e classificação, por leitura do `../jev/SKILL.md`; preservam permissões, write sets, checkpoints, budgets e aceite independente. A consulta exige autorização de processamento externo e não promove statuses nem cria um gate obrigatório; `worktree` mantém verificações determinísticas sem consulta rotineira.
- `memory` mantém `memory/<dominio>/README.md` e um arquivo por componente com paths reais.
- `worktree` delega criação/remoção exclusivamente a mkworktree/rmworktree. SQLite exige suporte já existente no projeto; init verifica slot/porta e não sobrescreve ambiente; migração explícita não executa env como shell nem mascara falhas; reset exige autorização e preserva backups.

## Extração de skills

Uma receita repetida 2–3 vezes é candidata a skill project-local; extração exige task autorizada, somente no worktree principal, após merge, uma por vez e com guardian. Não crie abstrações para one-off.
