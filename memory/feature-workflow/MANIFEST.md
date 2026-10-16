# Manifest

## Responsabilidade

Selecionar perfil, coordenar autoria e manter índice derivado quando a coordenação de múltiplos documentos for necessária.

## Entidades

Perfil, instrução literal, folha/revisão, consulta JEV, índice e orçamento de planejamento.

## Relações

A sessão raiz pode usar plan diretamente; manifest coordena os documentos quando necessário. Compact delega somente plan com contrato e V#. Full coordena spec, soluções necessárias e um autor para o par plan/validation; dependentes só começam após pré-requisitos válidos.

## Fluxo

Descoberta proporcional → seleção do perfil → autor → consulta JEV (ou reviewer independente se inconclusiva/indisponível) → manager grava exclusivamente metadados da revisão aprovada. Correção substantiva retorna ao autor. UX/Arch separados dependem de decisão material, não da presença nominal de frontend/backend.

## Fontes no código

- `plugins/my-feature-workflow/skills/manifest/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/my-feature-workflow/skills/jev/references/artifact-review.md`
