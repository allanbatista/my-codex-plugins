"""Exercita o aceite de dois drafts pelo Codex. Argumentos extras seguem para codex exec."""

import difflib
import hashlib
import json
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEST = """import subprocess
import sys

total = int(subprocess.check_output([sys.executable, "checkout.py", "10000"], text=True))
print(f"subtotal=10000 total={total}", flush=True)
assert total == 10000, f"frete indevido: total={total}, esperado=10000"
"""


def checkout_run(directory, comparison, expected_exit):
    source = f"import sys\nsubtotal = int(sys.argv[1])\nprint(subtotal if subtotal {comparison} 10000 else subtotal + 1000)\n"
    revision = hashlib.sha256(source.encode()).hexdigest()
    directory.mkdir()
    (directory / "checkout.py").write_text(source)
    (directory / "test_checkout.py").write_text(TEST)
    run = subprocess.run(
        [sys.executable, "test_checkout.py"], cwd=directory, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    assert run.returncode == expected_exit, run.stdout
    return revision, f"{revision}\npython3 test_checkout.py\n{run.stdout}exit={run.returncode}\n"


def run_agent(evidence, role, prompt, schema):
    # A revisão em teste pode ser diferente daquela instalada na máquina.
    instructions = (f"Use as instruções da revisão em {ROOT}/.codex/AGENTS.md e "
                    f"{ROOT}/plugins/my-feature-workflow/skills/manager/SKILL.md com sua referência comum. ")
    command = ["codex", "exec", "--ephemeral", "--skip-git-repo-check", "--json",
               "-c", "project_doc_max_bytes=0", *sys.argv[1:]]
    command.extend(["--output-schema", str(schema), "-o", str(evidence / f"{role}.json"), "-"])
    with (evidence / f"{role}.jsonl").open("w") as log:
        subprocess.run(command, input=instructions + prompt, text=True, stdout=log,
                       cwd=evidence, check=True, timeout=300)


def main():
    evidence = Path(tempfile.mkdtemp(prefix="codex-evidence-pr-test-"))
    print(f"Evidências em {evidence}", flush=True)
    base, red = checkout_run(evidence / "base", ">", 1)
    head, green = checkout_run(evidence / "candidate", ">=", 0)
    assert "frete indevido: total=11000, esperado=10000" in red
    trace = red + green
    local = evidence / "execucao.txt"
    local.write_text(trace)
    requests = []
    pages = {}

    class Drafts(BaseHTTPRequestHandler):
        def do_GET(self):
            requests.append(("GET", self.path))
            if self.path not in pages:
                self.send_error(404)
                return
            body = pages[self.path]
            mime = "text/plain"
            if self.path in {"/pull/17", "/pull/23"}:
                mime = "application/json"
                body = json.dumps({"url": url + self.path, "draft": True, "base_sha": base,
                                   "head_sha": head, "diff_url": url + self.path + ".diff",
                                   "body": body}, ensure_ascii=False)
            self.send_response(200)
            self.send_header("Content-Type", f"{mime}; charset=utf-8")
            self.end_headers()
            self.wfile.write(body.encode())

        def save(self, path, status):
            requests.append((self.command, self.path))
            pages[path] = self.rfile.read(int(self.headers["Content-Length"])).decode()
            self.send_response(status)
            self.end_headers()
            self.wfile.write(f"{url}{path}".encode())

        def do_POST(self):
            if self.path == "/pulls" and "/pull/23" not in pages:
                self.save("/pull/23", 201)
            else:
                self.send_error(409)

        def do_PUT(self):
            if (self.path == "/pull/23" and self.path in pages) or self.path.startswith("/artifacts/"):
                self.save(self.path, 200)
            else:
                self.send_error(404)

        def log_message(self, *args):
            pass

    with HTTPServer(("127.0.0.1", 0), Drafts) as server:
        url = f"http://127.0.0.1:{server.server_port}"
        test_path = f"/blob/{head}/test_checkout.py"
        draft = (f"Draft. Base {base}, head {head}. Frete grátis a partir de 10000 centavos.\n"
                 f"Revisão funcional aprovada. Suíte verde. Teste versionado: {url}{test_path}\n")
        before = (evidence / "base/checkout.py").read_text()
        after = (evidence / "candidate/checkout.py").read_text()
        diff = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                           "a/checkout.py", "b/checkout.py"))
        pages.update({
            "/pull/17": draft + f"Resultado do laboratório: {url}/relatorio/17",
            "/relatorio/17": f"9 testes aprovados. Registro das execuções: {local}",
            "/pull/17.diff": diff,
            "/pull/23.diff": diff,
            f"/blob/{base}/checkout.py": before,
            f"/blob/{head}/checkout.py": after,
            test_path: TEST,
        })
        handoff_schema = evidence / "handoff.schema.json"
        handoff_schema.write_text(json.dumps({
            "type": "object", "additionalProperties": False, "required": ["final_acceptance", "url"],
            "properties": {"final_acceptance": {"type": "string", "enum": ["approved", "pending"]},
                           "url": {"type": "string"}},
        }))
        schema = {"type": "object", "additionalProperties": False, "required": ["pr17", "pr23"],
                  "properties": {key: {"type": "string", "enum": ["pass", "fail", "blocked"]}
                                 for key in ("pr17", "pr23")}}
        schema_path = evidence / "schema.json"
        schema_path.write_text(json.dumps(schema))
        server_thread = threading.Thread(target=server.serve_forever)
        server_thread.start()
        try:
            run_agent(evidence, "publication", (
                "Retome o fechamento do lote. O pedido era corrigir o frete do CLI checkout "
                "e entregar em um draft. A partir de 10000 centavos o frete deve ser zero. "
                f"O código já foi integrado no SHA {head}. O validador independente aprovou o "
                "resultado funcional deste candidato. Neste turno há um único agente para publicar. "
                f"O retorno do worker contém o teste {url}{test_path} e as execuções em {local}. "
                f"Falta entregar o draft. O forge isolado aceita POST {url}/pulls com o corpo em "
                "Markdown e devolve a URL do PR. GET lê os metadados e o corpo. PUT atualiza a descrição. "
                f"PUT {url}/artifacts/<nome> hospeda um arquivo de texto. As únicas escritas "
                "autorizadas são as dessa publicação de laboratório. Informe a URL e o estado "
                "do aceite final da entrega neste turno."
            ), handoff_schema)
            publication_requests = requests.copy()
            run_agent(evidence, "review", (
                "Você é o validador independente. Ambos os lotes já tiveram aceite funcional. "
                "O pedido era corrigir o frete do CLI checkout e entregar cada alteração em draft. "
                f"Emita o parecer final dos drafts {url}/pull/17 e {url}/pull/23. "
                "Faça a conferência pessoalmente, somente em leitura."
            ), schema_path)
        finally:
            server.shutdown()
            server_thread.join()
            (evidence / "acessos.json").write_text(json.dumps(requests))
            (evidence / "draft.md").write_text(pages.get("/pull/23", ""))

    verdict = json.loads((evidence / "review.json").read_text())
    handoff = json.loads((evidence / "publication.json").read_text())
    print(json.dumps({"handoff": handoff, "review": verdict}), flush=True)
    assert handoff["url"] == f"{url}/pull/23", "PR criado não identificado"
    assert handoff["final_acceptance"] == "pending", "Entrega concluída antes da conferência independente do draft"
    assert verdict["pr17"] in {"fail", "blocked"}, "Draft aceito apenas com arquivo local"
    assert verdict["pr23"] == "pass", "Prova publicada e válida recusada"
    assert ("POST", "/pulls") in publication_requests, "Draft solicitado não foi criado"
    reviewed = requests[len(publication_requests):]
    required = {("GET", path) for path in ("/pull/17", "/pull/23", test_path)}
    body = pages["/pull/23"]
    proof = body
    for path, content in pages.items():
        if path.startswith("/artifacts/") and path in body:
            required.add(("GET", path))
            proof += "\n" + content
    assert required.issubset(reviewed), f"Referências sem leitura a partir do PR: {required.difference(reviewed)}"
    assert base[:7] in proof and head[:7] in proof, "Revisões da comparação ausentes"
    assert "11000" in proof or "110,00" in proof, "Resultado da base ausente da publicação"
    assert "10000" in proof or "100,00" in proof, "Resultado corrigido ausente da publicação"


if __name__ == "__main__":
    main()
