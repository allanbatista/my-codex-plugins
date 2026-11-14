# Revisão semântica de código por AST

Use `scripts/review_code.py` para selecionar blocos deterministicamente e responder perguntas semânticas com JEV. O fluxo `ship-pr-to-deploy` executa esta revisão antes do reviewer independente. Cada resposta orienta a leitura das fontes; nenhuma resposta aprova o código ou ordena uma refatoração.

## Entrada e perguntas

Esta etapa pressupõe as validações anteriores satisfeitas. O payload contém somente `state.block` (bloco atual completo e diff quando modificado), `state.contract` (requisito/contrato compacto) e `state.context` (definições necessárias). Não envie `test_execution`, logs, histórico do PR ou resultados de execução. A execução dos testes pertence às validações anteriores.

O [checklist versionado](code-review-checklist.json) contém 13 perguntas para código, nove para cada caso de teste e quatro das perguntas de código para tipos/contratos. São perguntas independentes sobre responsabilidade, clareza, abstrações e qualidade das asserções. YAGNI significa a menor mudança suficiente: tamanho isolado ou possibilidade futura não justificam extrações. Uso de símbolos, lint e demais propriedades verificáveis estaticamente ficam na análise determinística.

## Executar

Requer Git e Python 3.10+, sem pacotes Python adicionais. JS/TS/TSX requer Node e o compilador TypeScript instalado no repositório avaliado; `--typescript-module /caminho/node_modules/typescript` permite usar um SDK já disponível. Se faltar, instale TypeScript em um diretório de ferramentas exclusivo da tarefa, sem mudar as dependências do produto. Não execute o código avaliado. Falta de parser/SDK bloqueia a coleta afetada.

Resolva `JEV_SKILL_DIR` para o diretório absoluto desta instalação, sem depender do cwd. Prepare e inspecione localmente, sem cobrança:

```bash
python3 "$JEV_SKILL_DIR/scripts/review_code.py" \
  --repo "$repo" --base "$base_sha" --candidate "$head_sha" \
  --contract "$contract_file" > "$prepared_file"
```

Depois de conferir escopo, conteúdo, quantidade de chamadas e autorização para processamento externo pago, execute:

```bash
python3 "$JEV_SKILL_DIR/scripts/review_code.py" \
  --repo "$repo" --base "$base_sha" --candidate "$head_sha" \
  --contract "$contract_file" --submit > "$result_file"
```

Usa `OPENROUTER_API_KEY`, `typesafe/jev-1.14` e nenhuma rota alternativa. `--model` aceita somente a família TypeSafe JEV.

`--path` seleciona caminhos literais relativos à raiz, é repetível e deve cobrir todos os arquivos suportados do escopo. `--base` e `--candidate` são resolvidos para SHAs; a opção `WORKTREE` inclui staged, unstaged e arquivos novos não ignorados. Na entrega use SHAs fixos. Registre separadamente arquivos não suportados para o reviewer, sem alegar cobertura AST deles. Não reduza o escopo para esconder uma falha de coleta.

## Coleta e contexto mínimo

- Python usa `ast`/escopos do compilador. JavaScript e TypeScript usam o compilador TypeScript, inclusive sintaxe `import type`. Funções/classes são completas; alterar um método seleciona a classe atual completa. Declarações fora delas são unidades próprias.
- Arquivos de teste (`*.test.*`, `*.spec.*`, `tests/`, `__tests__/`, `test_*.py`, `*_test.py`) são separados por caso, incluindo `test.describe`/`describe`. Hooks/mocks do escopo e definições locais referenciadas entram como contexto. Métodos `test*` de classes Python entram individualmente com sua preparação. Outros frameworks/wrappers dinâmicos exigem conferência explícita do inventário; não presuma reconhecimento.
- A resolução lexical inclui definições locais transitivas e imports referenciados, sem despejar o arquivo inteiro. Não resolve implementações externas, herança entre arquivos, consumidores nem chamadas dinâmicas. Confira as dependências necessárias nas fontes e forneça trechos direcionados quando faltarem.
- Exclusões ficam no inventário; código já removido não recebe perguntas de refatoração. Renomeações aparecem como exclusão/adição. Imports/reexports isolados ficam fora dos blocos semânticos e continuam sujeitos à revisão independente. Documentos/configurações reconhecidos têm `non_code`; formatos desconhecidos, links simbólicos e sintaxe inválida não passam silenciosamente.
- Nenhum trecho é truncado. `--max-request-bytes` limita o payload completo a 800.000 bytes por unidade. Excesso bloqueia; reduza contexto irrelevante ou adapte explicitamente o escopo mantendo o bloco completo. Timeout padrão: 60 segundos; sem retries automáticos.

Para complementar apenas as unidades que precisam, use `--context arquivo.json`:

```json
{
  "src/order.ts::function:saveOrder:1": [
    {"path": "src/repository.ts", "code": "export interface Repository { save(order: Order): Promise<void>; }"}
  ]
}
```

As chaves devem existir no inventário atual. Forneça somente funções/métodos/tipos/consumidores necessários e confira-os contra o SHA avaliado. Se a evidência for insuficiente, busque a definição ausente e faça nova consulta com esse contexto adicional. Uma nova consulta exige mudança real de código/pergunta/evidência; não repita até obter uma resposta favorável. Incerteza sem fonte disponível permanece pendente.

## Resultado e interpretação

Cada unidade enviada registra `request`, `input_sha256`, respostas por ID e `judgment` original com ID, modelo efetivo e custo. Noul preserva P(sim) em `noul` e expõe `answer: true|false` no ponto 0,5 apenas para apresentação; isso não é limiar de refatoração. Perto de 0,5 exige revisão das fontes/contexto. O checklist aceita também perguntas Choice com opções explícitas; `--checklist` substitui o padrão usando o mesmo schema version 2.

Não há `needs_change`, nota global, `test_validity` ou aprovação geral. O agente verifica cada sinal nas fontes e corrige somente o que for necessário dentro do pedido. JEV não inventa justificativas textuais, comprova execução nem substitui o reviewer independente.

`prepared` significa coleta local; `reviewed` significa respostas válidas recebidas; `not_applicable` significa ausência de blocos atuais a consultar. `blocked` retorna exit 1; os demais retornam 0. Código não suportado ou coleta incompleta impede todo envio. Falha da API interrompe o restante, preservando respostas/custos recebidos; unidades ainda `prepared` não foram enviadas. Timeout pode ter sido cobrado: `cost` soma somente respostas recebidas.

Inspecione os pacotes antes do envio e preserve segredos. `python3 scripts/test_review_code.py` verifica as regressões; para TS configure `JEV_TYPESCRIPT_MODULE` quando o SDK não estiver instalado no checkout do plugin. A prova funcional exige CLI → AST/diff → API real → inspeção do JSON, inclusive pelo script instalado. Essa prova não mede precisão geral nem demonstra a execução futura de uma sessão/deploy.
