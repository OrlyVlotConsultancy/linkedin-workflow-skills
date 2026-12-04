"""Inspect the actual standalone ZIPs; no network or private input files."""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import urlparse
import yaml
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from build import SPECS, VERSION

def main():
    result=[]
    common={}
    forbidden=re.compile(r'(?i)C:\\Users\\|linkedin_command|C-AI-2026-01|orlyvlot\.nl|journeyconsultancy\.nl|praktijknetwerk\.nl|logopedistenconsultancy\.nl|workers\.dev|docs\.google\.com/(?:document|spreadsheets)/d/|shiny-mud|Neon|Cloudflare|AI-training offer')
    email=re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
    for slug in SPECS:
        with zipfile.ZipFile(ROOT/'downloads'/(slug+'.zip')) as z:
            assert z.testzip() is None
            names=z.namelist()
            for name in names:
                assert name.startswith(slug+'/') and '..' not in Path(name).parts
                data=z.read(name).decode('utf-8')
                assert not forbidden.search(data), 'Private-specific content in '+name
                assert not email.search(data), 'Embedded email address in '+name
                for url in re.findall(r'https?://[^\s<>"\)]+',data):
                    host=urlparse(url).hostname
                    assert host in {'github.com','www.linkedin.com','www.w3.org'}, 'Unexpected embedded endpoint in '+name
            ui=yaml.safe_load(z.read(slug+'/agents/openai.yaml'))['interface']
            for field in ['icon_small','icon_large']:
                assert slug+'/'+ui[field] in names
            for rel in ['references/workbook.md','references/operating.md','references/onboarding.md','assets/workbook-schema.json']:
                digest=hashlib.sha256(z.read(slug+'/'+rel)).hexdigest()
                if rel in common: assert common[rel]==digest, 'Cross-skill contract drift'
                common[rel]=digest
            wb=z.read(slug+'/references/workbook.md').decode()
            op=z.read(slug+'/references/operating.md').decode()
            assert '## Prove that the workbook is being used' in wb
            assert '## Portable and low-maintenance operation' in op
            onboarding=z.read(slug+'/references/onboarding.md').decode()
            assert '## Connect the user' in onboarding and '## Enable a supported browser' in onboarding
            assert '## Help with LinkedIn sign-in' in onboarding
            assert 'references/onboarding.md' in z.read(slug+'/SKILL.md').decode()
            result.append({'skill':slug,'archive_files':len(names),'private_content_scan':'passed','icon_references_resolve':True,'shared_contract_matches':True})
    report={'version':VERSION,'checked_on':'2026-12-04','standalone_archives':result,'limitations':['Checks package content and shared contract; does not execute LinkedIn actions or guarantee every host integration','Public author/repository attribution and requested visual branding are intentional']}
    (ROOT/'release-audit.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))

if __name__=='__main__':main()
