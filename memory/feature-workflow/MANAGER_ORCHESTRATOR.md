# Manager Orchestrator — incorporado a Execute

## Responsabilidade

A skill manager-orchestrator foi removida; investigação e coordenação pertencem a execute, sem controlador intermediário.

## Entidades

Plan existente, modo direct/delegated, owners, write sets, provas, orçamento e ponto de retomada.

## Relações

Execute investiga a lacuna, encaminha somente a autoria necessária e implementa após autorização e plano apto. Plan produz também o roteiro no perfil full. Validator concede aceite independente.

## Fluxo

Retome as mesmas fontes e contadores. Tarefas compactas elegíveis podem ser implementadas por main; as demais usam workers. Troca de modo não amplia escopo, não permite editores concorrentes e não autoriza autoaceite. E2E e revisão independente continuam obrigatórios quando aplicáveis.

## Fontes no código

- `plugins/my-feature-workflow/skills/execute/SKILL.md`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
