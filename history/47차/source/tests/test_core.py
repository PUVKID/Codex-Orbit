"""지침 적용과 제한된 로컬 읽기의 실패 경로 검사."""
import hashlib
import json
import os
import subprocess
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from core import InstructionStore, read_jsonl_tail, session_titles, clamp_position


class InstructionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.target = self.root / 'AGENTS.md'
        self.original = b'\xef\xbb\xbf# original\r\nkeep bytes\r\n'
        self.target.write_bytes(self.original)
        self.store = InstructionStore(self.root / 'data')

    def test_apply_preserves_prefix_and_restores_exact_bytes(self):
        plan = self.store.preview(self.target, '# 새 지침\n한국어')
        self.assertEqual(self.target.read_bytes(), self.original)
        receipt = self.store.apply(plan)
        self.assertTrue(self.target.read_bytes().startswith(self.original))
        self.assertIn('한국어', self.target.read_text(encoding='utf-8'))
        self.store.restore(receipt)
        self.assertEqual(self.target.read_bytes(), self.original)

    def test_replace_managed_block_without_duplicate(self):
        self.store.apply(self.store.preview(self.target, '첫 지침'))
        self.store.apply(self.store.preview(self.target, '다음 지침'))
        text = self.target.read_text(encoding='utf-8')
        self.assertEqual(text.count('<!-- CODEX-ORBIT:BEGIN -->'), 1)
        self.assertNotIn('첫 지침', text)
        self.assertIn('다음 지침', text)

    def test_concurrent_change_refused(self):
        plan = self.store.preview(self.target, '새 내용')
        self.target.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, '변경'):
            self.store.apply(plan)
        self.assertEqual(self.target.read_bytes(), b'changed')

    def test_restore_refuses_changes_and_tampered_backup(self):
        receipt = self.store.apply(self.store.preview(self.target, '새 내용'))
        self.target.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, '변경'):
            self.store.restore(receipt)
        self.target.write_bytes(receipt['applied_bytes'])
        Path(receipt['backup']).write_bytes(b'tampered')
        with self.assertRaisesRegex(ValueError, '백업'):
            self.store.restore(receipt)

    def test_new_file_restore_removes_created_file(self):
        self.target.unlink()
        receipt = self.store.apply(self.store.preview(self.target, '새 내용'))
        self.store.restore(receipt)
        self.assertFalse(self.target.exists())

    def test_invalid_utf8_and_non_agents_target_refused(self):
        self.target.write_bytes(b'\xff')
        with self.assertRaises(UnicodeError):
            self.store.preview(self.target, '새 내용')
        with self.assertRaisesRegex(ValueError, 'AGENTS'):
            self.store.preview(self.root / 'config.toml', '새 내용')

    def test_marker_in_content_and_malformed_target_refused(self):
        with self.assertRaisesRegex(ValueError, '관리구역'):
            self.store.preview(self.target, '<!-- CODEX-ORBIT:BEGIN -->')
        self.target.write_text('<!-- CODEX-ORBIT:BEGIN -->', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, '관리구역'):
            self.store.preview(self.target, '새 내용')

    def test_symlink_target_refused(self):
        link = self.root / 'linked'
        try:
            link.symlink_to(self.root, target_is_directory=True)
        except OSError:
            self.skipTest('현재 Windows 권한에서 심볼릭 링크 생성 불가')
        with self.assertRaisesRegex(ValueError, '링크|재분석'):
            self.store.preview(link / 'AGENTS.md', '새 내용')

    @unittest.skipUnless(os.name == 'nt', 'Windows 정션 검사')
    def test_windows_junction_ancestor_refused(self):
        link = self.root / 'junction'
        result = subprocess.run(['cmd.exe', '/d', '/c', 'mklink', '/J', str(link), str(self.root)], capture_output=True)
        self.assertEqual(result.returncode, 0, repr(result.stderr))
        try:
            with self.assertRaisesRegex(ValueError, '링크|재분석'):
                self.store.preview(link / 'AGENTS.md', '새 내용')
        finally:
            link.rmdir()


class ReadTests(unittest.TestCase):
    def test_lf_only_invalid_middle_and_partial_tail(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name) / 'log.jsonl'
            path.write_bytes(b'{bad}\n' + json.dumps({'text': '가\u0085나'}, ensure_ascii=False).encode('utf-8') + b'\n{"partial":')
            rows, problems = read_jsonl_tail(path)
            self.assertEqual(rows, [{'text': '가\u0085나'}])
            self.assertTrue(problems)

    def test_titles_use_confirmed_field_and_bounded_tail(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name) / 'session_index.jsonl'
            path.write_text('{"id":"a","thread_name":"첫 제목"}\n{"id":"a","thread_name":"다음 제목"}\n', encoding='utf-8')
            self.assertEqual(session_titles(path), {'a': '다음 제목'})
            rows, _ = read_jsonl_tail(path, max_records=1)
            self.assertEqual(len(rows), 1)

    def test_screen_position_keeps_visible_or_recovers(self):
        screens = [(0, 0, 1920, 1080), (-1280, 0, 1280, 1024)]
        self.assertEqual(clamp_position((-1000, 500), screens, 140), (-1000, 500))
        self.assertEqual(clamp_position((9000, 9000), screens, 140), (24, 24))


if __name__ == '__main__':
    unittest.main()
