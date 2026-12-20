#!/usr/bin/env python3
"""Offline structural checks for Kalius Knowledge Hub. Python 3.10+, stdlib only."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []
def check(ok, message):
    if not ok:
        errors.append(message)

data = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
skills = data.get("skills", [])
refs = data.get("references", [])
ids = [s.get("id") for s in skills]
ref_ids = [r.get("id") for r in refs]
check(len(ids) == len(set(ids)), "IDs de skills duplicados")
check(len(ref_ids) == len(set(ref_ids)), "IDs de referências duplicados")
check(all(re.fullmatch(r"KS-\d{4}", x or "") for x in ids), "Formato de ID de skill inválido")
check(all(re.fullmatch(r"KR-\d{4}", x or "") for x in ref_ids), "Formato de ID de referência inválido")
for s in skills:
    path = ROOT / s.get("path", "")
    check(path.is_relative_to(ROOT) and path.is_file(), f"{s.get('id')}: SKILL.md ausente")
    if not path.is_file():
        continue
    text = path.read_text(encoding="utf-8")
    check(text.startswith("---\n") and "\n---\n" in text, f"{path}: frontmatter ausente")
    check(f"name: {s.get('slug')}" in text, f"{path}: nome divergente")
    check(s.get("id", "") in text, f"{path}: ID divergente")
    check("description:" in text, f"{path}: descrição ausente")
    for ref in s.get("references", []):
        check(ref in ref_ids, f"{path}: referência inexistente {ref}")
    for field in ("when", "avoid", "requirements", "validation", "verification", "compatibility", "license", "conflicts"):
        check(bool(s.get(field)), f"{path}: campo {field} ausente")
for path in (ROOT / "skills").glob("*/SKILL.md"):
    check(path.relative_to(ROOT).as_posix() in {s.get("path") for s in skills}, f"Skill sem catálogo: {path}")
print(f"Skills: {len(skills)} | Referências: {len(refs)} | Erros: {len(errors)}")
for e in errors:
    print("ERRO:", e)
sys.exit(bool(errors))
