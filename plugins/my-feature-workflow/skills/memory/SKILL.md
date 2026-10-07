---
name: memory
description: Documenta entidades, componentes, contratos e relações do repositório em memory/dominio/ quando solicitado ou incluído no write set de um workflow autorizado. Use como `$my-feature-workflow:memory` para memória técnica do projeto; não para memória pessoal do Codex ou preferências do usuário.
---

# Entity Memory Playbook

## Goal

Keep memory short, navigable, and traceable to current code so the next agent understands entities, components, and relationships without redoing the investigation.

## Workflow

Antes de escrever, leia `AGENTS.md`, confirme root e autorização do write set `memory/<dominio>/`, registre o estado Git e preserve trabalho alheio. Fora desse escopo, retorne somente o delta proposto. Esta skill não atualiza memória pessoal do Codex, `~/.codex/memories`, preferências ou `.memory/`.

1. **Locate repo memory.**
   - Use `memory/<dominio>/` if it exists or the repo already uses `memory/`.
   - `.memory/` is only for persistent repo-wide rules, not component maps.
   - Else create `memory/<dominio>/` with a short kebab-case name.

2. **Map source of truth before writing.**
   - Read models/types/schemas, services, controllers/routes, jobs/consumers, UI, docs.
   - Código atual é a fonte para comportamento existente. Decisões aprovadas ainda não implementadas ficam como `Planned`, nunca como comportamento observado.
   - Don't turn grep into documentation: group by domain responsibility.

3. **Define components by responsibility.**
   - One file per domain component: e.g. `MONITOR.md`, `ALERT.md`, `INCIDENT.md`.
   - `README.md` is the index, domain summary, and relationship diagram.
   - No file per button, card, or small helper; group visual details in `API_AND_UI.md` when sensible.

4. **Use a fixed structure in each file.**
   - `# Name`
   - `## Responsibility`
   - `## Entities`
   - `## Relations`
   - `## Flow`
   - `## Code sources`

5. **Update relationships with the change.**
   - Creating/changing/removing an entity, contract file, route, service, job, table/collection, domain UI component, or queue → update the matching memory file.
   - Change connecting two components → update both or the transversal file (`DATA_MODEL.md`, `API_AND_UI.md`, `QUEUES_AND_CONSUMERS.md`).
   - New component → add a file and link it in `README.md`.

6. **Keep it short and verifiable.**
   - Siga o idioma do `AGENTS.md` do projeto; sem regra, use pt-BR. Preserve identificadores do código. Não persista segredos, tokens, URIs sensíveis, dados pessoais ou logs sensíveis.
   - Cite real paths in `Code sources`.
   - Remove placeholders, template typos, speculation.
   - Prefer simple Mermaid for core relationships.

## Apoio consultivo do JEV

Quando uma descrição ou relação de domínio deixar dúvida semântica, leia [../jev/SKILL.md](../jev/SKILL.md) antes de concluir a memória. Envie a afirmação candidata e os trechos atuais de modelos, serviços, contratos ou fluxos que a sustentariam; use Noul por afirmação: as fontes demonstram essa responsabilidade/relação? Há contradição com o código atual?

Confirme lacunas nas fontes e remova especulação. Verifique paths diretamente; JEV não comprova comportamento produtivo nem supera o código como fonte da verdade. Registre o sinal no retorno da tarefa, sem transformar probabilidades em fatos duráveis ou ampliar a memória autorizada.

## Minimal validation

Run focused checks before finishing:

```bash
rtk rg -n "TODO|FIXME|placeholder|path/to|single responsability|Componenets|\{uma" memory/<dominio>
rtk rg -n "[ \t]+$" memory/<dominio>
```

Verifique todos os paths citados e se sustentam as afirmações. Os checks negativos de `rg` devem retornar sem correspondências (exit 1). Para mudança documental, confira conteúdo final e `rtk git diff --check -- memory/<dominio>`; testes de produto e E2E não se aplicam.

## Expected result

- `memory/<dominio>/README.md` explains the domain and lists components.
- Each relevant component has its own `.md`.
- Changed relationships are reflected in the README or a transversal file.
- Memory points to current code, not loose conversation conclusions.
