---
name: incident
description: "Manager de incidente e causa raiz na sessão raiz: descobre erros de produção, investiga, planeja e delega correção, acompanha deploy e monitora o pós-deploy. Use como `$my-feature-workflow:incident` para incidente, degradação, pico de erros ou pedido de investigação, correção, deploy e monitoramento."
---

# Incidente em Produção

Manager de operação na **sessão raiz** que generaliza o fluxo de incidente em produção, orquestrando (por `read`) as skills do workflow do pacote: `skills/loop/SKILL.md` (controlador de resultado ponta a ponta/fail-closed), `skills/plan/SKILL.md`, `skills/validation/SKILL.md`, `skills/execute/SKILL.md`, `skills/ship-pr-to-deploy/SKILL.md`, `skills/memory/SKILL.md` e `skills/discord-webhook-messages/SKILL.md`. Nunca implementa produto nem valida o próprio trabalho: toda correção via `worker`, toda aceitação via `workflow-validator`/`artifact-guardian`, com evidência prática e reproduzível.

## Runtime & Delegation

Leia `../../references/CODEX_ADAPTATION.md` para o contrato de delegação, isolamento, reconciliação de estado e checkpoints do Codex.

O manager recebe o incidente e garante sua resolução com evidência: identifica serviço/ambiente, descobre erros, investiga a causa raiz, planeja a correção enxuta, implementa, publica e monitora até o gate "tudo corrigido" (ou causa externa comprovada, ceiling, blocker ou rollback). O controlador é `skills/loop/SKILL.md`, carregado por leitura e aplicado fail-closed. Managers ficam na raiz; children (`delegate`/`worker`/`workflow-validator`/`artifact-guardian`/`reviewer`) recebem contexto mínimo. Skills reutilizadas são lidas pelo path, sem emitir invocações textuais entre skills.

Sem as ferramentas `spawn_agent`/`wait_agent`/`send_message` ou sem um papel obrigatório disponível → grave `blocked` e peça retomada com as ferramentas habilitadas. Nunca simule worker/validator/guardian inline e nunca marque `ready`/`done` sem children reais.

## Preflight real (antes do primeiro dispatch de cada papel)

1. Confirme as ferramentas `spawn_agent`, `wait_agent` e `send_message` presentes no harness.
2. Para cada papel usado (`delegate`, `worker`, `workflow-validator`, `artifact-guardian` e `reviewer` no ship), confirme que o papel está disponível no runtime e que suas permissões correspondem ao uso; não confie somente no nome exibido.
3. Confirme `worker`/`delegate` com tools de escrita (`read, bash, edit, write, grep, find, ls`) e `workflow-validator`/`artifact-guardian` com tools exatamente `read, grep, find, ls` e `extensions: false` (read-only).
4. Tools, path ou frontmatter divergentes indicam shadowing/configuração insegura → `blocked`, nunca despache.

## Modelo e reasoning_effort por papel

Os papéis disponíveis no runtime não pinam modelos; esta skill exige explicitamente `gpt-6.1-sol`/`high` para autoria e guardians e ``gpt-6.1-sol``/`high` para workers e validação.

- **Autoria** (`delegate`) e **guardians** (`artifact-guardian`): herdam o modelo ativo da sessão raiz.
- **Worker**: ``gpt-6.1-sol`` + `reasoning_effort: high.
- **Workflow-validator**: ``gpt-6.1-sol`` + `reasoning_effort: high.
- O pedido explícito do usuário prevalece, mas a rotina deste plugin registra sempre o modelo e o esforço efetivos no checkpoint.

## Entrada e identificação do alvo (a)

1. Leia o relato do usuário no `$my-feature-workflow:incident`. Registrar o incidente em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/incident.md` (ou reusar o fluxo de feature do pacote — spec/plan/validation — quando o repo-alvo usar).
2. Identifique o **serviço/ambiente-alvo**: repo (o do usuário), `AGENTS.md` do projeto-alvo (instruções e convenções locais — **vencem**), worktree/branch, grupo/stream CloudWatch e ambiente (prod/staging). Instruções do repo-alvo têm precedência sobre os defaults desta skill.
3. **Alvo ambíguo** (repo, serviço, componente ou ambiente incerto) → registre as perguntas no `incident.md`, copie ao usuário e retorne `blocked` **sem despachar subagents**. Não invente o alvo.

## Descoberta/CloudWatch (b) — subagent investigador

Após o alvo identificado, despache um subagent investigador via `spawn_agent({ role: "delegate", model: "gpt-6.1-sol", reasoning_effort: "max", fork_context: false, prompt: "...", description: "..." })`. O child herda o cwd da sessão raiz e persiste as evidências no arquivo do incidente.

- **Janela configurável**: default últimas 24h; em pico, 1h antes do primeiro erro.
- **Comandos aws cli concretos** (CloudWatch genérico; fallback documentado abaixo):
  - Erros por grupo/stream: `aws logs filter-log-events --log-group-name <grupo> --filter-pattern ERROR --start-time <ms> --end-time <ms>`
  - Consulta agregada (Logs Insights): `aws logs start-query --log-group-name <grupo> --start-time <ms> --end-time <ms> --query-string "fields @message | filter @message like /ERROR/ | stats count(*) by @message"` → `aws logs get-query-results --query-id <id>`
  - Métricas: `aws cloudwatch get-metric-statistics --namespace <ns> --metric-name <metric> --start-time <ts> --end-time <ts> --period 300 --statistics Sum`
  - Alarmes: `aws cloudwatch describe-alarms --state-value ALARM`
- **Agrupar por mensagem/frequência/impacto** e **classificar** cada erro: regressão (mudança recente de código/versão), configuração (env var/secret/feature flag/IaC), infraestrutura (recurso esgotado, rede, dependência externa), dependência (serviço upstream/terceiro).
- **Persistir a evidência** em arquivo do incidente, ex.: `.features/{incident}/evidence/cloudwatch-*.log`, com saída crua e resumo (grupo/stream, janela, contagens, top erros por mensagem).
- **Fallback documentado para outro observability**: quando o repo-alvo indicar outro stack (Datadog, New Relic, Grafana/Loki, Sentry, etc.) ou instrução local, siga a instrução do repo e registre a fonte no `incident.md`. Instruções do repo-alvo vencem.
- Sem evidência coletada (acesso ausente, comando sem output) → `blocked` com a falha exata; não prossiga por suposição.

## Investigação de causa raiz (c)

Despache outro subagent investigador para cruzar **logs ↔ código ↔ testes ↔ histórico de deploys**:

- Do grupo de erros classificado, correlacione com o código correspondente (read), os testes existentes e o histórico de deploys (`git log`, tags, PRs recentes, mudanças de config) para confirmar o que mudou.
- Registre no `incident.md`: **hipótese** de causa raiz + **confirmação** com evidência (qual trecho de código, qual deploy/PR, qual config mudou e por que isso explica os erros por mensagem/frequência).
- Causa raiz não confirmável → `blocked` com a investigação pendente; nunca propale correção por chute.

## Apoio consultivo do JEV

Quando a triagem ou investigação deixar dúvida semântica, o manager/investigador com ferramentas compatíveis lê [../jev/SKILL.md](../jev/SKILL.md), antes de planejar a correção. Envie trechos sanitizados dos logs, janela/ambiente, mudanças relevantes e hipóteses.

- Use Choice para classificar famílias de erro entre `regression`, `configuration`, `infrastructure`, `dependency` e `unclear`; contagens e correlação de IDs continuam calculadas nas fontes.
- Use Noul por hipótese: há observação que a contradiz? A conclusão afirma mais que logs/código/histórico demonstram?
- Registre o sinal no incidente e investigue as discrepâncias. Classificação não confirma causalidade, não autoriza mudança produtiva ou rollback e não substitui reprodução, monitoramento pós-deploy ou aceite independente.

## Correção: plano enxuto + validation.md (d)

Antes de qualquer correção implementada:

1. **Formulação ANTES de implementar** — obrigatória: o que validar/testar antes de declarar "tudo corrigido".
2. Reuse `plan` lendo `skills/plan/SKILL.md` com `read` (aplica inline; ou delega via `delegate`) para montar um **plano enxuto** de correção para o `plan.md` do incidente.
3. Reuse `validation` lendo `skills/validation/SKILL.md` com `read` para criar o `validation.md` do incidente (`Validation Plan` enxuto, 3–5 itens para fix puntual — ≤ 3–5 itens, formulado ANTES). Sem `validation.md` aprovado pelo `artifact-guardian`, não inicia a implementação.

Reuso por leitura dos `SKILL.md` — nunca emita invocações textuais entre skills. Não duplique as receitas de plan/validation: orquestre-as.

## Implementação via execute (e)

Reuse `execute` lendo `skills/execute/SKILL.md` com `read` (aplica inline):

- **Manager registra** (status/resume point/write set no `plan.md`/`manifest.md`/`validation.md` do incidente), **worker implementa** a correção com evidência prática (arquivos alterados + comandos + resultados), **workflow-validator confere cada item do `validation.md` item a item** com aprovação positiva explícita (`pass`).
- O manager **nunca implementa produto** nem **auto-valida**; toda correção via `worker`; toda aceitação via `workflow-validator`/`artifact-guardian`.
- Falha/evidência pendente → nova tentativa (ceiling/anti-thrash) — nunca marcar `done` com item pendente/fail.

## Deploy via ship-pr-to-deploy (f)

Reuse `ship-pr-to-deploy` lendo `skills/ship-pr-to-deploy/SKILL.md` com `read` (aplica inline) no repo da mudança:

- commit → PR → CR via `reviewer` (independente, comentando no PR) → fix/resolver threads → CI → merge (exatamente o SHA revisado e aprovado) → tag → deploy → release note Discord em `releases`.
- Alcançar estado terminal com evidência: `DEPLOY COMPLETED`, `DEPLOY NOT APPLICABLE` ou `BLOCKED`. Nunca declarar deploy sem evidência.

## Monitoramento pós-deploy e gate "tudo corrigido" (g)

Após o deploy, despache um subagent para **re-consultar o CloudWatch** na janela pós-deploy configurável (ex.: 15–30 min, ou conforme o repo), comparando **antes/depois** (contagem/tendência de erros por mensagem) no `incident.md`.

- **Gate "tudo corrigido"** apenas quando **ambos**: (1) evidência de monitoramento pós-deploy **aprovada pelo `workflow-validator`** (erros zerados/abaixados com evidência conferida) **OU** causa externa provada (não causada pela nossa mudança); e (2) itens do `validation.md` todos `pass`.
- Sem isso → **nova iteração** (com ceiling/anti-thrash, ex.: high 3 iterações) ou **rollback** (reverter o SHA/PR anterior conforme o repo). Nunca declarar concluído sem evidência aprovada.

## Encerramento (h)

1. **Memória**: reuse `memory` lendo `skills/memory/SKILL.md` com `read` — registrar o componente/incidente conforme a convenção `memory/<dominio>/` do **projeto-alvo** (skill/playbook do pacote aplicado ao alvo); criar/atualizar o doc de memória do componente afetado.
2. **Discord opcional**: reuse `discord-webhook-messages` lendo `skills/discord-webhook-messages/SKILL.md` com `read` — resumo em `pull-requests`/`geral`; release note em `releases` já feita pelo ship.
3. **Final Response** com evidências: o que estava errado (mensagens/classificação), causa raiz (com hipótese+confirmação), a correção aplicada (plano, itens do validation aprovados) e as evidências pré/pós-deploy (contagens, tendências, gate aprovado).

## Regras

- Manager **nunca implementa produto** nem **valida o próprio trabalho**; toda correção via `worker`; toda aceitação via `workflow-validator`/`artifact-guardian`.
- Evidência obrigatória — nunca "parece certo": exija arquivos alterados, comandos executados com exit code, resultados observáveis.
- "**tudo corrigido**" exige evidência de monitoramento pós-deploy aprovada + itens do `validation.md` todos `pass` (ver gate (g)).
- Reuso por leitura dos `SKILL.md` (sem invocações textuais entre skills) e sem duplicação das receitas de plan/validation/execute/ship.
- Preflight real antes do primeiro dispatch de cada papel; contexto mínimo; child herda cwd da sessão raiz; sem a extensão → `bloqueado` com instrução de instalação.
- Pedido de modelo específico do usuário deve ser respeitado quando disponível e registrado no checkpoint; a regra padrão permanece `gpt-6.1-sol`/`high` para autoria/guardians e ``gpt-6.1-sol``/`high` para execução/validação.
- Instruções do repo-alvo têm precedência sobre os defaults desta skill (CloudWatch/observability, janelas, rollback, deploy).
- Min config work; menor sobrecarga (doc do incidente + evidência).

## `incident.md` (template/doc do incidente)

`incident.md` em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`:

```markdown
# {Incidente} — Incidente em Produção

Sintoma: {relato do usuário, serviço/ambiente-alvo, janela}
Erros classificados (com evidência CloudWatch):
- {mensagem} | {frequência} | {impacto} | {classificação} | {evidência: .features/{...}/evidence/cloudwatch-*.log}
Causa raiz: {hipótese + confirmação com evidência}
Correção planejada: {plano enxuto via plan; validation.md via validation}
Status: running | done | blocked | ceiling | rollback
Monitoramento pós-deploy: {antes/depois, gate "tudo corrigido"}
```

Ou reuse o fluxo de feature do pacote (spec/plan/validation) quando o repo-alvo usar. Menor sobrecarga.

## Término / stop conditions

- **Resolvido**: gate "tudo corrigido" (g) aprovado + encerramento (h) + Final Response com evidências.
- **Blocked**: decisão de produto/externo ou alvo ambíguo bloqueando avanço seguro; registre o blocker exato, pergunte ao usuário.
- **Ceiling**: sem novo progresso após o budget de iterações (ex.: high 3) → registre `Status: ceiling`, reporte estado e próximo passo.
- **Rollback**: causa não corrigível na iteração atual com evidência segura → reverta o SHA/PR anterior conforme o repo.

## Final Response

Conclua com:

- `Sintoma`: o que o usuário relatou e o serviço/ambiente-alvo.
- `Erros classificados`: mensagens, frequência, impacto e classificação com evidência CloudWatch.
- `Causa raiz`: hipótese + confirmação com evidência.
- `Correção`: plano, itens do `validation.md` aprovados e deploy.
- `Monitoramento pós-deploy`: antes/depois e veredicto do gate "tudo corrigido".
- `Evidências`: arquivos/logs pré/pós-deploy e comandos/exit codes.
