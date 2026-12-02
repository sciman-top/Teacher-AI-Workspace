import copy, json, os, re, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from check_plan import validate as plan, ready
from check_handoff import validate as handoff, file_hash


class PlanTest(unittest.TestCase):
    def setUp(self):
        self.tasks = json.loads((ROOT / 'plan/tasks.json').read_text(encoding='utf-8-sig'))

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
        by['M1-02']['owned_paths'] = ['runs/research/M1-02/', 'src/ir/sub/']
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_owned_paths_case_insensitive_overlap(self):
        by = {t['id']: t for t in self.tasks}
        by['M1-02']['owned_paths'].append('SRC/IR/extra.ts')
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_owned_paths_dir_without_trailing_slash_overlap(self):
        by = {t['id']: t for t in self.tasks}
        by['M1-02']['owned_paths'].append('src/ir')
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_windows_drive_and_wildcard_paths_rejected(self):
        for bad in (
            'C:/src/state/', 'src/state/*', 'src\\state\\',
            ' src/state/', 'src/state/ ', './src/state/', 'src//state/', 'src/state[0]/',
        ):
            with self.subTest(bad=bad):
                tasks_copy = copy.deepcopy(self.tasks)
                t = next(x for x in tasks_copy if x['id'] == 'M1-02')
                t['owned_paths'].append(bad)
                with self.assertRaises(ValueError):
                    plan(tasks_copy)

    def test_ignored_dir_scope_rejected(self):
        for bad_scope in ('dist/asset-pack/', '.tmp-cache/'):
            with self.subTest(bad_scope=bad_scope):
                tasks_copy = copy.deepcopy(self.tasks)
                by = {t['id']: t for t in tasks_copy}
                by['M4-01']['code_scope'] = bad_scope
                by['M4-01']['owned_paths'] = ['runs/research/M4-01/', bad_scope]
                with self.assertRaises(ValueError):
                    plan(tasks_copy)

    def test_bad_lane_or_resource(self):
        self.tasks[0]['lane'] = 'Z'
        with self.assertRaises(ValueError):
            plan(self.tasks)

    def test_blocked_required_dep_blocks_downstream(self):
        out = [t['id'] for t in ready(self.tasks, {'M0-02': 'blocked', 'M0-04': 'done'})]
        self.assertNotIn('M0-03', out)
        out_half = [t['id'] for t in ready(self.tasks, {'M0-02': 'done'})]
        self.assertNotIn('M0-03', out_half)
        out_done = [t['id'] for t in ready(self.tasks, {'M0-02': 'done', 'M0-04': 'done'})]
        self.assertIn('M0-03', out_done)

    def test_conditional_gate_on_required_downstream(self):
        base_m0 = {'M0-01': 'done', 'M0-02': 'done', 'M0-03': 'done', 'M0-04': 'done'}
        for blocking in ('pending', 'running', 'blocked'):
            with self.subTest(m0_05=blocking):
                st = dict(base_m0, **{'M0-05': blocking, 'M0-06': 'skipped'})
                self.assertNotIn('M0-07', [t['id'] for t in ready(self.tasks, st)])
        for passing in ('done', 'skipped', 'deferred'):
            with self.subTest(m0_05=passing):
                st = dict(base_m0, **{'M0-05': passing, 'M0-06': 'skipped'})
                self.assertIn('M0-07', [t['id'] for t in ready(self.tasks, st)])

        base_m1 = {t['id']: 'done' for t in self.tasks if t['wave'] < 4 and t['id'] != 'M1-06c'}
        base_m1.update({'M1-12': 'done', 'M1-13': 'done'})
        for blocking in ('pending', 'running', 'blocked'):
            with self.subTest(m1_06c=blocking):
                st = dict(base_m1, **{'M1-06c': blocking})
                self.assertNotIn('M1-14', [t['id'] for t in ready(self.tasks, st)])
        for passing in ('done', 'skipped', 'deferred'):
            with self.subTest(m1_06c=passing):
                st = dict(base_m1, **{'M1-06c': passing})
                self.assertIn('M1-14', [t['id'] for t in ready(self.tasks, st)])

    def test_conditional_chain_requires_done_prereq(self):
        base = {t['id']: 'done' for t in self.tasks if t['wave'] < 3}
        for skipped_state in ('skipped', 'deferred'):
            with self.subTest(state=skipped_state):
                st = dict(base)
                st['M0-05'] = 'skipped'
                st['M0-06'] = skipped_state
                out = [t['id'] for t in ready(self.tasks, st)]
                self.assertNotIn('M1-06c', out)
        st_done = dict(base)
        st_done['M0-05'] = 'skipped'
        st_done['M0-06'] = 'done'
        out_done = [t['id'] for t in ready(self.tasks, st_done)]
        self.assertIn('M1-06c', out_done)

    def test_tools_use_future_annotations_for_py39_compat(self):
        for rel in ('tools/check_plan.py', 'tools/check_handoff.py'):
            with self.subTest(file=rel):
                src = (ROOT / rel).read_text(encoding='utf-8')
                self.assertIn('from __future__ import annotations', src)

    def test_tasks_md_synced_with_tasks_json(self):
        by = {t['id']: t for t in self.tasks}
        md_rows = {}
        current_wave = None
        for line in (ROOT / 'plan/TASKS.md').read_text(encoding='utf-8').splitlines():
            wm = re.match(r'^## Wave (\d+)\s*$', line)
            if wm:
                current_wave = int(wm.group(1))
                continue
            if line.startswith('| M'):
                tid, lane, title, deps, res, act, cs = [c.strip() for c in line.strip('|').split('|')]
                md_rows[tid] = {
                    'wave': current_wave,
                    'lane': lane,
                    'title': title,
                    'depends_on': [] if deps == '—' else [x.strip() for x in deps.split(',')],
                    'resource': res,
                    'activation': act,
                    'code_scope': '' if cs == '—' else cs,
                }
        self.assertEqual(set(md_rows), set(by))
        for tid, row in md_rows.items():
            t = by[tid]
            for k in ('wave', 'lane', 'title', 'resource', 'activation', 'code_scope'):
                self.assertEqual(row[k], t[k], f'{tid}.{k} mismatch')
            self.assertEqual(set(row['depends_on']), set(t['depends_on']), f'{tid}.depends_on mismatch')

    def test_cli_handles_bom_status_and_non_utf8_stdout(self):
        with tempfile.TemporaryDirectory() as tmp:
            st_path = Path(tmp) / 'status.json'
            st_path.write_bytes(b'\xef\xbb\xbf' + json.dumps({'M0-01': 'done'}).encode('utf-8'))
            env = dict(os.environ, PYTHONIOENCODING='cp1252')
            proc = subprocess.run(
                [sys.executable, '-B', str(ROOT / 'tools/check_plan.py'), '--status', str(st_path)],
                capture_output=True,
                env=env,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr.decode('utf-8', errors='replace'))

    def test_skill_metadata(self):
        skills = sorted((ROOT / '.agents/skills').glob('*/SKILL.md'))
        self.assertEqual(len(skills), 6)
        name_re = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
        for p in skills:
            s = p.read_text(encoding='utf-8')
            m = re.match(r'^---\n(.*?)\n---\n', s, re.DOTALL)
            self.assertIsNotNone(m, f'missing closed frontmatter in {p}')
            fm = m.group(1)
            nm = re.search(r'^name:\s*(.+?)\s*$', fm, re.MULTILINE)
            dm = re.search(r'^description:\s*"?(.+?)"?\s*$', fm, re.MULTILINE)
            self.assertIsNotNone(nm, f'missing name in {p}')
            self.assertIsNotNone(dm, f'missing description in {p}')
            name_val = nm.group(1).strip()
            desc_val = dm.group(1).strip()
            self.assertEqual(name_val, p.parent.name)
            self.assertRegex(name_val, name_re)
            self.assertLessEqual(len(name_val), 64)
            self.assertTrue(1 <= len(desc_val) <= 1024)


class HandoffTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.data = json.loads((ROOT / 'examples/handoff.json').read_text(encoding='utf-8-sig'))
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
                with self.assertRaisesRegex(ValueError, 'rotation'):
                    handoff(self.data, self.root)

    def test_integer_rotations_remain_supported(self):
        for value in (0, 90, 180, 270):
            with self.subTest(value=value):
                self.data['items'][0]['rotation'] = value
                self.assertEqual(handoff(self.data, self.root), ['Q06-FIG01', 'Q08-FIG01'])

    def test_malformed_top_level_and_missing_keys_raise_value_error(self):
        for bad in ([], 'not-a-dict', {}, {'version': 1}, {'version': 1, 'source': 'bad', 'items': []}):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    handoff(bad, self.root)
        del self.data['items'][0]['page']
        with self.assertRaises(ValueError):
            handoff(self.data, self.root)

    def test_candidate_with_unsafe_file_or_bad_hash_rejected(self):
        (self.root / 'subdir').mkdir()
        for bad_file in ('../escape.png', '.', 'subdir/', 'subdir', ' fig.png', './fig.png'):
            with self.subTest(bad_file=bad_file):
                data = copy.deepcopy(self.data)
                data['items'][0]['file'] = bad_file
                with self.assertRaises(ValueError):
                    handoff(data, self.root)

        data = copy.deepcopy(self.data)
        data['items'][0]['file'] = None
        data['items'][0]['sha256'] = 'a' * 64
        with self.assertRaises(ValueError):
            handoff(data, self.root)

        cand = self.root / 'cand.png'
        cand.write_bytes(b'synthetic candidate')
        data = copy.deepcopy(self.data)
        data['items'][0]['file'] = 'cand.png'
        data['items'][0]['sha256'] = 'a' * 64
        with self.assertRaises(ValueError):
            handoff(data, self.root)

        data['items'][0]['sha256'] = file_hash(cand)
        self.assertEqual(handoff(data, self.root), ['Q06-FIG01', 'Q08-FIG01'])

    def test_cli_handles_bom_manifest(self):
        manifest = self.root / 'handoff.json'
        manifest.write_bytes(b'\xef\xbb\xbf' + json.dumps(self.data).encode('utf-8'))
        proc = subprocess.run(
            [sys.executable, '-B', str(ROOT / 'tools/check_handoff.py'), str(manifest)],
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr.decode('utf-8', errors='replace'))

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
