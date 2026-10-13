# Incident

## Responsabilidade

Manager de operação que orquestra o fluxo de incidente em produção na sessão raiz: descoberta (CloudWatch), investigação de causa raiz, plano enxuto de correção, implementação via workers, deploy e monitoramento pós-deploy até o gate "tudo corrigido" — com evidência prática e reproduzível.

## Entidades

`incident.md` (sintoma, erros classificados, causa raiz, correção planejada, status, monitoramento pós-deploy), erros classificados (regressão/configuração/infraestrutura/dependência), hipótese + confirmação de causa raiz, gate "tudo corrigido".

## Relações

Coordena investigação, planejamento proporcional, execute e entrega quando autorizada. Compact usa plan com V#; full mantém fontes especializadas aplicáveis. Incident.md registra diagnóstico/monitoramento operacional; estado das tasks fica no plan.

## Fluxo

Identificar alvo/escopo → investigador coleta e confirma causa → plano/roteiro proporcional aprovado → workers corrigem/coletam → validator confere lote → entrega autorizada → monitoramento com prova do resultado. Preparação e revisões contam no orçamento da fase, inclusive causas diferentes; limite consumido impede nova rodada, mas a última permitida pode concluir. Rollback continua exigindo autorização.

## Fontes no código

- `plugins/my-feature-workflow/skills/incident/SKILL.md`
- `plugins/my-feature-workflow/skills/loop/SKILL.md`
- `plugins/my-feature-workflow/skills/plan/SKILL.md`
- `plugins/my-feature-workflow/skills/validation/SKILL.md`
- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/skills/ship-pr-to-deploy/SKILL.md`
- `plugins/my-feature-workflow/skills/memory/SKILL.md`
- `plugins/my-feature-workflow/skills/discord-webhook-messages/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
