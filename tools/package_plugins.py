"""Build skills-only ChatGPT draft packages; not a public submission claim.

Run after build.py. Publisher verification, country targeting and icons are
tracked separately in publication-readiness.json until actually completed.
"""
import json
import sys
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
    output = ROOT/'downloads'/'plugins'
    output.mkdir(parents=True, exist_ok=True)
    inventory = []
    for slug, spec in SPECS.items():
        title, subtitle = TITLES[slug]
        assert len(title) <= 30 and len(subtitle) <= 30
        interface = {
            'displayName': title, 'shortDescription': subtitle,
            'longDescription': spec['value'] + ' Uses your own private Google Sheet. Ordinary LinkedIn only; Sales Navigator is not required. Manual preparation is the initial mode; external execution depends on your tools and permissions. LinkedIn prohibits third-party website automation. No publisher CRM or hosted data collection.',
            'developerName': 'Orly Vlot', 'category': 'Productivity',
            'capabilities': [],
            'logo': 'assets/suite-icon.png',
            'composerIcon': 'assets/suite-icon.png',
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
            'author':{'name':'Orly Vlot'}, 'license':'MIT', 'homepage':interface['websiteURL'],
            'repository':BASE,
            'extensions':{'com.openai':{
                'interface':interface,
                'review':{'prompts':[spec['example']], 'commerce':False},
                'publication':{'release_notes':'Initial portable skills-only release with private workbook administration and action recovery.'},
            }},
        }
        archive = output/(slug+'-plugin.zip')
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('plugin.json',json.dumps(manifest,indent=2))
            z.write(ROOT/'LICENSE','LICENSE')
            z.write(ROOT/'assets'/'suite-icon.png','assets/suite-icon.png')
            for f in sorted((ROOT/'skills'/slug).rglob('*')):
                if f.is_file() and '__pycache__' not in f.parts:
                    z.write(f, 'skills/'+slug+'/'+f.relative_to(ROOT/'skills'/slug).as_posix())
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
            assert json.loads(z.read('plugin.json')) == manifest
        inventory.append(archive.name)
    readiness = {'packages':inventory, 'state':'draft_not_submission_ready',
                 'public_directory_listings':False,
                 'remaining':['Verify publisher identity and country targeting with creator',
                              'Verify all listing URL content without login',
                              'Validate saved portal metadata and complete user-only attestations',
                              'Obtain and verify actual public publication status']}
    (ROOT/'publication-readiness.json').write_text(json.dumps(readiness,indent=2)+'\n')
    print(json.dumps(readiness))

if __name__ == '__main__':
    main()
