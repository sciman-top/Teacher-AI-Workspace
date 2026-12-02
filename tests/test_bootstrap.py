import copy, json, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from check_plan import validate as plan, ready
from check_handoff import validate as handoff, file_hash


class PlanTest(unittest.TestCase):
    def setUp(self):
        self.tasks = json.loads((ROOT / 'plan/tasks.json').read_text(encoding='utf-8'))

    def test_valid(self):
        self.assertEqual(len(plan(self.tasks)), len(self.tasks))

    def test_initial(self):
        self.assertTrue(all(t['id'].startswith('M0') for t in ready(self.tasks)))

    def test_cycle(self):
        self.tasks[0]['depends_on'] = [self.tasks[0]['id']]
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            plan(self.tasks + [self.tasks[0]])

    def test_unknown(self):
        self.tasks[0]['depends_on'] = ['missing']
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_status(self):
        with self.assertRaises(ValueError):
            ready(self.tasks, {'unknown': 'done'})

    def test_scope(self):
        self.tasks[0]['write_scope'] = 'docs/'
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_wave_order_violation(self):
        self.tasks[0]['depends_on'] = ['M1-00']
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_parallel_code_scope_overlap(self):
        by = {t['id']: t for t in self.tasks}
        by['M1-02']['code_scope'] = 'src/ir/sub/'
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_bad_lane_or_resource(self):
        self.tasks[0]['lane'] = 'Z'
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_blocked_required_dep_blocks_downstream(self):
        out = [t['id'] for t in ready(self.tasks, {'M0-02': 'blocked'})]
        self.assertNotIn('M0-03', out)
        out_done = [t['id'] for t in ready(self.tasks, {'M0-02': 'done'})]
        self.assertIn('M0-03', out_done)

    def test_skill_metadata(self):
        for p in (ROOT / '.agents/skills').glob('*/SKILL.md'):
            s = p.read_text(encoding='utf-8')
            self.assertTrue(s.startswith('---\nname: ' + p.parent.name + '\n'))
            self.assertIn('description:', s)


class HandoffTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.data = json.loads((ROOT / 'examples/handoff.json').read_text(encoding='utf-8'))
        p = self.root / 'source.pdf'
        p.write_bytes(b'synthetic bytes, not a real PDF')
        self.data['source']['sha256'] = file_hash(p)

    def tearDown(self):
        self.tmp.cleanup()

    def test_candidate(self):
        self.assertEqual(handoff(self.data, self.root), ['Q06-FIG01', 'Q08-FIG01'])

    def test_version_requires_integer(self):
        for value in (True, False, 1.0, '1', None, 0, 2):
            with self.subTest(value=value):
                self.data['version'] = value
                with self.assertRaises(ValueError):
                    handoff(self.data, self.root)

    def test_rotation_requires_integer_quarter_turn(self):
        for value in (False, True, 0.0, 90.0, '90', None, -90, 360):
            with self.subTest(value=value):
                self.data['items'][0]['rotation'] = value
                with self.assertRaises(ValueError):
                    handoff(self.data, self.root)

    def test_integer_rotations_remain_supported(self):
        for value in (0, 90, 180, 270):
            with self.subTest(value=value):
                self.data['items'][0]['rotation'] = value
                self.assertEqual(handoff(self.data, self.root), ['Q06-FIG01', 'Q08-FIG01'])

    def test_unconfirmed(self):
        with self.assertRaises(ValueError):
            handoff(self.data, self.root, True)

    def test_bad_rect(self):
        self.data['items'][0]['rect'] = [0, 0, 900, 900]
        with self.assertRaises(ValueError):
            handoff(self.data, self.root)

    def test_bad_space(self):
        self.data['items'][0]['coordinate_space'] = 'unknown'
        with self.assertRaises(ValueError):
            handoff(self.data, self.root)

    def test_changed_source(self):
        (self.root / 'source.pdf').write_bytes(b'changed')
        with self.assertRaises(ValueError):
            handoff(self.data, self.root)

    def test_confirmed(self):
        p = self.root / 'figure.png'
        p.write_bytes(b'synthetic bytes, not an image')
        self.data['items'] = self.data['items'][:1]
        self.data['items'][0].update(status='confirmed', file='figure.png', sha256=file_hash(p))
        self.assertEqual(handoff(self.data, self.root, True), [])
        p.write_bytes(b'modified')
        with self.assertRaises(ValueError):
            handoff(self.data, self.root, True)

    def test_path_escape(self):
        self.data['source']['file'] = '../source.pdf'
        with self.assertRaises(ValueError):
            handoff(self.data, self.root)

    def test_missing_confirmed(self):
        self.data['items'][0]['status'] = 'confirmed'
        with self.assertRaises(ValueError):
            handoff(self.data, self.root)

    def test_duplicate(self):
        self.data['items'].append(copy.deepcopy(self.data['items'][0]))
        with self.assertRaises(ValueError):
            handoff(self.data, self.root)


if __name__ == '__main__':
    unittest.main()
