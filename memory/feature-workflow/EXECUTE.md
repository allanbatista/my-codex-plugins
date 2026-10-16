# Execute

## Responsabilidade

Concentrar investigação, coordenação e implementação direta ou delegada, com aceite independente por lote.

## Entidades

Plan, modo direct/delegated, produtor, ledger V#, write sets, validator, orçamento e tempos da fase.

## Relações

Compact usa plan para contrato e V#; full usa validation como ledger de prova. Manifest, quando existir, deriva o estado das tasks. O plan responsável guarda integração e aceite final de todo o objetivo.

## Fluxo

Produtor main em mudança compacta elegível ou workers nos demais casos → conferência dos diffs → lote com inputs estáveis → um validator independente com pass por item. Correções reutilizam owners e contam no orçamento da fase, incluindo preparo. E2E/suite final já suficientes são reutilizados somente com código, ambiente, método e cobertura válidos.

## Fontes no código

- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
