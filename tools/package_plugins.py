"""Build skills-only ChatGPT draft packages; not a public submission claim.

Run after build.py. Publisher verification and country targeting are
tracked separately in publication-readiness.json until actually completed.
"""
import json
import sys
import struct
import zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import SPECS, BASE, VERSION

TITLES = {
    'linkedin-network-builder': ('LinkedIn Network Builder', 'Organize relevant connections'),
    'linkedin-contact-researcher': ('LinkedIn Contact Researcher', 'Research professional contacts'),
    'linkedin-conversation-assistant': ('LinkedIn Conversations', 'Personal messages with context'),
    'linkedin-feed-assistant': ('LinkedIn Feed Assistant', 'Thoughtful feed engagement'),
}

def main():
    publication_config = json.loads((ROOT/'publication-config.json').read_text())
    publisher = publication_config['publisher_name']
    countries = publication_config['countries']
    assert publisher == 'Orly Vlot'
    assert len(countries) == len(set(countries)) == 27
    assert all(len(code) == 2 and code.isupper() for code in countries)
    icon = (ROOT/'assets'/'suite-icon.png').read_bytes()
    assert icon[:8] == b'\x89PNG\r\n\x1a\n'
    width, height = struct.unpack('>II', icon[16:24])
    assert 256 <= width <= 4096 and width == height and len(icon) <= 5*1024*1024
    output = ROOT/'downloads'/'plugins'
    output.mkdir(parents=True, exist_ok=True)
    inventory = []
    for slug, spec in SPECS.items():
        title, subtitle = TITLES[slug]
        assert len(title) <= 30 and len(subtitle) <= 30
        interface = {
            'displayName': title, 'shortDescription': subtitle,
            'longDescription': spec['value'] + ' Uses your own private Google Sheet. Ordinary LinkedIn only; Sales Navigator is not required. Manual preparation is the initial mode; external execution depends on your tools and permissions. LinkedIn prohibits third-party website automation. No publisher CRM or hosted data collection.',
            'developerName': publisher, 'category': 'Productivity',
            'capabilities': [],
            'logo': 'assets/skill-icon.png',
            'composerIcon': 'assets/skill-icon.png',
            'defaultPrompt': 'Set up my private LinkedIn workspace and help me '+{
                'linkedin-network-builder':'prepare relevant connection invitations.',
                'linkedin-contact-researcher':'research selected professional contacts.',
                'linkedin-conversation-assistant':'prepare personal messages with context.',
                'linkedin-feed-assistant':'review relevant posts and draft useful comments.',
            }[slug],
            'websiteURL': BASE+'/tree/main/skills/'+slug,
            'supportURL': BASE+'/issues',
            'privacyPolicyURL': BASE+'/blob/main/PRIVACY.md',
            'termsOfServiceURL': BASE+'/blob/main/TERMS.md',
        }
        assert len(interface['defaultPrompt']) <= 128
        manifest = {
            '$schema':'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json',
            'name':slug, 'version':VERSION, 'description':spec['value'],
            'author':{'name':publisher}, 'license':'MIT', 'homepage':interface['websiteURL'],
            'repository':BASE,
            'extensions':{'com.openai':{
                'interface':interface,
                'review':{'prompts':[spec['example']], 'commerce':False},
                'publication':{'release_notes':'Initial portable skills-only release with private workbook administration and action recovery.', 'countries':countries},
            }},
        }
        archive = output/(slug+'-plugin.zip')
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('plugin.json',json.dumps(manifest,indent=2))
            z.write(ROOT/'LICENSE','LICENSE')
            skill_icon = (ROOT/'assets'/'journey'/slug/'journey-icon.png').read_bytes()
            z.writestr('assets/skill-icon.png', skill_icon)
            for f in sorted((ROOT/'skills'/slug).rglob('*')):
                if f.is_file() and '__pycache__' not in f.parts:
                    z.write(f, 'skills/'+slug+'/'+f.relative_to(ROOT/'skills'/slug).as_posix())
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
            assert json.loads(z.read('plugin.json')) == manifest
            assert z.read(interface['logo']) == skill_icon
            assert z.read(interface['composerIcon']) == skill_icon
        inventory.append(archive.name)
    readiness = {'packages':inventory, 'state':'draft_not_submission_ready',
                 'public_directory_listings':False,
                 'publisher_name':publisher, 'country_scope':'EU',
                 'remaining':['Verify Orly Vlot publisher identity and EU targeting in saved portal draft',
                              'Verify all listing URL content without login',
                              'Validate saved portal metadata and complete user-only attestations',
                              'Obtain and verify actual public publication status']}
    evidence_path = ROOT/'publication-evidence.json'
    if evidence_path.exists():
        evidence = json.loads(evidence_path.read_text())
        if evidence.get('version') == VERSION and evidence.get('listing_policy_and_support_urls'):
            readiness['remaining'].remove('Verify all listing URL content without login')
    if not publication_config.get('official_directory_requested', True):
        readiness['state'] = 'official_directory_not_requested'
        readiness['draft_requirements_if_requested'] = readiness.pop('remaining')
        readiness['remaining'] = []
    (ROOT/'publication-readiness.json').write_text(json.dumps(readiness,indent=2)+'\n')
    print(json.dumps(readiness))

if __name__ == '__main__':
    main()
