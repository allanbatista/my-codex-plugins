# Manager Orchestrator

## Responsabilidade

Definir a coordenação genérica de mudanças por manager, workers e validação independente.

## Entidades

Manager raiz, `spawn_agent`, `wait_agent`, worker, `workflow-validator`, checkpoint, write set e evidência.

## Relações

Complementa `loop` e `execute` em execuções que não exigem o pipeline completo de autoria.

## Fluxo

Investigar → registrar objetivo e write sets → delegar worker → aguardar → reler diff/evidência → delegar `workflow-validator` → corrigir via worker ou fechar com aprovação positiva.

## Fontes no código

- `plugins/my-feature-workflow/skills/manager-orchestrator/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`

