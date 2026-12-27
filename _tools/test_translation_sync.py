#!/usr/bin/env python3
"""Tests for translation_sync.py (stdlib, temp folders, no network).
  python3 _tools/test_translation_sync.py"""
import json, sys, tempfile, unittest
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import translation_sync as ts

PAGE = """<!doctype html><html lang="{lang}"><head><title>{title}</title>
<meta name="description" content="A cozy &amp; calm sim.">
<meta property="og:title" content="{title}"><meta property="og:url" content="https://example.com/">
<script type="application/ld+json">{{"@type": "SoftwareApplication", "description": "Grow it.",
 "featureList": ["Seasons", "Buyers"], "url": "https://example.com/"}}</script>
<script type="application/ld+json">{{"@type": "FAQPage", "mainEntity": [{{"@type": "Question", "name": "Is it free?",
 "acceptedAnswer": {{"@type": "Answer", "text": "Yes."}}}}]}}</script>
<style>body {{ color: red }}</style></head>
<body><h1>Vineyard   Sim</h1><p>Time the <em>harvest</em>.</p><script>var x = "not text";</script>
<span aria-hidden="true">&#9670;</span><details><summary>Is it free?</summary><p>Yes.</p></details></body></html>"""


def site(tmp, title='Vineyard Sim'):
    d = Path(tmp) / 'apps' / 'demo'; d.mkdir(parents=True, exist_ok=True); (Path(tmp) / '_tools').mkdir(exist_ok=True)
    (d / 'index.html').write_text(PAGE.format(lang='en', title=title))
    for loc in ts.LOCS: (d / f'index.{loc}.html').write_text(PAGE.format(lang=loc, title='Viñedo'))
    return d


def fails(root):
    return [line for level, line in ts.check(root, ['demo']) if level == 'FAIL']


class T(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(); self.root = self._tmp.name; self.d = site(self.root)

    def tearDown(self):
        self._tmp.cleanup()

    def test_segments(self):
        segs = ts.segments((self.d / 'index.html').read_text())
        self.assertIn(('title', 'Vineyard Sim'), segs)
        self.assertIn(('description', 'A cozy & calm sim.'), segs)
        self.assertIn(('body', 'Vineyard Sim'), segs)          # whitespace normalised
        self.assertIn(('body', 'Time the harvest.'), segs)     # inline tags do not split a segment
        self.assertIn(('featureList', 'Buyers'), segs)
        self.assertIn(('FAQ question', 'Is it free?'), segs)
        self.assertIn(('FAQ answer', 'Yes.'), segs)
        text = ' '.join(t for _, t in segs)
        for leftover in ('http', 'not text', 'color', '◆'): self.assertNotIn(leftover, text)

    def test_in_sync_passes(self):
        ts.stamp(self.root, ['demo'], ['index'], today='2026-12-11')
        out = ts.check(self.root, ['demo'])
        self.assertEqual(out, [('', 'demo: index 9/9 in sync (stamped 2026-12-11)')])

    def test_english_title_change_fails_and_names_segment(self):
        ts.stamp(self.root, ['demo'], ['index'], today='2026-12-11')
        (self.d / 'index.html').write_text(PAGE.format(lang='en', title='Vineyard Sim: Wine Tycoon'))
        out = ts.check(self.root, ['demo'])
        f = [line for level, line in out if level == 'FAIL']
        self.assertEqual(len(f), 9)
        self.assertIn('demo/index.es.html: English changed since es was synced on 2026-12-11', f)
        info = '\n'.join(line for level, line in out if level == '')
        self.assertIn('title: Vineyard Sim: Wine Tycoon', info)
        self.assertIn('og:title: Vineyard Sim: Wine Tycoon', info)
        self.assertIn('new or changed: 2, removed: 2', info)

    def test_stamp_clears_it(self):
        ts.stamp(self.root, ['demo'], ['index'], today='2026-12-11')
        (self.d / 'index.html').write_text(PAGE.format(lang='en', title='Vineyard Sim: Wine Tycoon'))
        self.assertEqual(len(fails(self.root)), 9)
        ts.stamp(self.root, ['demo'], ['index'], locs=['es'], today='2026-12-12')
        self.assertEqual(len(fails(self.root)), 8)
        ts.stamp(self.root, ['demo'], ['index'], today='2026-12-12')
        self.assertEqual(fails(self.root), [])

    def test_unstamped_warns_without_failing(self):
        (self.d / 'privacy.html').write_text(PAGE.format(lang='en', title='Privacy'))
        (self.d / 'privacy.es.html').write_text(PAGE.format(lang='es', title='Privacidad'))
        ts.stamp(self.root, ['demo'], ['index'], today='2026-12-11')
        out = ts.check(self.root, ['demo'])
        self.assertEqual(fails(self.root), [])
        self.assertIn(('WARN', 'demo/privacy: never synced with the English page: es'), out)

    def test_guide_page_is_found_checked_and_stamped(self):
        self.assertEqual(ts.pages_of(self.root, 'demo'), ['index', 'privacy'])
        (self.d / 'guide.html').write_text(PAGE.format(lang='en', title='Guide'))
        self.assertEqual(ts.pages_of(self.root, 'demo'), ['index', 'privacy'])          # no translation yet
        (self.d / 'guide.zh-Hans.html').write_text(PAGE.format(lang='zh-Hans', title='指南'))
        self.assertEqual(ts.pages_of(self.root, 'demo'), ['index', 'privacy', 'guide'])
        ts.stamp(self.root, ['demo'], today='2026-12-27')
        self.assertEqual(fails(self.root), [])
        (self.d / 'guide.html').write_text(PAGE.format(lang='en', title='Guide, new'))
        self.assertEqual(fails(self.root), ['demo/guide.zh-Hans.html: English changed since zh-Hans was synced on 2026-12-27'])

    def test_snapshot_pruning(self):
        state_file = Path(self.root) / ts.STATE
        ts.stamp(self.root, ['demo'], ['index'], today='2026-12-11')
        first = json.loads(state_file.read_text())['snapshots']
        self.assertEqual(len(first), 1)
        (self.d / 'index.html').write_text(PAGE.format(lang='en', title='New title'))
        ts.stamp(self.root, ['demo'], ['index'], locs=['de'], today='2026-12-12')
        self.assertEqual(len(json.loads(state_file.read_text())['snapshots']), 2)   # old one still used by eight locales
        ts.stamp(self.root, ['demo'], ['index'], today='2026-12-12')
        state = json.loads(state_file.read_text())
        self.assertEqual(len(state['snapshots']), 1)
        self.assertNotEqual(set(state['snapshots']), set(first))
        self.assertEqual({s['snapshot'] for s in state['pages']['demo/index'].values()}, set(state['snapshots']))


if __name__ == '__main__':
    unittest.main(verbosity=2)
