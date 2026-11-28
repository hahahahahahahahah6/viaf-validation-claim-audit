import json
from pathlib import Path
import tempfile
import unittest
from viaf_validation_claim_audit.audit import audit, claims, evidence, main, prose
from viaf_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate viaf\n```')), (False, False))

    def test_routes(self):
        routes = ['import idutils\nidutils.is_viaf(x)', 'import idutils as iu\niu.is_viaf(x)', 'from idutils import is_viaf as check\ncheck(x)', 'from idutils import is_viaf\nis_viaf(x)', 'result = factory()\nresult.validate_viaf(x)']
        for name in GENERIC:
            routes.extend(['obj.' + name + '(x)', 'from other import ' + name + ' as check\ncheck(x)'])
        for source in routes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))

    def test_non_evidence(self):
        cases = ['import idutils', 'from idutils import *\nis_viaf(x)', 'import idutils.is_viaf\nidutils.is_viaf(x)', 'is_viaf(x)', 'obj.is_viaf(x)', 'validate_viaf(x)', 'import idutils\nidutils.normalize_pid(x, "viaf")', 'import idutils\nidutils.normalize_viaf(x)', 'import idutils\nidutils.to_url(x, "viaf")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.viaf_regexp.match(x)', 'import viaf\nviaf.client(x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.ean.validate(x)', 'import re\nre.match("viaf:", x)', 'import re\nre.search("viaf:", x)', 'import re\nre.fullmatch("viaf:", x)', 'import subprocess\nsubprocess.run(["checker", x])', 'viaf', 'to_url(x)', 'detect_identifier_schemes(x)', 'normalize_pid(x)', 'viaf_regexp(x)', 'obj.viaf(x)', 'obj.to_url(x)', 'obj.detect_identifier_schemes(x)', 'obj.normalize_pid(x)', 'obj.viaf_regexp(x)', 'obj.validate_viaf', '# validate viaf', 'x.isdigit()', 'x.startswith("viaf:")', 'len(x)', '"validate viaf"', 'from idutils import is_viaf\nis_viaf = x\nis_viaf(x)', 'import idutils\nwith x as idutils: pass\nidutils.is_viaf(x)', 'def validate_viaf(x): pass\nobj.validate_viaf(x)', 'broken (']
        cases += ['import idutils\nidutils.is_' + n + '(x)' for n in ('handle doi ror ark urn orcid isni istc cstr wikidata openalex gnd hal swh rrid pmid pmcid arxiv ean email url').split()]
        for source in cases:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate viaf')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_a.py').write_text('import idutils\nidutils.is_viaf(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'a.py').write_text('import idutils\nidutils.is_viaf(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('no viaf validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            self.assertFalse(audit(root, ['a.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(['audit', d, '--json']), 0)
            self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 0)
            self.assertEqual(main(['audit', d + '/missing']), 1)

    def test_self_audit(self):
        root = Path(__file__).resolve().parents[1]
        self.assertFalse(audit(root)['findings'])
        text = prose((root / 'README.md').read_text())
        self.assertEqual(claims(text), (False, False))
        for value in ('viaf-validation-claim-audit', 'documented-viaf-validation-claim-false', 'documented-no-viaf-validation-claim-false', 'the phrase', 'a tool that'):
            self.assertNotIn(value, text)
