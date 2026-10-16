# Loop — registro legado

## Responsabilidade

A skill loop foi removida. A sessão raiz escolhe diretamente as skills necessárias conforme pedido, estado e evidência, sem controlador obrigatório.

## Entidades

Plan responsável, planos das partes, DAG, evidência integrada, orçamento e registros loop.md legados.

## Relações

Manifest coordena autoria quando necessário; plan pode ser usado diretamente. Execute coordena implementação, integração e aceite final; validation mantém a coleta/auditoria independente conforme a intenção.

## Fluxo

Retomar loop.md existente exige ler objetivo, dependências, pendências, contadores e provas. Preserve o arquivo como histórico e registre no plan responsável apenas o estado necessário à continuação, com referências à origem. Não zere contadores nem invalide evidência só pela retirada da skill.

Novos trabalhos usam plan e o ledger V# do perfil. Done exige objetivo completo comprovado e aceite independente, incluindo o menor E2E aplicável; aprovações das partes não comprovam integração automaticamente.

## Fontes no código

- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/skills/manifest/SKILL.md`
