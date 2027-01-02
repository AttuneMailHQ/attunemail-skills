"""Run offline with python3 -IB scripts/test_guides.py."""
import unittest
from pathlib import Path
from runpy import run_path

sources = run_path(str(Path(__file__).with_name('package_skill.py')))['sources']

class ProductHelp(unittest.TestCase):
    def test_evaluation_topics(self):
        package = sources()
        entry = package['attunemail-email-editor/SKILL.md'].decode()
        for slug in ('workflow-templates', 'email-editor', 'deal-stages',
                     'crm-sync', 'shared-inbox-setup', 'inbox-workflows'):
            ref = f'references/{slug}.md'
            self.assertIn(f']({ref})', entry)
            guide = package[f'attunemail-email-editor/{ref}'].decode()
            self.assertIn(f'https://www.attunemail.com/docs/{slug}#', guide)
        self.assertIn('fictional', entry)
        self.assertIn('three days', package['attunemail-email-editor/references/workflow-templates.md'].decode())

if __name__ == '__main__':
    unittest.main()
