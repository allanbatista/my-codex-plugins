# Adaptação do workflow para Codex

Este arquivo define o contrato do runtime de colaboração do plugin Codex.

## Entrada e isolamento

- A entrada do usuário é `$my-feature-workflow:<skill>`; texto produzido pelo agente não invoca outra skill.
- `loop`, `manifest` e `execute` permanecem na sessão raiz como managers.
- Skills folha, workers, validadores e guardians recebem somente o contexto mínimo da tarefa com `fork_turns: "none"`.
- A fonte da verdade é o artefato persistido (`loop.md`, `manifest.md`, `spec.md`, `ux.md`, `arch.md`, `plan.md` ou `validation.md`), não o histórico da sessão.

## Delegação Codex

Use as ferramentas de colaboração do Codex:

```text
spawn_agent({
  task_name: "worker_task_a01",
  message: "papel, contexto mínimo, paths, write set, DoD e evidência exigida",
  model: "gpt-6.1-sol",
  reasoning_effort: "high",
  fork_turns: "none"
})
```

- Os nomes dos exemplos são ilustrativos: derive task_name de feature, artefato/item, papel, tentativa e run/iteração; confira que não existe no registro antes do spawn. Continue um owner existente via followup_task. Use somente minúsculas, dígitos e `_`; exemplos: `delegate_task_a01`, `validator_task_a01`, `guardian_task_a01`.
- Para lotes independentes, faça todos os `spawn_agent` antes de aguardar qualquer resultado, respeitando a capacidade disponível.
- `task_name` identifica o child; `message` declara seu papel, limites e contexto. `role`, `prompt`, `description`, `max_turns` e `fork_context` não são argumentos desta API. Registre orçamento e checkpoints em `message` e nos artefatos; não prometa um limite de turnos imposto pelo runtime.
- Aguarde atualizações com `wait_agent({ timeout_ms })`; identifique o child pelo remetente. Ausência de texto não é sucesso: reconstrua pelo artefato, diff e evidência.
- Para uma correção ou continuação do mesmo child, use `followup_task` com o identificador retornado; para redirecionar um child em execução, use `send_message`.
- Não duplique o mesmo par `papel + task` na tentativa atual.
- O manager grava checkpoint antes de cada dispatch e relê o artefato depois dele.

## Papéis e modelos

| Papel | Permissões | Modelo | Esforço |
|---|---|---|---|
| `delegate` | autoria de documentos de workflow | `gpt-6.1-sol` | `high` |
| `artifact-guardian` | read-only | `gpt-6.1-sol` | `high` |
| `worker` | implementação e checks focados | `gpt-6.1-sol` | `high` |
| `workflow-validator` | read-only, aceite independente | `gpt-6.1-sol` | `high` |

O pedido explícito do usuário prevalece quando escolher outro modelo. Ainda assim, as skills deste plugin devem registrar o par efetivo e nunca promover resultado sem evidência observável.

Os papéis são responsabilidades declaradas em `message`, não perfis de permissões selecionáveis por `spawn_agent`. Instrua guardians e validadores a não escrever nem executar mutações e confira o diff; não invente allowlists ou isolamento impostos pela ferramenta. Registre o modelo/esforço solicitado e qualquer confirmação fornecida pelo runtime; autorrelato do child não comprova o modelo efetivo. Modelo exigido indisponível deve ser registrado como bloqueio, sem substituição silenciosa.

## Resultado e fail-closed

Children retornam, quando solicitados, um `DELEGATION_RESULT` com `status`, `artifact`, `guardian`, `questions`, `resume`, `blockers` e `evidence`. O envelope é apenas transporte: o manager confirma o estado no arquivo.

- `ready` exige gates preenchidos, nenhuma decisão material pendente e guardian aprovado.
- `done` exige evidência prática e aceite independente positivo.
- `blocked`, `fail`, silêncio, status desconhecido ou divergência entre índice e artefato nunca promovem o workflow.
- Guardians e validadores não editam arquivos nem executam correções; somente workers alteram produto.

## Limites do runtime

- Sem as ferramentas de colaboração, registre `blocked` no artefato e peça retomada com o runtime habilitado; nunca simule independência inline.
- Managers podem editar somente documentos de workflow autorizados pela skill. Produto, testes, configs e migrations pertencem ao write set do worker.
- Worktrees paralelos devem usar isolamento real e write sets disjuntos; guardians e validadores permanecem no checkout de leitura.
