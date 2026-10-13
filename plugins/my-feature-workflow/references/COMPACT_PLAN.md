# Plano compacto

Leia somente ao criar/revisar um plano no perfil `compact` definido em `CODEX_ADAPTATION.md`. O manager registra a instrução literal em `user-instructions.md`; o autor escreve somente `plan.md`. Em autoria standalone, a skill plan também pode criar/acrescentar esse registro literal, sem alterar entradas anteriores.

Não crie documentos paralelos para reproduzir estas seções. Use fatos do fluxo afetado, sem varredura de dimensões não relacionadas. Se descobrir decisão material estrutural, retorne o motivo para promoção a `full`; nunca reduza o aceite para caber no perfil.

```markdown
# {Objetivo} — Plano

Workflow profile: compact
Profile rationale: {por que a mudança é localizada e não exige decisões estruturais}
Status: draft | ready | running | done | fail | blocked | ceiling
Updated: {timestamp}
User Instructions: ./user-instructions.md
Guardian: pending | approved | rejected
Guardian evidence: {veredito + revisão conferida | pending}
Correction budget: 3
Corrections used: 0

## Contrato e escopo

- Pedido e autorização: {referência literal; limites/efeitos; criação de branch/worktree só com pedido específico ou resposta afirmativa do usuário}
- Comportamento atual → esperado: {causa/fatos com fontes e resultado observável}
- Critérios de aceite: {R#/AC# verificáveis}
- Fora do escopo, riscos e reversão: {somente os pertinentes}
- Decisões materiais pendentes: {none | decisão que bloqueia}

## Execução

| Task / R# | Write set | Dependências/lote | Owner | Status | Evidência/aceite |
|---|---|---|---|---|---|
| T1 / R1 | {arquivos} | {none / B1} | {owner} | pending | pending |

## Ambiente e validação

- Ambiente existente: {root/branch, ferramentas, URL/portas, DB/schema, fixtures e outputs próprios aplicáveis}
- Preparação mínima: {passos, resultado esperado, custo/limite; nenhum se já disponível}
- Pré-requisitos/efeitos: {acesso e autorização; ausência bloqueia execução dependente}

| V# / R#/AC# | Método executável | Resultado final esperado | Status | Evidência + inputs conferidos | Validator |
|---|---|---|---|---|---|
| V1 / R1/AC1 | {comando/ação real} | {resultado observável} | pending | pending | pending |

Comportamento executável exige menor E2E completo. Documentação usa conteúdo final/diff. Evidência e reutilização seguem CODEX_ADAPTATION; `pass` exige aceite independente.

## Tempo e correções

| Etapa | Início | Fim | Duração observada | Rodada / causa / próximo passo |
|---|---|---|---|---|
| {planejamento/preparação/implementação/testes/revisão} | {timestamp} | {timestamp/pending} | {duração/pending} | {none / rodada e achado} |

## Retomada

- Próxima ação/owner: {ação ou none}
- Blockers: {none ou motivo exato}
- Resultado final: {critérios comprovados + veredito independente cobrindo o objetivo | pending}
```

## Rubrica independente

O guardian verifica, em uma passagem: elegibilidade do perfil; autorização e escopo; causa/contrato com fontes; aceite observável; write sets/dependências; ambiente/preparo proporcional; roteiro V# com menor E2E aplicável; orçamento e retomada. Decisão material ausente ou expansão não autorizada rejeita o plano.

O manager persiste aprovação da revisão conferida sem retorno administrativo ao autor. O validator da execução confere cada task/V# e o objetivo final; a aprovação do roteiro não aprova produto ou testes ainda não executados.
