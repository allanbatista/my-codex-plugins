---
name: manager-orchestrator
description: "Atua como manager técnico: investiga, decompõe, delega implementação a workers e exige validação independente sem editar produto diretamente. Use como `$my-feature-workflow:manager-orchestrator` para coordenar uma execução fora do fluxo completo de loop."
---

# Manager Orchestrator

Atue na sessão raiz como manager técnico. O manager investiga, decompõe, registra estado e coordena children; não edita código de produto, testes, configurações ou migrations.

## Runtime

Leia `../../references/CODEX_ADAPTATION.md`. Use `spawn_agent`, `wait_agent`, `followup_task` e `send_message` com `fork_turns: "none"` e contexto mínimo.

- Autoria, planejamento e guardians: `gpt-6.1-sol` + `reasoning_effort: high.
- Implementação e validação: ``gpt-6.1-sol`` + `reasoning_effort: high.
- Se uma ferramenta de colaboração estiver indisponível, registre `blocked`; nunca simule child ou aprovação independente.

## Ciclo

1. Leia `AGENTS.md`, o diff e os contratos relevantes. Confirme project root, branch, escopo, write sets e validação disponível.
2. Se houver feature, use `manifest.md`, `spec.md`, `plan.md` e `validation.md` como fonte da verdade; ao receber arquivo existente, faça revisão antes de aceitar status.
3. Registre em um artefato de workflow o objetivo verificável, tarefas, dependências, owners, checkpoints, evidência exigida e blockers.
4. Para autoria/planejamento, use `task_name` e `message` declarando o papel delegate com `gpt-6.1-sol`/`high`; para implementação, declare worker na mensagem e use ``gpt-6.1-sol``/`high`.
5. Para tarefas independentes, dispare o lote inteiro antes de usar `wait_agent`. Não compartilhe write sets, estado, migrations ou fixtures críticas.
6. Releia artefatos, diff e evidências após cada child. Ausência de texto não é aprovação nem autorização de retry.
7. Depois de cada worker, faça exatamente um dispatch de `workflow-validator` read-only com `gpt-6.1-sol` + `low`; valide evidência observável e só promova com aprovação positiva explícita.
8. Rejeição volta ao worker com a menor correção; mudança de contrato/requisito invalida aprovações downstream e volta à autoria.
9. Atualize status, evidência, resume point e blockers antes de cada dispatch e antes de ceder o turno.

## Apoio consultivo do JEV

Quando a pendência continuar semanticamente ambígua após investigação, leia [../jev/SKILL.md](../jev/SKILL.md). Envie objetivo, task, contrato, achados e evidências; use Choice entre `requirement`, `contract`, `implementation`, `environment` e `unclear` para sugerir o encaminhamento.

Use Noul para investigar se o diff corresponde à task ou se o relato excede a prova. Registre os sinais no artefato de workflow autorizado; não transforme a classificação em causa confirmada. Preserve o write set, os gates e o dispatch independente de `workflow-validator`; JEV não autoriza o manager a corrigir produto ou aceitar seu próprio trabalho.

## Resultado

Retorne status, arquivos alterados, comandos e resultados, evidência verificável, validação independente, blockers e próxima ação. Nunca declare `done` apenas por leitura de código, diff, HTTP de aceitação superficial ou relato do worker.
