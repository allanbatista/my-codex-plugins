# Projeto de plugins e skills

Este projeto em `/home/allanbatista/plugins` contém plugins e skills para Codex. Trate diretórios de plugin como unidades com manifesto em `.codex-plugin/plugin.json` e skills em `skills/{skill-name}/SKILL.md`.

# My Feature Workflow revisa inputs existentes

Quando qualquer skill do `my-feature-workflow` receber como input um diretório de feature ou um arquivo específico (`manifest.md`, `spec.md` ou `plan.md`), deve tratar a tarefa como revisão: ler os arquivos existentes da feature, checar pendências, dúvidas, blockers, divergências e evidência faltante, pedir clarificação quando necessário e refinar/corrigir o documento aplicável antes de marcar spec, plan ou manifest como completo/pronto.

# My Feature Workflow execução coordenada

Execução de feature no `my-feature-workflow` deve usar `$my-feature-workflow:execute`: a sessão principal atua como manager, pode atualizar apenas documentos de workflow/status/evidência, delega implementação a subagents workers e delega aceite a um subagent validador independente. O manager não implementa código da feature nem declara sozinho que a implementação está correta.

# My Feature Workflow skills não implementam produto

As skills `$my-feature-workflow:manifest`, `$my-feature-workflow:spec` e `$my-feature-workflow:plan` só podem criar ou refinar documentos de workflow dentro da pasta da feature. Mesmo quando o usuário disser "corrija", "implemente" ou "execute", essas skills não devem editar código de produto, testes, configs, migrations ou arquivos fora da feature; devem preparar/refinar spec/plan/manifest e encaminhar execução para `$my-feature-workflow:execute`.

# My Feature Workflow spec classifica intenção

A skill `$my-feature-workflow:spec` deve começar refletindo e registrando a intenção real do usuário: se o pedido é uma alteração pontual/localizada em parte do sistema ou uma feature ponta a ponta. Se essa classificação mudar escopo, validação ou contrato, deve pedir clarificação antes de marcar a spec como pronta.

# My Feature Workflow sem achismo

Todas as skills do `my-feature-workflow` devem investigar antes de concluir, confirmar fatos com evidência concreta e registrar a fonte da evidência. Afirmações não verificadas devem virar `pending`, blocker ou pergunta ao usuário; nunca devem ser tratadas como fato.

# My Feature Workflow resumo final

Ao finalizar `$my-feature-workflow:spec`, `$my-feature-workflow:plan` ou `$my-feature-workflow:manifest`, o agente deve responder ao usuário com um resumo curto do que foi especificado/planejado, o que será feito, pendências e evidências usadas. Ao finalizar `$my-feature-workflow:execute`, deve responder com summary do que foi executado, falhou, ficou pendente, como validar e próximo passo.

# My Feature Workflow modelo dos subagents

A skill `$my-feature-workflow:execute` deve criar todos os subagents com `model: gpt-5.4-mini` e `reasoning_effort: high`, incluindo workers de implementação, validadores e correções.

# My Feature Workflow paralelismo

A skill `$my-feature-workflow:plan` deve produzir planos paralelizáveis quando possível, decompondo fases/tasks em DAG, batches paralelos, write sets disjuntos, dependências e pontos de sincronização. A skill `$my-feature-workflow:execute` deve executar cada batch paralelo fazendo spawn de todos os workers independentes antes de aguardar resultados; não deve serializar tasks independentes por conveniência.

# My Feature Workflow Impact Map

A skill `$my-feature-workflow:plan` deve produzir um `Impact Map` obrigatório antes de fases/tasks, listando superfícies afetadas, evidência, motivo, arquivos/owners, necessidade de mudança, validação e riscos. Nenhum plano deve ficar executável sem Impact Map completo, e cada task/fase deve nascer de uma superfície mapeada.

# My Feature Workflow isolamento por subagent

Quando uma skill do `my-feature-workflow` chamar outra skill ou delegar execução/validação, deve usar subagent isolado com `fork_context: false` e contexto mínimo explícito. O manager não deve compartilhar o histórico completo da sessão; deve passar apenas pedido, paths, documentos da feature, DoD e evidências necessárias.

# My Feature Workflow guardian de spec e plan

As etapas `$my-feature-workflow:spec` e `$my-feature-workflow:plan` só podem concluir depois de um subagent guardian independente aprovar o artefato. O guardian não edita arquivos; se rejeitar, deve devolver perguntas, críticas e mudanças obrigatórias, e a skill deve corrigir ou bloquear antes de tentar nova validação.

# My Feature Workflow definição de pronto e testes

No `my-feature-workflow`, pronto significa validação prática com evidência de funcionamento, não leitura de código. Workers podem executar testes automáticos focados no escopo da task; validadores são guardiões da entrega e não executam testes automáticos. Suítes amplas/finais devem ser reservadas para fechamento de fase ou exigência explícita do plano.
