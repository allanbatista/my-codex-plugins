# Adaptação do workflow para Codex

Este arquivo define o contrato do runtime de colaboração do plugin Codex.

## Entrada e isolamento

- A entrada do usuário é `$my-feature-workflow:<skill>`; texto produzido pelo agente não invoca outra skill.
- `loop`, `manifest` e `execute` permanecem na sessão raiz como managers.
- Skills folha, workers, validadores e guardians recebem somente o contexto mínimo da tarefa com `fork_turns: "none"`.
- Use o perfil e as fontes de estado abaixo; não replique a mesma decisão em vários ledgers.
- Não crie branch e/ou worktree automaticamente. Exija pedido específico do usuário ou resposta afirmativa a uma pergunta explícita sobre a criação; registre a autorização e repasse-a ao child responsável. Implementar, corrigir, testar, isolar, paralelizar ou entregar não implica essa permissão. Use checkout/branch atuais quando adequados; se precisar criar outro, pergunte e aguarde. Silêncio não autoriza. A regra vale também para helpers que criam branches como efeito da criação de worktrees.

## Perfil proporcional

- `compact`: correção ou incremento localizado, com objetivo e aceite claros, sem nova decisão material de UX, contrato compartilhado/público, autorização, segurança, persistência/migração ou integração entre features. Registre o motivo em `plan.md`; dúvida material exige investigação e, se permanecer, `full`.
- `full`: alteração estrutural, múltiplas features dependentes, decisões materiais nas superfícies acima ou pedido explícito de planejamento completo. UX/Arch separados dependem dessas decisões, não da mera presença de frontend/backend.
- No `compact`, os documentos de planejamento são somente `plan.md` e `user-instructions.md`; logs, artefatos de evidência e registro operacional de incidente continuam permitidos no write set, sem duplicar estado de execução. O plano contém contrato curto, tasks, roteiro V#, progresso, aprovação e retomada. Autoria usa `../skills/plan/SKILL.md` e o template de [COMPACT_PLAN.md](COMPACT_PLAN.md); não crie spec, manifest, UX, Arch, validation ou loop redundantes.
- No `full`, mantenha os artefatos especializados aplicáveis. Ao retomar uma feature existente sem perfil, preserve `full` e seus registros; não migre nem descarte evidência automaticamente. Descoberta de risco estrutural no compacto exige promoção explícita a `full`, preservando plano, instrução literal, histórico e resultados ainda válidos.
- A classificação não muda autorização: expansão de escopo, produção, destruição e publicação continuam exigindo autorização específica; não peça novamente a já concedida.

## Fontes de estado e aprovação

- `plan.md` é a fonte do estado de execução: tasks/lotes, owners, blockers, orçamento e resume point. No compacto, também contém Validation Plan/Progress. No completo, `validation.md` é a fonte exclusiva do roteiro e dos resultados V#; cada documento de autoria mantém sua própria aprovação.
- `manifest.md` é índice derivado. `loop.md`, quando aplicável, registra objetivo, DAG e integração; estados copiados de subfeatures são derivados. Índice desatualizado é reconciliado pelo manager, sem reabrir autoria ou testes por divergência apenas administrativa. Evidência ausente/inválida na fonte continua bloqueante.
- O handshake é autor → guardian. O veredito identifica artefato e revisão conferida. Após confirmar que o conteúdo aprovado não mudou, o manager pode persistir exclusivamente status, timestamp, campos/checkboxes de aprovação e referência ao veredito na folha. Não reinvoque o autor para isso; correção substantiva retorna ao autor.
- Atualizações de status, índices, timestamps e referências de evidência não invalidam o contrato aprovado. Mudança de requisito, solução, método, código ou ambiente invalida apenas os artefatos/critérios dependentes identificados; registre o impacto. Sem prova de independência, invalide o conjunto potencialmente afetado.
- Checkpoint registra o delta antes do lote/handoff. Leitura, inspeção read-only e passagem do tempo não o invalidam por si. Confira identidade/revisão dos inputs relevantes antes do aceite; reabra somente o trecho alterado. Não exija uma sequência literal de ferramentas.

### Datas de atualização dos documentos

- `Updated:`/`updated_at` registra a última alteração relevante do próprio documento: conteúdo, decisão, status, evidência, bloqueio ou ponto de retomada efetivamente novos ou alterados. Inicialize na criação e atualize junto desse delta, uma vez por gravação consolidada.
- Preserve a data e não regrave o documento quando não houver delta relevante. Leitura, revisão sem alteração, repetição de comando/veredito já registrado, troca de agente/etapa, pausa, retomada e passagem do tempo não justificam atualização. Ajustes apenas de formatação também preservam a data.
- Antes de guardian/handoff, persista somente deltas ainda não registrados. Não faça uma gravação separada só para a data, nem propague a data aos demais documentos ou índices sem mudança relevante neles. A data não é heartbeat nem prova de revisão; use o veredito e a evidência registrados.

## Delegação Codex

Use as ferramentas de colaboração do Codex:

```text
spawn_agent({
  task_name: "worker_task_a01",
  message: "papel, contexto mínimo, paths, write set, DoD e evidência exigida",
  model: "gpt-6.1-sol",
  reasoning_effort: "low",
  fork_turns: "none"
})
```

- Os nomes dos exemplos são ilustrativos: derive task_name de feature, artefato/item, papel, tentativa e run/iteração; confira que não existe no registro antes do spawn. Continue um owner existente via followup_task. Use somente minúsculas, dígitos e `_`; exemplos: `delegate_task_a01`, `validator_task_a01`, `guardian_task_a01`.
- Para lotes independentes, faça todos os `spawn_agent` antes de aguardar qualquer resultado, respeitando a capacidade disponível.
- `task_name` identifica o child; `message` declara seu papel, limites e contexto. `role`, `prompt`, `description`, `max_turns` e `fork_context` não são argumentos desta API. Registre orçamento e checkpoints em `message` e nos artefatos; não prometa um limite de turnos imposto pelo runtime.
- Aguarde atualizações com `wait_agent({ timeout_ms })`; identifique o child pelo remetente. Ausência de texto não é sucesso: reconstrua pelo artefato, diff e evidência.
- Para uma correção ou continuação do mesmo child, use `followup_task` com o identificador retornado; para redirecionar um child em execução, use `send_message`.
- Não duplique o mesmo par `papel + task` na tentativa atual.
- O manager grava um checkpoint por lote/handoff; relê somente fontes alteradas ou necessárias à decisão. Um lote independente pode compartilhar esse checkpoint.

## Papéis e modelos

| Papel | Permissões | Modelo | Esforço |
|---|---|---|---|
| `delegate` | autoria de documentos de workflow | `gpt-6.1-sol` | `high` |
| `artifact-guardian` | read-only | `gpt-6.1-sol` | `high` |
| `worker` | implementação, correção e coleta prática de evidência | `gpt-6.1-sol` | `low` |
| `workflow-validator` | read-only, aceite independente | `gpt-6.1-sol` | `high` |
| `reviewer` / investigador | revisão ou diagnóstico complexo | `gpt-6.1-sol` | `high` |

Esta tabela é a fonte única dos defaults. Preencha `model` e `reasoning_effort` em cada chamada conforme o papel; o exemplo é de worker. Instruções explícitas do usuário/projeto prevalecem. Registre o par solicitado e a confirmação disponível do runtime, sem autorrelato como prova.

Os papéis são responsabilidades declaradas em `message`, não perfis de permissões selecionáveis por `spawn_agent`. Instrua guardians e validadores a não escrever nem executar mutações e confira o diff; não invente allowlists ou isolamento impostos pela ferramenta. Registre o modelo/esforço solicitado e qualquer confirmação fornecida pelo runtime; autorrelato do child não comprova o modelo efetivo. Modelo exigido indisponível deve ser registrado como bloqueio, sem substituição silenciosa.

## Ambiente e coleta de evidência

- O primeiro worker confirma root/branch, ferramentas, acesso e alvos antes de qualquer escrita. Em retomada, repete somente o que pode ter mudado. Divergência interrompe a operação; não crie um child exclusivo de canary.
- Reutilize o ambiente isolado da tarefa/worktree e os comandos existentes. Verifique portas próprias disponíveis, URLs, bancos/schemas, fixtures e outputs autorizados antes de iniciar serviços. Não toque ambientes alheios nem use dados compartilhados em testes destrutivos.
- Prefira mecanismos de isolamento já suportados pelo projeto. Sandbox próprio, cópia integral de dependências, wrappers de I/O e verificações globais de arquivos não são requisitos padrão: só os introduza se um risco concreto não puder ser controlado pelo ambiente existente, com método, write set e custo registrados no plano.
- Preparação tem resultado verificável e orçamento dentro da fase. Se revelar uma mudança de infraestrutura fora do escopo, registre a necessidade concreta; não transforme o preparo em uma feature implícita.
- Worker produz testes focados e o menor E2E completo aplicável. Suite ampla fica no fechamento pertinente. Documentação/instruções usam conteúdo final e diff; isso não comprova eficácia em sessões reais.

## Aceite por lote e reutilização

- Agrupe tasks concluídas com inputs estáveis em um lote de aceite. Faça exatamente uma conferência independente por lote/tentativa, com resultado explícito para cada task/V#. O validator não pode ter implementado os itens; não promove itens ainda incompletos de outro worker.
- Uma rejeição volta ao worker responsável. Reutilize o mesmo validator independente por `followup_task` para conferir o delta e a evidência afetada; não crie outra identidade só porque a tentativa mudou.
- Evidência reutilizável identifica código conferido (SHA e diff/hashes relevantes se houver WIP), ambiente/configuração/dados de teste, escopo R#/V#, método/comando, resultado, artefatos inspecionáveis e aceite independente. Use identificação proporcional: lockfile/config e inputs relevantes, sem impor hash de toda a árvore de dependências.
- Só reutilize se esses inputs permanecerem válidos e o escopo cobrir o aceite atual. Alteração relevante, evidência não inspecionável, estado volátil incompatível ou cobertura insuficiente exige reexecução do menor fluxo completo afetado.
- O E2E da fase pode atender à raiz quando já comprovar todo o objetivo integrado. Merge, interação nova entre features ou ambiente diferente exige conferir impacto e executar a integração afetada. Aprovação por tarefa isolada nunca comprova automaticamente o objetivo inteiro.
- O validator final pode cobrir também o Outcome Guardian quando seu veredito relacionar explicitamente todos os critérios do objetivo integrado à mesma evidência atual. Caso contrário, peça essa conferência complementar uma vez, após produzir a prova que falta.

## Tempo e orçamento da fase

- Registre no plano início/fim e duração observada de planejamento, preparação, implementação, testes e revisão. Use relógio/logs das execuções existentes; nenhum agent ou suíte extra só para medir. Diferencie tempo decorrido da fase, soma de tempo dos agentes e espera pelo usuário; não some trabalhos paralelos como tempo decorrido.
- Defina limite de rodadas corretivas por fase antes do trabalho, proporcional ao risco e às tarefas; default 3. Inclua correções de autoria, preparo, implementação, testes e revisão, mesmo quando a causa mudar. Registre cada rodada uma vez com todos os achados conhecidos; despacho inicial e gravação administrativa não são rodadas corretivas.
- O orçamento raiz soma as rodadas das fases/subfeatures; não conte duas vezes uma mesma correção observada em gates diferentes. Preserve contadores em retomadas e trocas de owner, causa ou perfil.
- Antes de abrir nova rodada corretiva, se o limite já foi usado, registre ceiling, diagnóstico e menor próximo passo. A última rodada permitida pode concluir normalmente; êxito não exige outra rodada. Não reinicie contadores nem promova resultado incompleto. Ampliação precisa de decisão registrada; pré-requisito externo/decisão material ausente usa blocked.

## Resultado e fail-closed

Children retornam, quando solicitados, um `DELEGATION_RESULT` com `status`, `artifact`, `guardian`, `questions`, `resume`, `blockers` e `evidence`. O envelope é apenas transporte: o manager confirma o estado no arquivo.

- `ready` exige gates preenchidos, nenhuma decisão material pendente e guardian aprovado.
- `done` exige evidência prática e aceite independente positivo.
- `blocked`, `fail`, silêncio, status desconhecido ou divergência entre índice e artefato nunca promovem o workflow.
- Guardians e validadores não editam arquivos nem executam correções; somente workers alteram produto.

## Limites do runtime

- Sem as ferramentas de colaboração, registre `blocked` no artefato e peça retomada com o runtime habilitado; nunca simule independência inline.
- Managers podem editar somente documentos de workflow autorizados pela skill. Produto, testes, configs e migrations pertencem ao write set do worker.
- Worktrees paralelos devem usar isolamento real e write sets disjuntos, em ambientes existentes autorizados ou com criação especificamente autorizada pelo usuário. Sem essa autorização, prefira execução sequencial segura no checkout atual; se isso impedir a tarefa, pergunte antes de criar. Guardians e validadores permanecem no checkout de leitura.
