"""Read public pages and verify downloaded ZIP hashes without credentials."""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import SPECS, BASE, VERSION
expected = json.loads((ROOT/'downloads/sha256.json').read_text())
results = []
for slug in SPECS:
    page = BASE+'/tree/main/skills/'+slug
    with urllib.request.urlopen(page, timeout=30) as r:
        status = r.status
        html = r.read().decode('utf-8')
    assert SPECS[slug]['title'] in html, slug
    download = 'https://raw.githubusercontent.com/OrlyVlotConsultancy/linkedin-workflow-skills/main/downloads/'+slug+'.zip?v='+VERSION
    with urllib.request.urlopen(download, timeout=30) as r:
        data = r.read()
    assert hashlib.sha256(data).hexdigest() == expected[slug+'.zip'], slug
    results.append(dict(page=page, status=status, download_hash_matches=True))
for path, marker in [('blob/main/PRIVACY.md','Privacy'), ('blob/main/TERMS.md','Terms'), ('issues','Issues')]:
    url = BASE+'/'+path
    with urllib.request.urlopen(url,timeout=30) as r:
        body = r.read().decode('utf-8')
        assert r.status == 200 and marker in body, url
    results.append(dict(listing_url=url,status=200,content_marker=marker))
print(json.dumps(results, indent=2))
