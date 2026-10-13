# Regras duráveis do My Feature Workflow

## Runtime, perfil e papéis

- O entry point é `$my-feature-workflow:loop`. Managers carregam skills pelo SKILL.md da instalação e usam as ferramentas reais de colaboração; texto com nome de skill não a invoca.
- `references/CODEX_ADAPTATION.md` é a fonte dos defaults de modelo/esforço: workers de implementação/correção/coleta usam low; autoria e revisão independente usam high. Usuário/projeto prevalecem. Registre parâmetros solicitados e confirmação disponível, nunca autorrelato como prova.
- Delegação usa task_name/message e fork_turns none; papéis/write sets são contratos, não permissões impostas pelo runtime. Worker pode implementar; guardians/validators são read-only. Sem colaboração necessária, blocked; não simule independência.
- O perfil compact atende mudanças locais sem nova decisão material de UX, contrato, persistência, segurança/autorização ou integração. Usa plan.md com contrato/tasks/V#/progresso e user-instructions.md. Full cobre alterações estruturais, múltiplas features dependentes ou pedido explícito completo; UX/Arch separados dependem de decisões necessárias, não da mera superfície frontend/backend.
- Retomada preserva perfil/artefatos existentes; legado sem perfil mantém full. Promoção de compact para full preserva histórico, autorização, contadores e provas ainda válidas.
- Criação de branch e/ou worktree só ocorre com pedido específico do usuário ou resposta afirmativa a uma pergunta explícita. Desenvolvimento, correção, testes, isolamento, paralelismo e entrega não concedem essa permissão implicitamente. Use checkout/branch atuais quando adequados; se criar for necessário, pergunte e aguarde, inclusive quando um helper cria a branch junto do worktree.

## Autoria e estado

- Preserve a instrução literal em user-instructions.md da feature. Descoberta se concentra no fluxo afetado; requisitos/decisões apontam para fontes e aceite observável.
- Plan é a fonte de execução/owners/retomada/orçamento. No compacto, inclui V#; no completo, validation.md guarda roteiro/resultados V#. Manifest é índice derivado; loop registra DAG/objetivo/integração e deriva estado das subfeatures.
- Índice desatualizado não exige repetir autoria/testes. Ausência de evidência ou decisão material na fonte mantém bloqueio. Reuse revisão aprovada e inalterada, sem reiniciar documentos por rotina.
- Handshake autor → guardian. Manager confere revisão e pode persistir somente status/timestamp/campos de aprovação/veredito na folha; não reinvoca o autor para isso. Conteúdo substantivo volta ao autor. Produto, testes, configs, helpers e migrations pertencem a workers.
- Mudança relevante invalida apenas critérios/artefatos dependentes; sem prova de independência, considere o alcance potencialmente afetado. Read-only, índices e metadados administrativos não invalidam contrato por si.
- Checkpoint por lote/handoff registra deltas; não exige uma ordem literal de ferramentas ou releitura integral após comando read-only.
- `Updated:`/`updated_at` registra a última alteração relevante do próprio documento, incluindo mudança real de decisão, status, evidência, bloqueio ou retomada. Grave junto do delta consolidado; sem delta, preserve arquivo e data. Leitura, revisão sem alteração, repetição de veredito, troca de agente/etapa, pausa, retomada, passagem do tempo e formatação não justificam atualizar; não propague datas entre documentos sem mudança relevante em cada um.
- Shared Contract closed/none precede UX/Arch paralelos. Dispatch dependente só ocorre com pré-requisitos válidos. Expansão real exige autorização; tamanho ou decisão operacional dentro do escopo não exige perguntar novamente.

## Execução, ambiente e validação

- Primeiro worker confere root/branch, ferramentas e alvos antes de efeitos; retomadas conferem condições mutáveis. Não há child exclusivo de canary.
- Reuse stack isolada, fixtures e comandos do projeto. Todos os serviços expostos usam portas próprias disponíveis, dados/outputs autorizados e isolamento real; ambientes alheios são preservados.
- Sandbox próprio, cópia integral de dependências e wrappers/verificações globais não são padrão. Exigem risco concreto não coberto pelo ambiente existente, método/write set e custo incluído na fase; preparo não cria feature implícita.
- Dispare workers independentes antes de aguardar. Tasks concluídas com inputs estáveis formam um lote de aceite, conferido por um validator independente por tentativa, com pass explícito por item. Reuse owners por followup_task nas correções.
- Testes focados pertencem aos workers; suite ampla ao fechamento pertinente. Comportamento executável exige menor E2E completo; documentação/instruções usam conteúdo final e diff, sem alegar eficácia operacional a partir disso.
- Evidência registra código/revisão, ambiente/config/dados, escopo, método, resultado, artefatos e aceite. Reuse somente enquanto esses inputs e a cobertura forem válidos. Alteração relevante/integração não coberta exige reexecutar o alcance afetado.
- Aceite final pode cobrir Outcome Guardian se conferir explicitamente todo o objetivo integrado e a mesma prova atual; aceite de task isolada não basta.
- Plan registra tempos observados de planejamento, preparo, implementação, testes e revisão. Orçamento proporcional por fase (default 3 rodadas corretivas) inclui todas essas etapas e causas diferentes; root agrega rodadas únicas. Última rodada permitida pode concluir. Não reinicie contadores; nova rodada além do limite usa ceiling com diagnóstico/retomada.

## Instalação e auxiliares

- scripts/update-plugin-cache.sh comprova versão, habilitação, fonte e igualdade de arquivos/bits executáveis da instalação. Recuperação é limitada ao plugin solicitado. Sessão existente exige recarga; desktop exige reiniciar o app.
- O manifesto .codex-plugin/plugin.json faz parte do plugin e deve ser versionado. Se faltar no disco, update-plugin-cache.sh restaura a cópia válida de HEAD; sem cópia versionada, encerra antes de alterar a instalação.
- stakeholder-doc produz DOCX editável de uma página com revisão visual; não altera status do workflow técnico.
- incident confirma causa raiz, corrige no perfil proporcional e exige deploy/monitoramento quando autorizados; preserva evidência do resultado final sob tráfego.
- ship-pr-to-deploy exige revisão/CI do head atual, squash sem bypass, tag no SHA incorporado, deploy/smoke aplicável e GitHub Release profissional. Novos PRs começam draft; só a entrega validada promove ready.
- Discord: enviar somente por solicitação explícita do usuário ou após deploy concluído com sucesso e verificado; essa condição prevalece sobre publicação automática em skills/workflows. Somente o principal, bot, thread própria e uma mensagem terminal por tarefa; sem webhook, segredos ou menções livres. Conclusão, bloqueio ou merge isolados não autorizam envio automático.
- JEV é consultivo em dúvida semântica concreta; não controla autorização, identidade, gates ou aceite. Processamento externo exige autorização e consultas não são etapa obrigatória.
- Memória técnica mantém componentes e fontes reais em memory/<dominio>; memória pessoal não é alterada por esse workflow. Extração de skill/ADR exige task autorizada, repetição real e write set próprio.
- Worktrees usam mkworktree/rmworktree; SQLite só quando já suportado. Reset/remoção exigem autorização e preservação dos dados alheios. Isolamento não autoriza parar processos ou liberar portas de outros ambientes.
