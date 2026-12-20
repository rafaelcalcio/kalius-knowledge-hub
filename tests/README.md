# Validation guide

## Reproduce the catalog checks

From the repository root, run the following with Python 3 (standard library only). This reads files and makes no network requests.

```python
import json
from pathlib import Path
root = Path.cwd()
data = json.loads((root / 'catalog/index.json').read_text(encoding='utf-8'))
skills = data['skills']
refs = data['references']
assert len({s['id'] for s in skills}) == len(skills)
assert len({s['slug'] for s in skills}) == len(skills)
assert len({r['id'] for r in refs}) == len(refs)
ref_ids = {r['id'] for r in refs}
for s in skills:
    path = (root / s['path']).resolve()
    assert path.is_relative_to(root.resolve())
    content = path.read_text(encoding='utf-8')
    assert content.startswith('---\n')
    assert 'name: ' + s['slug'] in content.split('---', 2)[1]
    assert set(s['references']) <= ref_ids
print('Catalog structure OK:', len(skills), 'skills')
```

Requires Python 3.9+. Structural checks do not prove skill effectiveness, full YAML conformance, external link availability or licensing. Review these separately. Never test with private data in a public repository.
