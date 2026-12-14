import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('build_common48', Path(__file__).resolve().parents[1] / 'tools/build_common48.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class DistributionHoldTests(unittest.TestCase):
    def test_held_art_removed_consistently_without_mutating_authoring(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            ready = {'key': 'builtin:ready', 'render_key': 'ready'}
            held = {'key': 'builtin:held', 'render_key': 'held', 'source_info': {
                'original_artwork_rights': {'status': 'not_cleared_by_this_record'}}}
            records = {
                'subjects.json': {'subjects': [ready, held]},
                'assignments.json': {'assignments': [{'date': '2032-06-01', 'subject': held['key']},
                                                    {'date': '2032-07-01', 'subject': ready['key']}]},
                'runtime-index.json': {'dates': {'2032-06-01': {'status': 'prepared', 'subject': held, 'topic_id': 'sculpture'},
                                                '2032-07-01': {'status': 'prepared', 'subject': ready}}},
                'regional-specials.json': {'dates': {'2032-06-01': {'status': 'prepared', 'subject': held}}}}
            for name, value in records.items():
                (root / name).write_text(json.dumps(value), encoding='utf-8')
            original = {name: (root / name).read_bytes() for name in records}
            values, report = builder.distributable_catalogs(root)
            self.assertEqual(values['subjects.json']['subjects'], [ready])
            self.assertEqual(len(values['assignments.json']['assignments']), 1)
            self.assertEqual(values['runtime-index.json']['dates']['2032-06-01']['status'], 'unprepared')
            self.assertNotIn('subject', values['runtime-index.json']['dates']['2032-06-01'])
            self.assertEqual(values['regional-specials.json']['dates'], {})
            self.assertEqual(report['held_render_keys'], ['held'])
            self.assertEqual(report['withheld_dates'], ['2032-06-01'])
            self.assertEqual(original, {name: (root / name).read_bytes() for name in records})


if __name__ == '__main__':
    unittest.main()
