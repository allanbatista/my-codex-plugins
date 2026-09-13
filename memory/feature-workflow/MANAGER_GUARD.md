# Manager Guard

## Responsabilidade

Impedir que modelos simples contornem as fronteiras do workflow por tool call.

## Entidades

Ativação por `$my-feature-workflow:loop|manifest|execute`, allowlist de paths, preflight de agents, contrato de dispatch e validação pendente.

## Relações

Complementa as instruções de `loop` e `execute` com a allowlist de escrita do manager; não se aplica aos children, que recebem write sets próprios.

## Fluxo

Ativar no input manager → permitir escrita somente nos documentos de workflow sob `.features` → bloquear mutação de produto pelo manager → após descoberta, persistir checkpoint antes do dispatch → exigir modelo, effort, `fork_context: false` e cwd corretos → manter worker pendente até aprovação positiva do `workflow-validator` → impedir promoção ou guardian prematuros.

## Fontes no código

- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `test/workflow-manager-guard.test.js`
