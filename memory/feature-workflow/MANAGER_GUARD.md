# Manager Guard

## Responsabilidade

Preservar fronteiras de escrita e aceite com estado proporcional ao workflow.

## Entidades

Manager, fontes de estado, metadados administrativos, write set e veredito independente.

## Relações

O principal coordena; delegate escreve conteúdo de autoria; main em direct elegível ou worker em delegated altera produto; validator/reviewer documental permanecem read-only; a revisão documental de rotina usa uma requisição JEV. As fronteiras são contratos verificados pelo diff.

## Fluxo

Selecione perfil/fontes → persista delta por lote → delegue com parâmetros do runtime → confira revisão e prova → registre metadados de aprovação. A escrita administrativa não autoriza edição substantiva de autoria. Execução direct exige write set registrado; em nenhum modo o produtor aprova a própria implementação. Índices e leituras não invalidam evidência por si.

## Fontes no código

- `plugins/my-feature-workflow/skills/jev/references/artifact-review.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
