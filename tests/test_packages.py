import json
import tempfile
import unittest
import zipfile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.create_workbook import create
from build import SPECS, SCHEMA

class Packages(unittest.TestCase):
    def test_standalone_archives_and_references(self):
        for slug in SPECS:
            with self.subTest(slug=slug), zipfile.ZipFile(ROOT / 'downloads' / (slug+'.zip')) as z:
                names = z.namelist()
                self.assertIsNone(z.testzip())
                self.assertTrue(all(n.startswith(slug+'/') and '..' not in Path(n).parts for n in names))
                for rel in ['SKILL.md', 'references/workbook.md', 'references/operating.md', 'assets/workbook-schema.json', 'scripts/create_workbook.py', 'agents/openai.yaml', 'LICENSE']:
                    self.assertIn(slug+'/'+rel, names)
                self.assertEqual(json.loads(z.read(slug+'/assets/workbook-schema.json')), SCHEMA)
                for name in names:
                    content = z.read(name).decode('utf-8')
                    for forbidden in ['C:\\Users\\', 'linkedin_command', 'capture_hash', 'C-AI-2026-01', 'shiny-mud-90098036']:
                        self.assertNotIn(forbidden, content)

    def test_blank_workbook_preserves_contract_and_validation(self):
        from openpyxl import load_workbook
        with tempfile.TemporaryDirectory() as d:
            path = create(Path(d)/'blank.xlsx', SCHEMA)
            wb = load_workbook(path)
            self.assertEqual(wb.sheetnames, list(SCHEMA['tabs']))
            for name, headers in SCHEMA['tabs'].items():
                self.assertEqual([c.value for c in wb[name][1]], headers)
                self.assertEqual(wb[name].freeze_panes, 'A2')
                if name != 'Settings':
                    self.assertEqual(wb[name].max_row, 2)
                    self.assertTrue(all(c.value is None for c in wb[name][2]))
            settings = {r[0]:r[1] for r in wb['Settings'].iter_rows(min_row=2, values_only=True)}
            self.assertEqual(settings['execution_mode'], 'manual')
            self.assertIsNone(settings['account_url'])
            self.assertEqual(len(wb['Actions'].data_validations.dataValidation), 1)
            self.assertIn('dispatching', wb['Actions'].data_validations.dataValidation[0].formula1)
            original = path.read_bytes()
            with self.assertRaises(FileExistsError):
                create(path, SCHEMA)
            self.assertEqual(path.read_bytes(), original)

    def test_future_schema_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                create(Path(d)/'future.xlsx', dict(SCHEMA, version=2))

if __name__ == '__main__':
    unittest.main()
