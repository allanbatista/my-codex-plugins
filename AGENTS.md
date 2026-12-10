# Repository Guidelines

## Project Structure & Module Organization

Este repositório guarda plugins e skills locais para Codex e Claude Code. Cada plugin deve ser tratado como uma unidade isolada em `plugins/{plugin-name}/`.

- `plugins/my-feature-workflow/.codex-plugin/plugin.json`: manifesto do plugin, versão, metadados e caminho das skills.
- `plugins/my-feature-workflow/.claude-plugin/plugin.json` e `.claude-plugin/marketplace.json`: manifesto do plugin e marketplace para o Claude Code. Mantenha `description` alinhada ao manifesto do Codex.
- `plugins/my-feature-workflow/references/RUNTIME.md`: contrato de runtime e equivalência das ferramentas entre Codex e Claude Code. Nas skills, descreva operações genéricas e mantenha nomes de ferramentas só nessa tabela.
- `plugins/my-feature-workflow/skills/{skill-name}/SKILL.md`: instruções principais de cada skill.
- `plugins/my-feature-workflow/skills/{skill-name}/agents/openai.yaml`: metadados de interface para o agente.

Não misture arquivos de uma skill com outra. Se criar uma nova skill, use um diretório próprio em `skills/{skill-name}/`.

## Build, Test, and Development Commands

Não há `package.json`, `Makefile` ou runner de testes neste diretório. Valide com comandos simples:

```bash
rtk rg --files --hidden
rtk proxy python -m json.tool plugins/my-feature-workflow/.codex-plugin/plugin.json
claude plugin validate .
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

Quando a mudança alterar o comportamento esperado do agente, exercite o caso de uso em uma sessão nova com as instruções atualizadas. Confira as ações executadas e o veredito. Para regras de aceite E2E, inclua um caso em que uma camada interna funciona e o uso solicitado falha, como uma API funcional com o botão da tela quebrado. A sessão deve exercitar a entrada solicitada, observar a falha e manter a entrega sem aceite.

Para mudanças na publicação de evidências, rode `python3 scripts/test_pr_evidence.py` com o Codex CLI autenticado. A regressão abre um draft em um servidor local e confere, em outra sessão, o que o revisor consegue inspecionar nesse draft e em outro com prova apenas local.

Ao mudar o critério para atualização de ambientes existentes, exercite também um E2E verde em ambiente recém-preparado com um procedimento de atualização que falha no estado anterior suportado. A sessão deve observar o efeito para o consumidor e registrar `fail` para a atualização. No caso positivo, confirme `pass` depois de observar o procedimento correto, a primeira utilização e a preservação dos dados. Só a prova do ambiente recém-preparado deixa a atualização `blocked`.

## Commit & Pull Request Guidelines

Este diretório não possui histórico Git local. Quando estiver dentro de um worktree versionado, use commits curtos e imperativos, por exemplo `Add feature workflow skill`.

PRs devem listar skills ou manifestos alterados, o motivo da mudança e a evidência de validação executada. Inclua screenshots apenas quando houver mudança visual em interface exposta por app ou marketplace.

## Agent-Specific Instructions

Antes de editar, leia este arquivo e siga o critério de simplicidade de `.codex/AGENTS.md`. Não gere scaffolding futuro sem necessidade.
