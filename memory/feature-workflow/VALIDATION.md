# Validation

## Responsabilidade

Planejar, executar ou auditar validações no ledger do perfil, sem duplicar prova ou aprovação.

## Entidades

V#, método executável, resultado final, inputs da evidência, aceite por lote e invalidação por impacto.

## Relações

Compact guarda roteiro/progresso no plan; full em validation.md. A revisão documental JEV do plano compacto também cobre seu roteiro; no full, o autor de plan também produz validation.md e a consulta cobre o par. O aceite da execução permanece independente. Produto rejeitado retorna a execute dentro da autorização.

## Fluxo

Resolva author-review/evidence-audit/execute → use roteiro aprovado atual → worker coleta somente prova faltante; evidência válida do modo direct de execute também é reutilizada → validator confere lote read-only, item a item. Nova mudança invalida o alcance dependente; prova e aceite suficientes de execute não exigem outro ciclo. Sem plan em standalone, este ledger controla orçamento/retomada.

## Fontes no código

- `plugins/my-feature-workflow/skills/validation/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/my-feature-workflow/skills/jev/references/artifact-review.md`
