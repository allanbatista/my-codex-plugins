# Loop

## Responsabilidade

Conduzir o objetivo até aceite independente e E2E atual, com planejamento proporcional.

## Entidades

Perfil compact/full, plan, loop completo, DAG, evidência integrada e orçamento agregado.

## Relações

Carrega manifest quando há autoria pendente e execute para implementação. Compact não cria loop/manifest separados. O aceite final pode cobrir o objetivo raiz quando declarar explicitamente todos os critérios e a mesma prova integrada.

## Fluxo

Branch/worktree novos exigem pedido específico ou resposta afirmativa do usuário. Paralelismo usa ambientes existentes autorizados; sem eles, sequência segura no checkout atual ou pergunta antes de criar.

Retome fontes válidas → execute próximos lotes → integre quando necessário → reutilize prova atual de cobertura completa ou execute o E2E afetado → confira objetivo integrado. Plan controla execução; loop deriva subfeatures e consolida rodadas únicas das fases, incluindo autoria/preparo/revisões. Alteração administrativa não reabre resultado.

## Fontes no código

- `plugins/my-feature-workflow/skills/loop/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
