# My Codex Plugins

Este repositório reúne dois plugins para o Codex. O `my-feature-workflow` também funciona no Claude Code e oferece rotinas chamadas *skills* para planejar mudanças de software, implementá-las e verificar o resultado pelo fluxo que o usuário percorre. O `rtk-hook` é uma integração opcional com o RTK, ferramenta que filtra a saída de comandos Bash para reduzir o volume de texto enviado ao agente.

## Instalar no Codex

Você precisa de Git e de uma versão do Codex CLI que ofereça o comando `codex plugin`. [Guia de instalação do Codex CLI](https://developers.openai.com/codex/cli/).

Clone o repositório, registre a pasta como marketplace local e instale o plugin de workflow. Se já tiver uma cópia, execute os três comandos `codex` na raiz dela.

```bash
git clone https://github.com/allanbatista/my-codex-plugins.git
cd my-codex-plugins
codex plugin marketplace add .
codex plugin add my-feature-workflow@my-codex-plugins
codex plugin list --marketplace my-codex-plugins
```

A listagem deve mostrar `installed, enabled` na linha de `my-feature-workflow`. Mantenha a pasta clonada no caminho registrado. Para começar a usar as skills, abra uma nova sessão com `codex` no diretório do projeto em que quer trabalhar.

## Usar o workflow

No chat do Codex, descreva o resultado desejado em linguagem natural ou escolha uma skill com `$my-feature-workflow:<skill> <pedido>`.

| Objetivo | Mensagem para enviar no Codex |
| --- | --- |
| Planejar uma mudança | `$my-feature-workflow:plan Planeje a exportação dos pedidos filtrados em CSV e defina como verificar o arquivo gerado.` |
| Implementar o plano | `$my-feature-workflow:execute Implemente a exportação descrita no plano e confira o CSV baixado pela tela de pedidos.` |
| Validar uma entrega | `$my-feature-workflow:validation Verifique se o CSV baixado contém apenas os pedidos do período selecionado.` |
| Organizar instruções de um projeto | `$my-feature-workflow:organize-agents Deixe o AGENTS.md enxuto e separe detalhes em .agents/guides/ e skills locais.` |
| Registrar uma reunião | `$my-feature-workflow:meeting-minutes Redija a ata com estas notas. A equipe aprovou o piloto e Ana ficou de enviar os convites.` |

O planejamento de uma funcionalidade fica em `.features/` no projeto em que você está trabalhando. Para mudanças localizadas, `plan.md` reúne tarefas e critérios de validação. No planejamento completo, o roteiro de testes fica em `validation.md`. Há também skills para especificação, UX, arquitetura, investigação de incidentes e entrega de PR até o deploy. [Catálogo de skills](plugins/my-feature-workflow/skills/).

## Instalar no Claude Code

Com o Claude Code instalado, registre a cópia clonada como marketplace local e instale o plugin de workflow a partir da raiz do repositório.

```bash
claude plugin marketplace add .
claude plugin install my-feature-workflow@my-codex-plugins
```

As skills são as mesmas do Codex. No Claude Code, a invocação explícita usa `/` no lugar de `$`, por exemplo `/my-feature-workflow:plan Planeje a exportação dos pedidos filtrados em CSV.`. O agente também pode escolher a skill pela descrição do pedido. A correspondência entre as ferramentas de delegação de cada runtime fica em [RUNTIME.md](plugins/my-feature-workflow/references/RUNTIME.md). Por enquanto, o `rtk-hook` é exclusivo do Codex.

Após editar uma skill, rode `bash scripts/update-plugin-cache.sh`, que atualiza o Codex e o Claude Code, e inicie uma nova sessão. Sem mudar `version` no manifesto, `claude plugin update` mantém o cache anterior. Para testar sem instalar, use `claude --plugin-dir plugins/my-feature-workflow`.

As revisões que consultam o JEV via OpenRouter usam Python 3 e a variável de ambiente `OPENROUTER_API_KEY`. [Configuração do JEV](plugins/my-feature-workflow/skills/jev/SKILL.md).

## Hook de RTK

O Codex CLI 0.174.0 instala o pacote `rtk-hook` e lista zero hooks com a configuração versionada. Para ativar a integração na sua máquina, são necessários dois ajustes.

1. Disponibilize `rtk` no `PATH` e o script executável `rtk-pre-tool-use.py`, responsável por prefixar os comandos com `rtk`. Esse script é externo ao repositório. A configuração aponta para `/home/allanbatista/.codex/hooks/rtk-pre-tool-use.py`. [Instalação do RTK](https://github.com/rtk-ai/rtk/blob/develop/INSTALL.md).
2. Em `plugins/rtk-hook/hooks.json`, use o matcher `Bash` para `PreToolUse`. Dentro desse grupo, declare uma lista `hooks` com um item de tipo `command` e aponte seu campo `command` para o caminho do script local. [Configuração do plugin](plugins/rtk-hook/hooks.json) · [Formato de hooks do Codex](https://developers.openai.com/codex/hooks/).

Depois de preparar o hook na cópia registrada, instale o plugin. Em uma nova sessão do Codex, abra `/hooks` para revisar e habilitar o hook.

```bash
codex plugin add rtk-hook@my-codex-plugins
```

## Atualizar após editar um plugin

Na raiz do repositório, execute o script com Bash e Python 3.9 ou superior em Linux ou macOS. Sem argumentos, ele atualiza `my-feature-workflow`. Para atualizar o hook, passe `rtk-hook` como argumento.

```bash
bash scripts/update-plugin-cache.sh
```

O script altera a versão em `.codex-plugin/plugin.json` e, para plugins listados em `.claude-plugin/marketplace.json`, também em `.claude-plugin/plugin.json`. Em seguida, reinstala o plugin no Codex e no Claude Code e compara os arquivos de cada cache com os da origem. Ele exige os CLIs `codex` e `claude` no `PATH`; para plugins ausentes do catálogo do Claude Code, como `rtk-hook`, só o Codex é atualizado. Após as mensagens `Atualização comprovada (Codex)` e `Atualização comprovada (Claude Code)`, inicie uma nova sessão do CLI ou reinicie o aplicativo desktop.

## Usar as skills no Pi

O `package.json` também expõe as skills de `my-feature-workflow` como pacote local do Pi. Com o CLI do Pi instalado, registre a cópia clonada a partir da raiz do repositório.

```bash
pi install "$PWD"
```

Em uma sessão do Pi, peça `/skill:meeting-minutes Gere uma ata a partir do arquivo reuniao.md` se a transcrição estiver nesse arquivo. O comando `/reload` carrega as skills após alterações em uma sessão aberta. [Pacotes locais do Pi](https://docs.pi.dev/latest/packages) · [Uso de skills no Pi](https://docs.pi.dev/latest/skills).
