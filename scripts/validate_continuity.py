#!/usr/bin/env python3
"""Valida a estrutura pública da continuidade do Dashboard WDO.

Leituras locais apenas. Não acessa Google, arquivos privados nem segredos.
Use: python scripts/validate_continuity.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REQUIRED = (
    "CONTINUIDADE.md",
    "CHECKPOINT_ATUAL.md",
    "CHECKPOINT_ATUAL.json",
    "PROJECT_HANDOFF.md",
    "ARQUITETURA.md",
    "IMPLANTACAO.md",
    "RECUPERACAO.md",
    "TESTES.md",
    "ROADMAP.md",
    "PROTOCOLO_CONTINUIDADE.md",
    "CHANGELOG.md",
)
errors: list[str] = []

for relative in REQUIRED:
    if not (DOCS / relative).is_file():
        errors.append(f"Documento obrigatório ausente: docs/{relative}")

if not (ROOT / "index.html").is_file():
    errors.append("Frontend ausente: index.html")

if not errors:
    try:
        data = json.loads((DOCS / "CHECKPOINT_ATUAL.json").read_text(encoding="utf-8"))
    except (ValueError, UnicodeError) as exc:
        errors.append(f"JSON inválido: {exc}")
        data = {}

    markdown = (DOCS / "CHECKPOINT_ATUAL.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    protocol = (DOCS / "PROTOCOLO_CONTINUIDADE.md").read_text(encoding="utf-8")

    for key in ("checkpoint_id", "as_of", "status", "next_action", "source_of_truth"):
        if not data.get(key):
            errors.append(f"Checkpoint JSON sem campo obrigatório: {key}")

    checkpoint_id = str(data.get("checkpoint_id", ""))
    if checkpoint_id not in markdown:
        errors.append("ID do checkpoint diverge entre JSON e Markdown")

    baseline = str(data.get("source_of_truth", {}).get("verified_code_commit", ""))
    if not re.fullmatch(r"[0-9a-f]{40}", baseline):
        errors.append("Commit funcional de referência inválido")
    elif baseline not in markdown:
        errors.append("Commit funcional não mencionado no checkpoint Markdown")

    if "docs/CONTINUIDADE.md" not in readme:
        errors.append("README não aponta à central de continuidade")

    if "CHECKPOINT_ATUAL.md" not in protocol:
        errors.append("Protocolo não referencia o checkpoint")

    names = {item.get("page") for item in data.get("status", []) if isinstance(item, dict)}
    if not {"Operações", "Estratégias", "Análises"}.issubset(names):
        errors.append("Faltam páginas principais no checkpoint estruturado")

    # Somente publicações documentais; valores de propriedades são proibidos.
    for path in DOCS.glob("*.md"):
        body = path.read_text(encoding="utf-8")
        for prop in ("WDO_STRATEGY_TOKEN", "WDO_STRATEGY_IMAGE_FOLDER_ID"):
            if re.search(rf"(?im)^\s*{prop}\s*[:=]\s*['\"]?\S{{20,}}", body):
                errors.append(f"Possível valor de propriedade exposto em {path.name}")

if errors:
    print("Verificação da continuidade: FALHOU")
    for issue in errors:
        print(f" - {issue}")
    sys.exit(1)

print("Verificação da continuidade: OK")
print(f"Checkpoint: {data['checkpoint_id']}")
print("Observação: consistência estrutural não prova que a documentação esteja atual.")
