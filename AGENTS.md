# Repository Guidelines

## Project Structure & Module Organization

Este repositório guarda plugins e skills locais para Codex. Cada plugin deve ser tratado como uma unidade isolada em `plugins/{plugin-name}/`.

- `plugins/my-feature-workflow/.codex-plugin/plugin.json`: manifesto do plugin, versão, metadados e caminho das skills.
- `plugins/my-feature-workflow/skills/{skill-name}/SKILL.md`: instruções principais de cada skill.
- `plugins/my-feature-workflow/skills/{skill-name}/agents/openai.yaml`: metadados de interface para o agente.
- `plugins/.memory/RULES_AND_DEFINITION.md`: regras duráveis específicas deste conjunto de plugins.

Não misture arquivos de uma skill com outra. Se criar uma nova skill, use um diretório próprio em `skills/{skill-name}/`.

## Build, Test, and Development Commands

Não há `package.json`, `Makefile` ou runner de testes neste diretório. Valide com comandos simples:

```bash
rtk rg --files --hidden
rtk proxy python -m json.tool plugins/my-feature-workflow/.codex-plugin/plugin.json
rtk rg "name:|description:" plugins/my-feature-workflow/skills
```

Use `rtk rg` para navegação e busca. Use `rtk proxy <cmd>` quando precisar executar comandos POSIX sem filtragem.

## Coding Style & Naming Conventions

Escreva documentação e instruções em pt-BR. Use en-US apenas para chaves técnicas, nomes de arquivos, identificadores e campos exigidos por manifestos.

Use Markdown conciso em `SKILL.md`, com frontmatter YAML contendo pelo menos `name` e `description`. Nomeie skills e diretórios em kebab-case ASCII, por exemplo `feature-review`.

Mantenha JSON formatado com dois espaços e preserve os nomes esperados pelo Codex, como `.codex-plugin/plugin.json`, `skills` e `interface`.

## Testing Guidelines

Não há cobertura automatizada configurada. Para mudanças em skills, a validação mínima é:

- JSON do manifesto parseia sem erro.
- Frontmatter das skills contém `name` e `description`.
- Caminhos citados no manifesto existem.
- Instruções novas são acionáveis sem depender de contexto externo oculto.

## Commit & Pull Request Guidelines

Este diretório não possui histórico Git local. Quando estiver dentro de um worktree versionado, use commits curtos e imperativos, por exemplo `Add feature workflow skill`.

PRs devem listar skills ou manifestos alterados, o motivo da mudança e a evidência de validação executada. Inclua screenshots apenas quando houver mudança visual em interface exposta por app ou marketplace.

## Agent-Specific Instructions

Antes de editar, leia este arquivo e preserve o menor diff seguro. Não gere scaffolding futuro sem necessidade. Se uma regra durável mudar, atualize `plugins/.memory/RULES_AND_DEFINITION.md`.
