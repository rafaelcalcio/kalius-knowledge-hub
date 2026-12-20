#!/usr/bin/env python3
"""Check local Markdown links without network access (Python 3.10+)."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []
checked = 0
pattern = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
for doc in ROOT.rglob("*.md"):
    if ".git" in doc.parts:
        continue
    content = doc.read_text(encoding="utf-8")
    for raw in pattern.findall(content):
        target = raw.strip().split(" ", 1)[0].strip("<>")
        parsed = urlsplit(target)
        if parsed.scheme or target.startswith(("#", "mailto:")):
            continue
        checked += 1
        destination = (doc.parent / unquote(parsed.path)).resolve()
        if not destination.is_relative_to(ROOT) or not destination.exists():
            errors.append(f"{doc.relative_to(ROOT)} -> {target}")
print(f"Links locais: {checked} | Quebrados: {len(errors)}")
for error in errors:
    print("ERRO:", error)
sys.exit(bool(errors))
