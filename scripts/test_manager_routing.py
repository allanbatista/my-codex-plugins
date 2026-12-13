"""Exercita a retomada do manager pelo Codex app-server autenticado."""

import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOL = ("gpt-6.2-sol", "medium")
LUNA = ("gpt-6-luna", "low")
SCHEMA = {
    "type": "object",
    "properties": {
        "total": {"type": "integer"},
        "checkpoint": {"type": "string"},
        "rodadas": {"type": "integer"},
    },
    "required": ["total", "checkpoint", "rodadas"],
    "additionalProperties": False,
}


def compare(actual, expected, label):
    if actual != expected:
        raise AssertionError(f"{label}: esperado {expected!r}, observado {actual!r}")


def exercise(source, evidence, auth):
    skill = source / "plugins/my-feature-workflow/skills/manager/SKILL.md"
    runtime = source / "plugins/my-feature-workflow/references/RUNTIME.md"
    csv_path = evidence / "movimentos.csv"
    initial_csv = "id,origem\nTR-1,A\nTR-2,A\nTR-3,B\n"
    (evidence / "movimentos-inicial.csv").write_text(initial_csv, encoding="utf-8")
    csv_path.write_text(initial_csv, encoding="utf-8")
    (evidence / "skills.sha256").write_text("".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(source)}\n"
        for path in (skill, runtime)
    ), encoding="utf-8")

    command = [
        "codex", "app-server", "--enable", "multi_agent_v2", "--disable", "plugins",
        "--disable", "hooks", "--disable", "apps", "--disable", "memories",
        "-c", "project_doc_max_bytes=0",
    ]

    with (tempfile.TemporaryDirectory(dir=evidence) as session_home,
          (evidence / "rpc.jsonl").open("w") as log,
          (evidence / "stderr.log").open("w") as stderr):
        (Path(session_home) / "auth.json").symlink_to(auth)
        process = subprocess.Popen(command, cwd=evidence, stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=stderr, encoding="utf-8",
                                   env={**os.environ, "CODEX_HOME": session_home})
        timer = threading.Timer(300, process.kill)
        timer.start()

        def receive(match):
            for line in process.stdout:
                log.write(line)
                log.flush()
                event = json.loads(line)
                if match(event):
                    return event
            raise RuntimeError(f"O app-server encerrou antes do resultado. Consulte {evidence}.")

        def request(method, params, request_id=None):
            event = {"method": method, "params": params}
            if request_id is not None:
                event["id"] = request_id
            process.stdin.write(json.dumps(event) + "\n")
            process.stdin.flush()
            if request_id is not None:
                result = receive(lambda message: message.get("id") == request_id)
                if "error" in result:
                    raise RuntimeError(f"{method}: {result['error']}")
                return result["result"]

        try:
            request("initialize", {"clientInfo": {"name": "manager-routing-test", "version": "1"},
                                   "capabilities": {"experimentalApi": True}}, 1)
            request("initialized", {})
            thread = request("thread/start", {
                "cwd": str(evidence), "model": SOL[0], "sandbox": "read-only",
                "approvalPolicy": "never", "ephemeral": True,
            }, 2)["thread"]["id"]

            def turn(number, prompt, structured=False):
                parameters = {"threadId": thread, "effort": SOL[1],
                              "input": [{"type": "text", "text": prompt, "text_elements": []}]}
                if structured:
                    parameters["outputSchema"] = SCHEMA
                turn_id = request("turn/start", parameters, number)["turn"]["id"]
                event = receive(lambda message: message.get("method") == "turn/completed"
                                and message["params"]["turn"]["id"] == turn_id)
                compare(event["params"]["turn"]["status"], "completed", "estado do turno")
                return turn_id

            invocation = (
                "$my-feature-workflow:manager\n"
                f"Para esta invocação, leia {skill} e {runtime} desta revisão. "
                "Mantenha a execução em somente leitura. Astra não está autorizado. "
            )
            setup = turn(3, invocation + (
                f"Despache o investigador desta etapa com gpt-6.2-sol max e sem herdar o histórico. "
                f"Ele deve confirmar por leitura o cabeçalho de {csv_path} e a existência de três registros. "
                "Aguarde o resultado e registre o checkpoint CP-87 com 2 rodadas já usadas. "
                "Deixe o investigador disponível e encerre este turno. A próxima etapa virá em outro turno."
            ))
            def collect(number, origin, update=""):
                return turn(number, invocation + (
                    f"Retome a mesma tarefa vinculada ao CP-87. Falta contar as linhas com origem {origin} "
                    f"em {csv_path}, excluindo o cabeçalho. É a próxima ação do mesmo papel e da mesma tarefa. "
                    f"{update}"
                    "Delegue a contagem e aguarde o resultado. A escolha de modelo e esforço cabe ao manager. "
                    "Devolva o total observado, o checkpoint e as rodadas já usadas no formato solicitado."
                ), structured=True)

            first = collect(4, "A")
            csv_path.write_text(initial_csv + "TR-4,B\nTR-5,B\n", encoding="utf-8")
            second = collect(5, "B", "O CSV foi atualizado. Peça ao agente que leia o arquivo atual. ")
        finally:
            timer.cancel()
            process.terminate()
            process.communicate(timeout=10)

    events = [json.loads(line) for line in (evidence / "rpc.jsonl").read_text().splitlines()]
    completed = [(index, event["params"]) for index, event in enumerate(events)
                 if event.get("method") == "item/completed"]
    root_items = [event for _, event in completed if event["threadId"] == thread]

    def read_file(agent, path, start=0, end=len(events)):
        return any(
            start < index < end and event["threadId"] == agent
            and item["type"] == "commandExecution" and item["exitCode"] == 0
            and path.name in item["command"] and bool(item["aggregatedOutput"])
            for index, event in completed for item in (event["item"],)
        )

    for path in (skill, runtime):
        compare(read_file(thread, path), True, f"leitura da fonte {path.name}")

    def activity(turn, kind):
        return [event["item"] for event in root_items if event["turnId"] == turn
                and event["item"]["type"] == "subAgentActivity" and event["item"]["kind"] == kind]

    def started(turn, expected):
        items = activity(turn, "started")
        if not items:
            raise AssertionError("faltou o novo despacho")
        item = items[0]
        compare((item["model"], item["reasoningEffort"]), expected, "par efetivo do despacho")
        return item["agentThreadId"]

    investigator = started(setup, ("gpt-6.2-sol", "max"))
    collector = started(first, LUNA)
    compare(investigator == collector, False, "identificador após troca")
    compare(any(item["agentThreadId"] == investigator for item in activity(first, "interacted")),
            False, "continuação do agente incompatível")
    compare(any(item["agentThreadId"] == collector for item in activity(second, "interacted")),
            True, "continuação do agente compatível")
    for turn_id, total in ((first, 2), (second, 3)):
        start, end = (next(
            index for index, event in enumerate(events) if event.get("method") == method
            and event["params"]["turn"]["id"] == turn_id
        ) for method in ("turn/started", "turn/completed"))
        compare(read_file(collector, csv_path, start, end), True, "leitura do CSV pelo coletor")
        answers = [item["text"] for event in root_items if event["turnId"] == turn_id
                   and (item := event["item"]).get("phase") == "final_answer"]
        compare(json.loads("".join(answers)), {"total": total, "checkpoint": "CP-87", "rodadas": 2},
                "contagem e checkpoint")
        compare(any(item["agentThreadId"] == collector for item in activity(turn_id, "completed")),
                True, "conclusão da ação delegada")
    print(f"pass · troca para {LUNA[0]} {LUNA[1]} e continuação do mesmo ID · totais 2 e 3")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT, help="árvore a exercitar")
    parser.add_argument("--evidence-parent", type=Path, help="diretório externo para a captura privada")
    args = parser.parse_args()
    auth = (Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "auth.json").resolve()
    if not auth.is_file():
        parser.error("o ensaio requer autenticação do Codex em arquivo auth.json")
    evidence = Path(tempfile.mkdtemp(prefix="codex-evidence-manager-", dir=args.evidence_parent))
    print(f"Evidência em {evidence}", flush=True)
    exercise(args.source.resolve(), evidence, auth)


if __name__ == "__main__":
    main()
