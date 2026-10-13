# Manager Guard

## Responsabilidade

Preservar fronteiras de escrita e aceite com estado proporcional ao workflow.

## Entidades

Manager, fontes de estado, metadados administrativos, write set e veredito independente.

## Relações

O manager coordena; delegate escreve conteúdo de autoria; worker altera produto; validator/guardian permanecem read-only. As fronteiras são contratos verificados pelo diff.

## Fluxo

Selecione perfil/fontes → persista delta por lote → delegue com parâmetros do runtime → confira revisão e prova → registre metadados de aprovação. A exceção administrativa não autoriza edição substantiva nem aprovação sem veredito. Índices e leituras não invalidam evidência por si.

## Fontes no código

- `plugins/my-feature-workflow/skills/loop/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
