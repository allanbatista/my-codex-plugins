# Incident

## Responsabilidade

Manager de operação que orquestra o fluxo de incidente em produção na sessão raiz: descoberta (CloudWatch), investigação de causa raiz, plano enxuto de correção, implementação via workers, deploy e monitoramento pós-deploy até o gate "tudo corrigido" — com evidência prática e reproduzível.

## Entidades

`incident.md` (sintoma, erros classificados, causa raiz, correção planejada, status, monitoramento pós-deploy), erros classificados (regressão/configuração/infraestrutura/dependência), hipótese + confirmação de causa raiz, gate "tudo corrigido".

## Relações

Manager raiz que orquestra por leitura dos `SKILL.md` (sem invocações textuais entre skills): `plan` (plano enxuto), `validation` (`validation.md` do incidente), `execute` (correção via worker + workflow-validator), `ship-pr-to-deploy` (deploy após corretor), `memory` (encerramento/memória) e `discord-webhook-messages` (resumo opcional).

## Fluxo

Sintoma/alvo identificado no `incident.md` → descoberta/Classificação de erros via CloudWatch (subagent) → investigação de causa raiz (logs ↔ código ↔ histórico de deploys; hipótese + confirmação) → plano enxuto via `plan` + `validation.md` via `validation` (formulado antes de implementar) → implementação via `execute` (worker corrige, workflow-validator aprova item a item) → deploy via `ship-pr-to-deploy` → monitoramento pós-deploy (re-consulta CloudWatch antes/depois) → gate "tudo corrigido" (monitoramento aprovado + itens `pass`) → encerramento/memória via `memory`. Gerencia ceiling/rollback/blocked conforme evidência.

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
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
