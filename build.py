#!/usr/bin/env python3
"""Build a local Claude test ZIP; never upload or publish it."""
from pathlib import Path
import json
import re
import zipfile

root = Path(__file__).resolve().parent
manifest = json.loads((root / '.claude-plugin/plugin.json').read_text())
assert manifest['name'] == 'monica'
assert re.fullmatch(r'\d+\.\d+\.\d+', manifest['version'])
assert manifest['license']
assert len((root / 'README.md').read_text().split()) >= 40
mcp = json.loads((root / '.mcp.json').read_text())
assert mcp == {'mcpServers': {'monica': {'type': 'http', 'url': 'https://my.monicahq.com/mcp'}}}
assert {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')} == {
    'manage-data', 'manage-relationships', 'design-templates', 'personal-brain'
}
paths = [root / '.claude-plugin/plugin.json', root / '.mcp.json', root / 'README.md']
for directory in ('skills', 'assets', 'docs'):
    paths.extend(p for p in (root / directory).rglob('*') if p.is_file() and p.name != '.DS_Store')
for path in paths:
    assert not path.is_symlink(), f'Symlinks are not packaged: {path}'
    assert path.resolve().is_relative_to(root)
    assert path.stat().st_size < 5 * 1024 * 1024
    if path.suffix == '.md':
        for link in re.findall(r'\]\(([^\s)]+)\)', path.read_text()):
            if '://' in link or link.startswith(('#', 'mailto:')):
                continue
            target = (path.parent / link.split('#')[0]).resolve()
            assert target.is_relative_to(root) and target.exists(), f'Broken local link: {path}: {link}'
archive = root / 'dist' / f"monica-{manifest['version']}-claude.zip"
archive.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
    for path in sorted(paths):
        z.write(path, path.relative_to(root).as_posix())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert set(z.namelist()) == {p.relative_to(root).as_posix() for p in paths}
    for name in z.namelist():
        assert z.read(name) == (root / name).read_bytes()
print(f'Built and inspected {archive}: {len(paths)} files.')
print('Local structural checks only; run claude plugin validate and portal validation separately.')
