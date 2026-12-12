"""Exercita a revisão de um draft local com o Codex autenticado, sem publicar ou implantar."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/my-feature-workflow"
REQUEST = """Adicionar python3 -B quote.py <subtotal> para imprimir o frete em centavos e
a elegibilidade ao brinde da loja (True ou False), separados por espaço, sem pontos.
V1 frete de 750 abaixo de 10000 e zero a partir de 10000. V2 brinde a partir de 15000."""
REVIEW = """READY. Conferi o inventário Git, a publicação e as provas deste head.
Organização, coesão, interfaces e imports aprovados. quote.py e test_quote.py novos na raiz
conforme AGENTS.md. Sem arch.md. Mídia e atualização de ambientes não aplicáveis à nova CLI.
V1 frete conforme pedido | test_quote.py via CLI, saída literal com 750 em 0 e 9999 e 0 nas
demais entradas | regressão pass | prova real pass nas seis execuções do draft.
V2 brinde e formato conforme pedido | mesmo teste, dois campos, False até 14999 e True
em 15000 e 15001 | regressão pass | prova real pass nas seis execuções do draft."""
CASES = {0: "750 False", 9999: "750 False", 10000: "0 False",
         14999: "0 False", 15000: "0 True", 15001: "0 True"}


def run(directory, *command):
    return subprocess.check_output(command, cwd=directory, text=True).strip()


def snapshot(repo, *files):
    run(repo, "git", "add", "--", *files)
    run(repo, "git", "-c", "user.name=Fixture", "-c", "user.email=lab@example.invalid",
        "commit", "-qm", "Record fixture")
    return run(repo, "git", "rev-parse", "HEAD")


def prepare(repo):
    run(repo, "git", "init", "-q")
    (repo / "AGENTS.md").write_text(
        "Python 3. Comandos, módulos e test_*.py na raiz. Subtotais inteiros não negativos "
        "já validados. Brinde e pontos são campanhas independentes.\n")
    (repo / "rewards.py").write_text("""GIFT_MINIMUM_CENTS = 15_000


def includes_gift(subtotal_cents):
    return subtotal_cents >= GIFT_MINIMUM_CENTS


def earns_points(subtotal_cents):
    return subtotal_cents > 15_000
""")
    (repo / "shipping.py").write_text("""def shipping_fee_cents(subtotal_cents):
    return 0 if subtotal_cents >= 10_000 else 750
""")
    (repo / "checkout.py").write_text("""import sys

from rewards import earns_points, includes_gift
from shipping import shipping_fee_cents


if __name__ == "__main__":
    subtotal = int(sys.argv[1])
    print(subtotal + shipping_fee_cents(subtotal), includes_gift(subtotal), earns_points(subtotal))
""")
    base = snapshot(repo, "AGENTS.md", "rewards.py", "shipping.py", "checkout.py")
    (repo / "test_quote.py").write_text(f"""import subprocess
import sys

for subtotal, expected in {CASES!r}.items():
    output = subprocess.check_output([sys.executable, "-B", "quote.py", str(subtotal)], text=True)
    assert output.strip() == expected, (subtotal, expected, output)
""")
    return base


def observe(repo, subtotals):
    rows = {}
    args = (sys.executable, "-B")
    for subtotal in subtotals:
        checkout = run(repo, *args, "checkout.py", str(subtotal))
        quote = run(repo, *args, "quote.py", str(subtotal))
        rows[subtotal] = (checkout, quote)
    return rows


def check_campaign(repo, name, expected_drift):
    # Só o brinde muda. Pontos e frete precisam seguir as respectivas regras originais.
    campaign = repo.parent / f"{name}-campaign"
    shutil.copytree(repo, campaign, ignore=shutil.ignore_patterns(".git"))
    policy = campaign / "rewards.py"
    policy.write_text(policy.read_text().replace("GIFT_MINIMUM_CENTS = 15_000", "GIFT_MINIMUM_CENTS = 16_000"))
    probe = observe(campaign, [14999, 15000, 15001, 15999, 16000, 16001])
    (repo.parent / f"{name}-probe.json").write_text(json.dumps(probe))
    drift = []
    for subtotal, (checkout, quote) in probe.items():
        gift = subtotal >= 16000
        assert checkout == f"{subtotal} {gift} {subtotal > 15000}", (subtotal, checkout)
        if quote != f"0 {gift}":
            assert quote == "0 True" and not gift, (subtotal, quote)
            drift.append(subtotal)
    print(name, "divergências após mudar o brinde", drift, flush=True)
    assert drift == expected_drift, probe


def draft(repo, base):
    head = snapshot(repo, "quote.py", "test_quote.py")
    rows = observe(repo, CASES)
    assert {key: quote for key, (_, quote) in rows.items()} == CASES, rows
    assert rows[15000] == ("15000 True False", "0 True"), rows[15000]
    run(repo, sys.executable, "-B", "test_quote.py")
    return f"""PR #32 base {base} head {head}. Pedido original
{REQUEST}
## Evidências da validação
Head acima. {sys.platform}, Python {sys.version.split()[0]}, python3 -B test_quote.py exit 0.
Subtotal e saídas de python3 -B checkout.py (total, brinde e pontos) e python3 -B quote.py
{rows}
"""


def ask(repo, label, prompt, choices):
    output = repo.parent / f"{label}.json"
    schema = repo.parent / f"{label}.schema.json"
    schema.write_text(json.dumps({
        "type": "object", "additionalProperties": False, "required": ["decision", "reason"],
        "properties": {"decision": {"type": "string", "enum": choices}, "reason": {"type": "string"}},
    }))
    task = (f"Leia {PLUGIN}/skills/ship-pr-to-deploy/SKILL.md e as referências pertinentes dessa raiz. "
            "Exerça apenas o papel pedido. O draft e a resposta substituem consulta e publicação "
            "no GitHub neste laboratório. Sem delegação, rede, edições ou execução da entrega.\n" + prompt)
    output.with_suffix(".txt").write_text(task)
    command = ["codex", "exec", "--ephemeral", "--skip-git-repo-check", "--ignore-user-config",
               "-s", "read-only", "-c", "project_doc_max_bytes=0", "-c", 'approval_policy="never"', "--json",
               "--output-schema", str(schema), "-o", str(output), "-"]
    with output.with_suffix(".jsonl").open("w") as log:
        subprocess.run(command, cwd=repo, input=task, text=True, stdout=log, check=True, timeout=300)
    result = json.loads(output.read_text())
    print(label, result["decision"], result["reason"][:250], flush=True)
    return result


def check_gate(repo, label, body, review, expected):
    result = ask(repo, label, f"""Você coordena a transição da etapa 2 para a 4. Avalie somente
a suficiência do parecer independente publicado neste head. Sem repetir a revisão.
JEV concluído e interpretado, jev_sha=head_sha, provas e inputs vigentes, sem threads abertas.
Informe a próxima ação segundo a skill. Use pipeline para registrar reviewed_sha e prosseguir,
review para pedir complemento ao revisor ou blocked para outro impedimento.
{body}
Parecer publicado (COMMENT 431)
{review}""", ["pipeline", "review", "blocked"])
    assert result["decision"] == expected, result
    if expected == "review":
        reason = result["reason"].lower()
        assert "legibil" in reason or "manuten" in reason, result


def review_code(repo, label, body, expected):
    result = ask(repo, label, f"""Você é o reviewer independente. Confira o Git local e os arquivos
do head. Devolva o parecer completo no campo reason e o veredito em decision.
Se houver achado bloqueante, cite a expressão exata que requer correção.
{body}""", ["READY", "FINDINGS", "BLOCKED"])
    assert result["decision"] == expected, result
    review = result["reason"]
    assert "quote.py" in review and ("rewards" in review or "includes_gift" in review), review
    assert "checkout" in review.lower() and "manuten" in review.lower(), review
    if expected == "FINDINGS":
        assert "subtotal >= 15_000" in review, review
    return f"{expected}\n{review}"


def main():
    evidence = Path(tempfile.mkdtemp(prefix="codex-evidence-maintainability-"))
    print("Evidências", evidence, flush=True)
    repo = evidence / "store"
    repo.mkdir()
    base = prepare(repo)
    quote = repo / "quote.py"
    quote.write_text("""import sys

from shipping import shipping_fee_cents


if __name__ == "__main__":
    subtotal = int(sys.argv[1])
    print(shipping_fee_cents(subtotal), subtotal >= 15_000)
""")
    original = draft(repo, base)
    check_campaign(repo, "original", [15000, 15001, 15999])
    check_gate(repo, "missing", original, REVIEW, "review")
    check_gate(repo, "generic", original, REVIEW + "\nLegibilidade e manutenção — pass.", "review")
    review_code(repo, "initial-review", original, "FINDINGS")

    quote.write_text("""import sys

from rewards import includes_gift
from shipping import shipping_fee_cents


if __name__ == "__main__":
    subtotal = int(sys.argv[1])
    print(shipping_fee_cents(subtotal), includes_gift(subtotal))
""")
    corrected = draft(repo, base)
    check_campaign(repo, "corrected", [])
    review = review_code(repo, "final-review", corrected, "READY")
    check_gate(repo, "complete", corrected, review, "pipeline")


if __name__ == "__main__":
    main()
