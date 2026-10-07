---
name: discord-webhook-messages
description: Publica mensagens terminais e anexos via bot em threads por tarefa, com identidade hierárquica e menções restritas. Use como `$my-feature-workflow:discord-webhook-messages` para a publicação terminal autorizada ou gestão explicitamente solicitada de mensagens existentes.
---

# Mensagens terminais no Discord

Somente o agente principal executa `scripts/discord_message.py`; subagents reportam seus resultados ao principal. Use o bot REST com `DISCORD_APP_MY_MY_DEV_BOT_TOKEN_BOT` no ambiente. Não use webhook nem exiba credenciais. Resolva o script a partir do diretório desta skill, nunca do repositório do produto.

## Publicação

Envie exatamente uma mensagem por tarefa, somente ao concluir ou ficar definitivamente bloqueada. Não publique plano, progresso, mudança de etapa, pergunta ou pausa. Perguntas ficam na conversa atual; não use `ask` para solicitá-las no Discord. Uma skill auxiliar não publica novamente quando a rotina principal já fez o envio terminal.

| Canal | ID | Uso terminal |
| --- | --- | --- |
| `working` | `1529460052958908537` | Conclusão ou bloqueio sem PR |
| `pull-requests` | `1529517597064691712` | Conclusão ou bloqueio com PR ainda não incorporado |
| `releases` | `1529459842937393213` | Terminal após merge confirmado em main/master |
| `geral` | `1529425753756799119` | Mensagem explicitamente solicitada sem tarefa |

Após merge confirmado, bloqueio de tag/deploy/validação usa releases com `### ⛔ Bloqueado`, sem anunciar release concluída. Mencione somente o usuário principal; `--mention-everyone` é para nova release concluída. A tag deve existir antes da release note; sua ausência não impede comunicar o próprio bloqueio. Informe resultado concreto e necessidade exata também na conversa.

## Thread e identidade

Todo `send`/`edit` informa `--name "Sessão pai > Subsessão"`; o script antepõe `Codex`. O nome identifica a cadeia visual, sem transferir responsabilidade de publicação ao subagent.

Use `--thread-name` único por tarefa. O estado é reutilizado por sessão, canal e agente; o nome da thread não altera essa chave. Quando uma sessão tiver tarefas distintas, forneça `--session-id` estável e exclusivo por tarefa para evitar reutilizar outra thread. Em retomada, reuse a mesma chave e confirme o ID retornado.

```bash
DISCORD_SCRIPT="<diretório absoluto desta skill>/scripts/discord_message.py"
python3 "$DISCORD_SCRIPT" send \
  --agent Codex --name "Revisão das skills" --channel working \
  --session-id "<identificador exclusivo da tarefa>" \
  --thread-name "Revisão das skills — <identificador único>" \
  --content $'### ✅ Concluído\nResultado verificado.\n\n**Validação:** comandos e evidências observadas.'
```

Separe título e corpo com quebra de linha. Para bloqueio use `### ⛔ Bloqueado`, motivo e necessidade. Não repita tarefa/branch/contexto no corpo. O script normaliza `\n` literal recebido no CLI; `\\n` preserva a sequência literal. Repita `--file` para anexar arquivos autorizados sem segredos.

## Releases

Antes de publicar, confirme merge em `main`/`master` e tag de versão remota no SHA incorporado. Respeite a convenção do repositório; sem convenção, inicie `v1.0.0` e incremente PATCH por merge. Reuse tag no mesmo SHA; nunca mova, sobrescreva ou force. Compare o ref remoto resolvido da tag anotada, não seu objeto.

Passe título editorial amigável tanto em `--name` quanto em `--thread-name`, sem branch, diretório, PR, hash ou nome interno. Abra o conteúdo com mudança e impacto para usuários; detalhes técnicos ficam ao final. Inclua somente categorias com conteúdo:

```markdown
### 🚀 {título editorial}
{mudança e benefício comprovados}

### ✨ Novidades
- {nova capacidade}

### 📈 Melhorias
- {experiência melhorada}

### 🐛 Correções
- {problema corrigido e efeito percebido}

### 🔧 Detalhes técnicos
- **Versão:** `{tag}`
- **Merge:** {PR/commit confirmado em main/master}
- **Validação:** {CI, deploy e smoke reais ou justificativa de não aplicabilidade}
```

Toda nova release usa `--mention-everyone`. Anexe imagens existentes e autorizadas com `--file`; sem imagem, registre evidência textual. Não declare eficácia produtiva a partir de checks locais.

## Menções

Problema que realmente interrompe a tarefa usa `--mention-user-id 321460958998560768` (`cafeina_infinita`). Falha transitória recuperada não recebe menção. Não insira menções livres no Markdown: o script restringe `allowed_mentions` aos parâmetros; sem opções, nenhuma menção é interpretada.

## Consulta e gestão

`get` inspeciona a mensagem terminal. `edit` e `delete` somente quando solicitados ou necessários dentro da autorização da tarefa; exclusão exige autorização explícita. Use o ID real e a chave de sessão/canal correspondente; `--thread-id` só quando o usuário indicar uma thread e sua pertença ao canal for conferida.

```bash
python3 "$DISCORD_SCRIPT" get MESSAGE_ID --channel working --session-id TASK_ID
python3 "$DISCORD_SCRIPT" edit MESSAGE_ID --channel working --session-id TASK_ID \
  --agent Codex --name "Sessão pai" --content $'### ✅ Concluído\nConteúdo corrigido.'
# Apenas com exclusão autorizada:
python3 "$DISCORD_SCRIPT" delete MESSAGE_ID --channel working --session-id TASK_ID --yes
```

Se um envio terminar com timeout/resultado incerto, confira thread e mensagem existentes antes de repetir; ausência de resposta não prova ausência de publicação. Registre o ID, canal, thread e link efetivos, sem duplicar o envio terminal.

## Apoio consultivo do JEV

Uma dúvida semântica concreta no texto pode usar [../jev/SKILL.md](../jev/SKILL.md) dentro da autorização de processamento externo. O sinal não confirma merge, tag, deploy, smoke, canal ou envio. Não crie gate obrigatório nem publique análise adicional.
