# Feature Workflow

## Responsabilidade

Mapear as skills Codex de autoria, execução, validação, incidentes, memória, entrega, comunicação e worktrees, mantendo os relacionamentos entre os componentes verificáveis.

## Componentes

- [LOOP.md](./LOOP.md): retirada da skill e retomada de registros legados.
- [MANIFEST.md](./MANIFEST.md): manager de autoria.
- [SPEC.md](./SPEC.md): contrato, discovery e clarificações.
- [UX.md](./UX.md): solução de usabilidade.
- [ARCH.md](./ARCH.md): solução técnica.
- [PLAN.md](./PLAN.md): contrato compacto ou plano completo, execução e orçamento.
- [VALIDATION.md](./VALIDATION.md): plano e progresso de validação.
- [EXECUTE.md](./EXECUTE.md): coordenação de implementação e aceite.
- [INCIDENT.md](./INCIDENT.md): incidente em produção.
- [MANAGER_ORCHESTRATOR.md](./MANAGER_ORCHESTRATOR.md): migração da coordenação para execute.
- [SUBAGENTS.md](./SUBAGENTS.md): papéis e fronteiras de colaboração.
- [MANAGER_GUARD.md](./MANAGER_GUARD.md): gates do manager.
- [MEMORY.md](./MEMORY.md): playbook de memória técnica.
- [SHIP_PR_TO_DEPLOY.md](./SHIP_PR_TO_DEPLOY.md): entrega até deploy.
- [DISCORD.md](./DISCORD.md): mensagens e threads Discord.
- [WEBSEARCH.md](./WEBSEARCH.md): busca web fundamentada.
- [WORKTREE.md](./WORKTREE.md): isolamento de worktrees, SQLite e portas.

## Relações

O agente seleciona a próxima skill sem controlador obrigatório; execute incorpora investigação e coordenação. No full, plan e roteiro validation compartilham autoria/revisão. Compact usa plan.md e instrução literal; full usa documentos especializados apenas quando necessários. Índices derivam estado das fontes. O runtime centraliza modelos, ambiente, orçamento e critérios de reutilização de evidência.

```mermaid
flowchart LR
  User --> Agent[Agente escolhe a etapa]
  Agent --> Incident
  Agent --> Plan
  Agent --> Validation
  Agent --> Ship
  Incident --> Plan
  Incident --> Validation
  Incident --> Execute
  Incident --> Ship
  Agent --> Manifest
  Manifest --> Profile{Perfil}
  Manifest --> JEV[Revisão documental JEV]
  JEV -->|inconclusivo ou indisponível| DocReviewer[Reviewer independente]
  Profile -->|compact| Plan
  Profile -->|full| Spec
  Spec --> Solutions[Soluções aplicáveis]
  Solutions --> Plan
  Plan -->|full: autoria conjunta| Validation
  Agent --> Execute
  Plan --> Execute
  Validation --> Execute
  Execute --> Mode{Modo}
  Mode -->|direct| Main[Agente principal]
  Mode -->|delegated| Worker
  Execute --> Validator
  Ship --> Reviewer
  Ship --> Discord
  Execute -->|operação autorizada| Worktree
  Memory --> MemoryDir[(memory/<dominio>/)]
```

## Fontes no código

- `plugins/my-feature-workflow/skills/`
- `plugins/my-feature-workflow/references/CODEX_ADAPTATION.md`
- `plugins/my-feature-workflow/.codex-plugin/plugin.json`
- `plugins/.memory/RULES_AND_DEFINITION.md`

