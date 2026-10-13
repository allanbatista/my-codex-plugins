# Manager Orchestrator

## Responsabilidade

Coordenar mudanças com workers e aceite independente fora do loop completo.

## Entidades

Fontes de estado, perfil, tasks/lotes, write sets, owners, evidência, orçamento e duração.

## Relações

Reusa políticas comuns de execução/validação de CODEX_ADAPTATION. Não implementa produto nem aceita seu próprio trabalho.

## Fluxo

Investigar → registrar plano proporcional → workers independentes → um validator por lote concluído → corrigir somente o alcance rejeitado ou fechar com E2E atual. Preparo e revisões contam no orçamento; owners e provas válidas são reutilizados.

## Fontes no código

- `plugins/my-feature-workflow/skills/manager-orchestrator/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
