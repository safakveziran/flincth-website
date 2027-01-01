"""Validate the static website before deployment (no production data or credentials)."""
from pathlib import Path
from urllib.parse import urlsplit
import sys
import xml.etree.ElementTree as ET
root = Path(sys.argv[1])
assert root.is_dir()
for file in ('index.html','404.html','robots.txt','sitemap.xml','llms.txt','pricing.md','blog/feed.xml','OneSignalSDKWorker.js','manifest.webmanifest'):
    assert (root/file).is_file(), file
for item in ET.parse(root/'sitemap.xml').getroot():
    loc = item[0].text
    parsed = urlsplit(loc)
    assert parsed.scheme == 'https' and parsed.netloc == 'flincth.com', loc
    p = root/parsed.path.lstrip('/')
    assert p.is_file() or (p/'index.html').is_file() or p.with_suffix('.html').is_file(), loc
for path in root.rglob('*'):
    if path.is_file():
        assert not any(part.startswith('.') for part in path.relative_to(root).parts), path
        assert path.name not in ('Gemfile','Gemfile.lock','CLAUDE.md','AGENTS.md','PRODUCT.md','DESIGN.md','README.md','firebase.json','firebase.preview.json'), path
        assert path.suffix not in ('.p8','.pem','.key'), path
print('Build, sitemap and publishable-file checks passed')
