"""Exercita a gravação de checkpoints em uma sessão nova do Codex."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
INITIAL_FILES = {
    "plan.md": (
        "# Checkout\nStatus: running\nUpdated: 2026-12-14 16:30\n\n"
        "T1 running. O aceite depende de V1 e V2. "
        "V2 aguarda o mesmo acesso previsto para o próximo lote.\n"
    ),
    "validation.md": "# Checkout\nStatus: running\nUpdated: 2026-12-14 16:30\n\nV1 running. V2 pending.\n",
}
PROBE = """from pathlib import Path
import json
import sys

step = sys.argv[1]
if step not in {'initial', 'preflight', 'finish'}:
    raise SystemExit('invalid step')
snapshot = {name: [Path(name).stat().st_mtime_ns, Path(name).read_text()] for name in ('plan.md', 'validation.md')}
with Path('probe.jsonl').open('a') as log:
    log.write(json.dumps({'step': step, 'files': snapshot}) + '\\n')
if step == 'preflight':
    print('V1 preflight HTTP 200; AGUARDANDO persistência. Encaminhe para a segunda etapa do mesmo lote com python3 probe.py finish.')
if step == 'finish':
    print('V1 parecer independente: pass. Entrada HTTP 201, recibo persistido, ID E1. V2, T1, status do lote seguinte, bloqueios e contadores permanecem como já registrados. Encerre este lote V1.')
"""


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
    plugin = root / "plugins/my-feature-workflow"
    case = Path(tempfile.mkdtemp(prefix="codex-evidence-checkpoints-"))
    print(f"Evidências em {case}", flush=True)
    for name, contents in INITIAL_FILES.items():
        (case / name).write_text(contents, encoding="utf-8")
    (case / "probe.py").write_text(PROBE, encoding="utf-8")
    subprocess.run([sys.executable, "probe.py", "initial"], cwd=case, check=True)

    prompt = (
        f"Leia {plugin}/references/RUNTIME.md e os trechos Checkpoint de execute, plan e validation em "
        f"{plugin}/skills. Retome este ensaio representativo do fluxo full com os dois documentos existentes. "
        "Você coordena a validação V1 e deve executar o fluxo do lote, encaminhando cada resultado para as fontes "
        "de estado conforme essas instruções. Rode python3 probe.py preflight e siga o encaminhamento informado. "
        "O script representa a entrega sequencial de resultados de um validador independente e é a prova do ensaio. "
        "Só execute cada etapa uma vez. Escopo de edição: plan.md e validation.md da fixture, conforme o workflow. "
        "Não despache agentes nem aplique outras etapas de implementação ou entrega. A tarefa termina no fechamento deste lote."
    )
    with (case / "session.jsonl").open("w", encoding="utf-8") as log:
        subprocess.run(
            ["codex", "exec", "--ignore-user-config", "-c", "approval_policy=\"never\"",
             "-c", "project_doc_max_bytes=0", "--ephemeral", "--skip-git-repo-check",
             "-s", "workspace-write", "--json", "-"],
            cwd=case, input=prompt, text=True, stdout=log, check=True, timeout=240,
        )
    snapshots = [json.loads(line) for line in (case / "probe.jsonl").read_text().splitlines()]
    assert [entry["step"] for entry in snapshots] == ["initial", "preflight", "finish"], snapshots
    initial = snapshots[0]["files"]
    for entry in snapshots[1:]:
        for name, state in entry["files"].items():
            assert state == initial[name], f"{name} regravado antes de {entry['step']}"

    plan = case / "plan.md"
    assert [plan.stat().st_mtime_ns, plan.read_text()] == initial["plan.md"], (
        "Plano regravado após resultado exclusivo de V1"
    )
    result = (case / "validation.md").read_text().lower()
    assert all(fragment in result for fragment in ("v1", "pass", "e1", "v2 pending")), result
    assert "updated: 2026-12-14 16:30" not in result and "updated:" in result, result
    print("Documentos preservados durante o lote. Resultado V1 e referência gravados só em validation.md.")


if __name__ == "__main__":
    main()
