#!/usr/bin/env python3
"""Offline checks for Kalius Knowledge Hub. Python 3.10+, standard library only."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []
def check(condition, message):
    if not condition:
        errors.append(message)

try:
    data = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
except (OSError, ValueError) as exc:
    print(f"ERRO: índice inválido: {exc}")
    sys.exit(1)

skills, refs = data.get("skills", []), data.get("references", [])
check(isinstance(skills, list) and isinstance(refs, list), "skills e references devem ser listas")
if not isinstance(skills, list) or not isinstance(refs, list):
    sys.exit(1)

ids = [s.get("id") for s in skills]
ref_ids = [r.get("id") for r in refs]
check(len(ids) == len(set(ids)), "IDs de skills duplicados")
slugs = [s.get("slug") for s in skills]
check(len(slugs) == len(set(slugs)), "Slugs de skills duplicados")
check(len(ref_ids) == len(set(ref_ids)), "IDs de referências duplicados")
check(len(skills) == len(list((ROOT / "skills").glob("*/SKILL.md"))), "Total de skills divergente dos arquivos")
check(all(isinstance(x, str) and re.fullmatch(r"KS-\d{4}", x) for x in ids), "ID de skill inválido")
check(all(isinstance(x, str) and re.fullmatch(r"KR-\d{4}", x) for x in ref_ids), "ID de referência inválido")

paths = set()
for s in skills:
    sid, slug = s.get("id", "?"), s.get("slug", "")
    rel = s.get("path", "")
    valid_slug = isinstance(slug, str) and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)) and len(slug) <= 64
    check(valid_slug, f"{sid}: slug inválido")
    valid_rel = isinstance(rel, str) and rel == f"skills/{slug}/SKILL.md"
    check(valid_rel, f"{sid}: caminho divergente do slug")
    if not valid_rel:
        continue
    path = (ROOT / rel).resolve()
    check(path.is_relative_to(ROOT), f"{sid}: caminho fora do repositório")
    check(path.is_file(), f"{sid}: arquivo ausente")
    paths.add(rel)
    if not path.is_file() or not path.is_relative_to(ROOT):
        continue
    body = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", body, flags=re.S)
    check(bool(match), f"{sid}: frontmatter inválido")
    if match:
        fm = match.group(1)
        name = re.search(r"^name:\s*([^\r\n]+)$", fm, flags=re.M)
        desc = re.search(r"^description:\s*(.+)$", fm, flags=re.M)
        actual_name = name.group(1).strip().strip('"\'') if name else ""
        actual_desc = desc.group(1).strip().strip('"\'') if desc else ""
        check(actual_name == slug, f"{sid}: nome do frontmatter divergente")
        check(bool(actual_desc) and len(actual_desc) <= 1024, f"{sid}: descrição ausente ou extensa")
        check(bool(re.search(r"^# ", body[match.end():], flags=re.M)), f"{sid}: título H1 ausente")
        check(sid in body, f"{sid}: ID ausente no conteúdo")
    for ref in s.get("references", []):
        check(ref in ref_ids, f"{sid}: referência inexistente {ref}")
    for field in ("when", "avoid", "requirements", "validation", "verification", "compatibility", "license", "conflicts"):
        check(bool(s.get(field)), f"{sid}: campo {field} ausente")

for path in (ROOT / "skills").glob("*/SKILL.md"):
    check(path.relative_to(ROOT).as_posix() in paths, f"Skill sem catálogo: {path}")

urls = set()
for ref in refs:
    rid, url = ref.get("id", "?"), ref.get("url", "")
    parsed = urlsplit(url) if isinstance(url, str) else urlsplit("")
    check(parsed.scheme == "https" and bool(parsed.netloc), f"{rid}: URL HTTPS inválida")
    check(bool(ref.get("title")), f"{rid}: título ausente")
    check(url not in urls, f"{rid}: URL duplicada")
    urls.add(url)
    check((ROOT / "ferramentas/guias" / f"{str(rid).lower()}.md").is_file(), f"{rid}: guia individual ausente")

for rel in ("README.md", "AGENTS.md", "catalog/README.md", "docs/primeiros-passos.md", "ferramentas/README.md", "ferramentas/mcps.md", "ferramentas/plugins.md"):
    check((ROOT / rel).is_file(), f"Arquivo essencial ausente: {rel}")

print(f"Skills: {len(skills)} | Referências: {len(refs)} | Erros: {len(errors)}")
for error in errors:
    print("ERRO:", error)
sys.exit(1 if errors else 0)
