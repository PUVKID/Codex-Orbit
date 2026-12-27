# Full comparison

[Index](README.md) · [Previous](part-059.md)

```diff
-        values=(self.model_previous,self.model_current,self.effort_previous,self.effort_current)
+        speed_visible=hasattr(self,'speed_previous') and not self.speed_previous.isHidden()
+        values=(self.model_previous,self.model_current,self.effort_previous,self.effort_current)+((self.speed_previous,self.speed_current) if speed_visible else ())
         value_width=max(label.fontMetrics().horizontalAdvance(label.text())+label.contentsMargins().left()+16 for label in values)
         columns=2 if self.comparison.width()>=2*value_width+116 else 1
-        if columns==self.comparison_columns:return
+        if hasattr(self,'speed_previous'):
+            self.speed_caption.setText(tr('패스트 모드','Fast mode'))
+            if not hasattr(self,'speed_caption_current'):self.speed_caption_current=QLabel()
+            self.speed_caption_current.setText(tr('패스트 모드','Fast mode'))
+            self.speed_caption_current.setWordWrap(True);self.speed_caption_current.setMaximumWidth(68)
+        signature=(columns,speed_visible)
+        if signature==getattr(self,'comparison_layout_signature',None):return
+        self.comparison_layout_signature=signature
         self.comparison_columns=columns;grid=self.comparison_grid
         while grid.count():grid.takeAt(0)
         self.comparison_arrow.setVisible(columns==2)
         for label in (self.comparison_model_current,self.comparison_effort_current):label.setVisible(columns==1)
+        if hasattr(self,'speed_previous'):
+            self.speed_caption_current.setVisible(speed_visible and columns==1)
         if columns==2:
             for widget,row,column in [(self.comparison_previous,0,1),(self.comparison_arrow,0,2),(self.comparison_current,0,3),
                 (self.comparison_model,1,0),(self.model_previous,1,1),(self.model_current,1,3),
                 (self.comparison_effort,2,0),(self.effort_previous,2,1),(self.effort_current,2,3)]:grid.addWidget(widget,row,column)
+            if speed_visible:
+                for column,widget in ((0,self.speed_caption),(1,self.speed_previous),(3,self.speed_current)):grid.addWidget(widget,3,column)
         else:
             for offset,heading,model_caption,effort_caption,model,effort in [
                 (0,self.comparison_previous,self.comparison_model,self.comparison_effort,self.model_previous,self.effort_previous),
-                (3,self.comparison_current,self.comparison_model_current,self.comparison_effort_current,self.model_current,self.effort_current)]:
+                (4 if speed_visible else 3,self.comparison_current,self.comparison_model_current,self.comparison_effort_current,self.model_current,self.effort_current)]:
                 grid.addWidget(heading,offset,1,1,3)
                 grid.addWidget(model_caption,offset+1,0);grid.addWidget(model,offset+1,1,1,3)
                 grid.addWidget(effort_caption,offset+2,0);grid.addWidget(effort,offset+2,1,1,3)
+            if speed_visible:
+                grid.addWidget(self.speed_caption,3,0);grid.addWidget(self.speed_previous,3,1,1,3)
+                grid.addWidget(self.speed_caption_current,7,0);grid.addWidget(self.speed_current,7,1,1,3)
 
     def _copy(self):
         event = self._selected()
@@ -412,7 +485,7 @@
         self.tabs.setTabText(0, tr('기록 탐색', 'History explorer'))
         self.tabs.setTabText(1, tr('알림 설정', 'Notification settings'))
         self.search.setPlaceholderText(tr('제목·모델·이유·작업 통합 검색', 'Search title, model, reason and task'))
-        for combo, values in ((self.kind, [('all', '모든 종류', 'All kinds'), ('model', '모델 변경', 'Model changes'), ('effort', '추론 강도 변경', 'Effort changes'), ('resumed', '작업 재개', 'Resumed tasks')]),
+        for combo, values in ((self.kind, [('all', '모든 종류', 'All kinds'), ('model', '모델 변경', 'Model changes'), ('effort', '추론 강도 변경', 'Effort changes'), ('resumed', '작업 재개', 'Resumed tasks'),('speed','패스트 모드','Fast mode')]),
                               (self.period, [('all', '전체 기간', 'All dates'), ('today', '오늘', 'Today'), ('week', '최근 7일', 'Last 7 days')]),
                               (self.order, [('newest', '최신순', 'Newest first'), ('oldest', '오래된순', 'Oldest first')])):
             selected = combo.currentData()
--- before/tests/test_distribution_hold48.py
+++ after/tests/test_distribution_hold48.py
@@ -0,0 +1,41 @@
+import importlib.util
+import json
+from pathlib import Path
+import tempfile
+import unittest
+
+spec = importlib.util.spec_from_file_location('build_common48', Path(__file__).resolve().parents[1] / 'tools/build_common48.py')
+builder = importlib.util.module_from_spec(spec)
+spec.loader.exec_module(builder)
+
+
+class DistributionHoldTests(unittest.TestCase):
+    def test_held_art_removed_consistently_without_mutating_authoring(self):
+        with tempfile.TemporaryDirectory() as temp:
+            root = Path(temp)
+            ready = {'key': 'builtin:ready', 'render_key': 'ready'}
+            held = {'key': 'builtin:held', 'render_key': 'held', 'source_info': {
+                'original_artwork_rights': {'status': 'not_cleared_by_this_record'}}}
+            records = {
+                'subjects.json': {'subjects': [ready, held]},
+                'assignments.json': {'assignments': [{'date': '2032-06-01', 'subject': held['key']},
+                                                    {'date': '2032-07-01', 'subject': ready['key']}]},
+                'runtime-index.json': {'dates': {'2032-06-01': {'status': 'prepared', 'subject': held, 'topic_id': 'sculpture'},
+                                                '2032-07-01': {'status': 'prepared', 'subject': ready}}},
+                'regional-specials.json': {'dates': {'2032-06-01': {'status': 'prepared', 'subject': held}}}}
+            for name, value in records.items():
+                (root / name).write_text(json.dumps(value), encoding='utf-8')
+            original = {name: (root / name).read_bytes() for name in records}
+            values, report = builder.distributable_catalogs(root)
+            self.assertEqual(values['subjects.json']['subjects'], [ready])
+            self.assertEqual(len(values['assignments.json']['assignments']), 1)
+            self.assertEqual(values['runtime-index.json']['dates']['2032-06-01']['status'], 'unprepared')
+            self.assertNotIn('subject', values['runtime-index.json']['dates']['2032-06-01'])
+            self.assertEqual(values['regional-specials.json']['dates'], {})
+            self.assertEqual(report['held_render_keys'], ['held'])
+            self.assertEqual(report['withheld_dates'], ['2032-06-01'])
+            self.assertEqual(original, {name: (root / name).read_bytes() for name in records})
+
+
+if __name__ == '__main__':
+    unittest.main()
--- before/tests/test_live_backlog49.py
+++ after/tests/test_live_backlog49.py
@@ -0,0 +1,50 @@
+"""An oversized/incomplete message must not trap new native speed changes."""
+import json,sys,tempfile,unittest
+from pathlib import Path
+sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
+from notifier import Watcher
+def setting(tier):
+    return {'type':'event_msg','payload':{'type':'thread_settings_applied','thread_id':'sample',
+        'thread_settings':{'model':'gpt-6.1-sol','reasoning_effort':'medium','service_tier':tier}}}
+class BacklogTests(unittest.TestCase):
+    def test_previous_setting_outside_tail_is_not_lost(self):
+        with tempfile.TemporaryDirectory() as directory:
+            root=Path(directory);sessions=root/'sessions';sessions.mkdir();path=sessions/'sample.jsonl'
+            rows=[{'type':'session_meta','payload':{'id':'sample'}},setting('default')]
+            rows.extend({'type':'padding','payload':{'text':'x'*100000}} for _ in range(40))
+            path.write_text(''.join(json.dumps(row)+'\n' for row in rows),encoding='utf-8')
+            sent=[];watcher=Watcher(sessions,root/'work',sent.append);watcher.poll()
+            self.assertEqual(watcher.state['speeds']['sample'],'default')
+            with path.open('a',encoding='utf-8') as handle:handle.write(json.dumps(setting('priority'))+'\n')
+            watcher.poll()
+            self.assertEqual([(e['speed_before'],e['speed_after']) for e in sent],[('default','priority')])
+            for _ in range(12):watcher.poll()
+            self.assertEqual(watcher.state['speeds']['sample'],'priority');self.assertEqual(len(sent),1)
+
+    def test_foreign_selection_still_updates_ownership_after_live_duplicate(self):
+        with tempfile.TemporaryDirectory() as directory:
+            root=Path(directory);sessions=root/'sessions';sessions.mkdir();path=sessions/'sample.jsonl'
+            rows=[{'type':'session_meta','payload':{'id':'sample'}}]
+            rows.extend({'type':'padding','payload':{'text':'x'*100000}} for _ in range(40))
+            foreign=setting('priority');foreign['payload']['thread_id']='parent'
+            rows.extend((setting('default'),foreign))
+            path.write_text(''.join(json.dumps(row)+'\n' for row in rows),encoding='utf-8')
+            watcher=Watcher(sessions,root/'work',lambda _:None)
+            for _ in range(12):watcher.poll()
+            self.assertFalse(watcher.state['files'][str(path)]['owner_active'])
+
+    def test_oversized_and_partial_record_do_not_block_settings(self):
+        with tempfile.TemporaryDirectory() as directory:
+            root=Path(directory);sessions=root/'sessions';sessions.mkdir();path=sessions/'sample.jsonl'
+            rows=[{'type':'session_meta','payload':{'id':'sample'}}]
+            rows.extend({'type':'padding','payload':{'text':'x'*100000}} for _ in range(40))
+            rows.append(setting('default'))
+            path.write_text(''.join(json.dumps(row)+'\n' for row in rows),encoding='utf-8')
+            sent=[];watcher=Watcher(sessions,root/'work',sent.append);watcher.poll()
+            raw=json.dumps(setting('priority')).encode()
+            with path.open('ab') as handle:handle.write(b'x'*(2*1024*1024+10)+b'\n'+raw[:-2])
+            watcher.poll();watcher.poll();self.assertEqual(sent,[])
+            with path.open('ab') as handle:handle.write(raw[-2:]+b'\n')
+            watcher.poll()
+            self.assertEqual([e.get('speed_after') for e in sent],['priority'])
+if __name__=='__main__':unittest.main()
--- before/tests/test_selection_settings.py
+++ after/tests/test_selection_settings.py
@@ -0,0 +1,312 @@
+"""실행 전 채팅 설정 관측과 기존 상태의 손실 없는 이행 검사."""
+import hashlib
+import json
+from pathlib import Path
+import sys
+import tempfile
+import time
+import unittest
+from unittest.mock import patch
+
+sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
+import notifier
+from notifier import Watcher
+
+
+def meta(sid='s1', **extra):
+    return {'type': 'session_meta', 'payload': {'id': sid, **extra}}
+
+
+def context(model='A', effort='medium', timestamp=None, **extra):
+    return {'type': 'turn_context', 'timestamp': timestamp,
+            'payload': {'model': model, 'effort': effort, **extra}}
+
+
+def settings(model='A', effort='medium', sid='s1', timestamp=None, **extra):
+    return {'type': 'event_msg', 'timestamp': timestamp,
+            'payload': {'type': 'thread_settings_applied', 'thread_id': sid,
+                        'thread_settings': {'model': model, 'reasoning_effort': effort, **extra}}}
+
+
+class SelectionTests(unittest.TestCase):
+    def setUp(self):
+        self.tmp = tempfile.TemporaryDirectory()
+        self.addCleanup(self.tmp.cleanup)
+        self.root = Path(self.tmp.name)
+        self.sessions = self.root / 'sessions'
+        self.sessions.mkdir()
+        self.work = self.root / 'work'
+        self.sent = []
+        self.w = Watcher(self.sessions, self.work, self.sent.append)
+
+    def write(self, rows, name='one.jsonl', mode='ab'):
+        path = self.sessions / name
+        path.parent.mkdir(parents=True, exist_ok=True)
+        with path.open(mode) as handle:
+            for row in rows:
+                handle.write((json.dumps(row, ensure_ascii=False) + '\n').encode('utf-8'))
+        return path
+
+    def baseline(self):
+        self.write([meta(), settings(), context()])
+        self.assertEqual(self.w.poll(), [])
+
+    def test_model_selection_emits_without_turn_and_preserves_source_time(self):
+        self.baseline()
+        self.write([settings('B', timestamp='2026-10-25T00:00:01Z')])
+        self.w.poll()
+        self.assertEqual(len(self.sent), 1)
+        event = self.sent[0]
+        self.assertEqual(event['kind'], 'settings')
+        self.assertEqual(event['target'], 's1')
+        self.assertEqual(event['before'], {'model': 'A', 'effort': 'medium'})
+        self.assertEqual(event['after'], {'model': 'B', 'effort': 'medium'})
+        self.assertEqual(event['source_time'], '2026-10-25T00:00:01Z')
+        self.assertIn('thread_settings_applied', event['evidence'])
+        self.assertNotIn('사용자가 선택', event['reason'])
+
+    def test_effort_selection_emits_without_turn(self):
+        self.baseline()
+        self.write([settings(effort='xhigh')])
+        self.w.poll()
+        self.assertEqual([e['after'] for e in self.sent], [{'model': 'A', 'effort': 'xhigh'}])
+
+    def test_combined_selection_repeat_restart_and_same_turn_emit_once(self):
+        self.baseline()
+        self.write([settings('B', 'high'), settings('B', 'high')])
+        self.w.poll()
+        self.w = Watcher(self.sessions, self.work, self.sent.append)
+        self.write([context('B', 'high'), settings('B', 'high')])
+        self.w.poll()
+        self.assertEqual([(e['kind'], e['after']) for e in self.sent],
+                         [('settings', {'model': 'B', 'effort': 'high'})])
+
+    def test_actual_runtime_difference_and_repeated_selection_keep_distinct_baselines(self):
+        self.baseline()
+        self.write([settings('B'), context('C'), settings('B'), settings('D')])
+        self.w.poll()
+        self.assertEqual([(e['kind'], e['before']['model'], e['after']['model']) for e in self.sent],
+                         [('settings', 'A', 'B'), ('observed', 'B', 'C'), ('settings', 'B', 'D')])
+        self.assertEqual(self.sent[1]['reason'], '확인 불가')
+
+    def test_inherited_parent_and_wrong_thread_settings_are_not_child_changes(self):
+        self.w.poll()
+        self.write([meta('child', parent_thread_id='parent'), meta('parent'),
+                    settings('parent-model', sid='parent'), settings('wrong', sid='other'),
+                    settings('child-model', sid='child')])
+        self.w.poll()
+        self.assertEqual([(e['target'], e['after']['model']) for e in self.sent], [('child', 'child-model')])
+
+    def test_invalid_settings_fields_never_replace_the_valid_selection(self):
+        self.baseline()
+        self.write([settings(''), settings(None), settings('B', {'bad': True}),
+                    {'type': 'event_msg', 'payload': {'type': 'thread_settings_applied',
+                     'thread_id': 's1', 'thread_settings': []}}, settings('B')])
+        self.w.poll()
+        self.assertEqual([(e['before']['model'], e['after']['model']) for e in self.sent], [('A', 'B')])
+
+    def test_settings_partial_utf8_and_lf_wait_for_the_complete_record(self):
+        self.baseline()
+        row = (json.dumps(settings('모델\u0085이름'), ensure_ascii=False) + '\n').encode('utf-8')
+        with (self.sessions / 'one.jsonl').open('ab') as handle:
+            handle.write(row[:-3])
+        self.w.poll()
+        self.assertEqual(self.sent, [])
+        with (self.sessions / 'one.jsonl').open('ab') as handle:
+            handle.write(row[-3:])
+        self.w.poll()
+        self.assertEqual(self.sent[0]['after']['model'], '모델\u0085이름')
+
+    def test_timestamped_settings_rotation_copy_does_not_repeat_transitions(self):
+        self.w.poll()
+        rows = [meta(), settings(timestamp='2026-10-25T00:00:00Z'),
+                settings('B', timestamp='2026-10-25T00:00:01Z')]
+        self.write(rows)
+        self.w.poll()
+        self.write(rows, name='copy.jsonl')
+        self.w.poll()
+        self.assertEqual([e['after']['model'] for e in self.sent], ['A', 'B'])
+
+    def test_first_child_setting_keeps_exact_assignment_reason_and_setting_evidence(self):
+        self.w.poll()
+        self.write([meta('parent'),
+                    {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant',
+                     'phase': 'commentary', 'content': [{'type': 'output_text', 'text': '오류 경계를 검증하기 위한 배정입니다.'}]}},
+                    {'type': 'response_item', 'payload': {'type': 'function_call', 'name': 'spawn_agent',
+                     'call_id': 'exact', 'arguments': json.dumps({'task_name': 'deep', 'model': 'A', 'reasoning_effort': 'medium'})}},
+                    {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'exact',
+                     'output': '{"task_name":"/root/deep"}'}}], name='parent.jsonl')
+        self.write([meta('child', parent_thread_id='parent', agent_path='/root/deep', agent_role='deep'),
+                    settings(sid='child'), {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 't'}},
+                    context(turn_id='t')], name='child.jsonl')
+        self.w.poll()
+        event = next(e for e in self.sent if e['target'] == 'child')
+        self.assertEqual(event['reason_call_id'], 'exact')
+        self.assertEqual(event['kind'], 'settings')
+        self.assertEqual(event['role'], 'deep')
+        self.assertIn('thread_settings_applied', event['configuration_evidence'])
+        self.assertEqual(sum(e['target'] == 'child' for e in self.sent), 1)
+
+    def test_changed_setting_cannot_take_a_stale_first_assignment_reason(self):
+        self.write([meta('child', parent_thread_id='parent', agent_path='/root/deep'), settings(sid='child')])
+        self.w.poll()
+        self.w.state['reasons']['parent|/root/deep'] = {'text': '이전 배정 이유', 'call_id': 'old', 'model': 'B'}
+        self.write([settings('B', sid='child')])
+        self.w.poll()
+        self.assertEqual(self.sent[0]['kind'], 'settings')
+        self.assertNotEqual(self.sent[0]['reason'], '이전 배정 이유')
+        self.assertNotIn('reason_call_id', self.sent[0])
+
+    def test_active_collaboration_mode_selection_takes_precedence(self):
+        self.baseline()
+        self.write([settings('A', collaboration_mode={'mode': 'plan', 'settings': {
+            'model': 'B', 'reasoning_effort': 'high', 'developer_instructions': '출력 금지'}})])
+        self.w.poll()
+        self.assertEqual([e['after'] for e in self.sent], [{'model': 'B', 'effort': 'high'}])
+        self.assertNotIn('출력 금지', json.dumps(self.sent, ensure_ascii=False))
+
+    def legacy_state(self, rows, *, pending=None):
+        path = self.write(rows)
+        stat = path.stat()
+        seen = hashlib.sha256(json.dumps(['s1', '2026-10-25T00:00:00Z', None,
+            {'model': 'A', 'effort': 'medium'}], sort_keys=True).encode('utf-8')).hexdigest()
+        state = {'schema_version': 2, 'initialized': True,
+                 'files': {str(path): {'offset': stat.st_size, 'baseline_end': 0,
+                    'identity': [stat.st_dev, stat.st_ino], 'expected_sid': None,
+                    'sid': 's1', 'owner_active': True, 'child': False, 'role': 'main', 'turns': []}},
+                 'models': {'s1': {'model': 'A', 'effort': 'medium'}}, 'declarations': {},
+                 'pending': pending or [], 'seen': [seen], 'reasons': {}}
+        raw = json.dumps(state, ensure_ascii=False, indent=1).encode('utf-8')
+        self.work.mkdir(exist_ok=True)
+        (self.work / 'state.json').write_bytes(raw)
+        self.w = Watcher(self.sessions, self.work, self.sent.append)
+        return raw, seen
+
+    def test_state2_replay_uses_consumed_selection_for_first_return_change_and_keeps_backup(self):
+        raw, seen = self.legacy_state([meta(), context(timestamp='2026-10-25T00:00:00Z'), settings('B')])
+        self.write([settings('A')])
+        self.w.poll()
+        self.assertEqual([(e['before']['model'], e['after']['model']) for e in self.sent], [('B', 'A')])
+        self.assertIn(seen, self.w.state['seen'])
+        backups = list(self.work.glob('state.before-settings-v3-*.json'))
+        self.assertEqual(len(backups), 1)
+        self.assertEqual(backups[0].read_bytes(), raw)
+        self.assertEqual(self.w.state['schema_version'], 3)
+
+    def test_state2_baseline_replay_does_not_let_seen_skip_the_later_runtime(self):
+        self.legacy_state([meta(), settings('B'), context(timestamp='2026-10-25T00:00:00Z')])
+        self.w.poll()
+        self.write([context()])
+        self.w.poll()
+        self.assertEqual(self.sent, [])
+        self.assertEqual(self.w.state['models']['s1']['model'], 'A')
+        self.assertEqual(self.w.state['settings']['s1']['model'], 'B')
+
+    def test_state2_replay_restarts_in_chunks_without_baselining_the_new_append(self):
+        self.legacy_state([meta(), *[context() for _ in range(5)], settings('B')])
+        with patch.object(notifier, 'READ_BYTES', 100):
+            self.w.poll()
+            self.write([settings('A')])
+            self.w = Watcher(self.sessions, self.work, self.sent.append)
+            for _ in range(12):
+                self.w.poll()
+        self.assertEqual([(e['before']['model'], e['after']['model']) for e in self.sent], [('B', 'A')])
+        self.assertEqual(len(list(self.work.glob('state.before-settings-v3-*.json'))), 1)
+
+    def test_state2_replay_preserves_pending_and_history(self):
+        old = {'id': 'old-pending', 'target': 'other', 'kind': 'declared', 'before': None,
+               'after': {'model': 'old'}, 'reason': '기존 명시 이유', 'evidence': '기존 기록'}
+        self.legacy_state([meta(), context(), settings('B')], pending=[old])
+        history = b'{"id":"already-delivered"}\n'
+        (self.work / 'history.jsonl').write_bytes(history)
+        self.w.poll()
+        self.assertEqual([e['id'] for e in self.sent], ['old-pending'])
+        self.assertTrue((self.work / 'history.jsonl').read_bytes().startswith(history))
+
+    def test_state2_truncated_source_is_not_replayed_on_every_poll(self):
+        self.legacy_state([meta(), *[context() for _ in range(20)], settings('old')])
+        self.write([meta(), settings('B'), settings('C')], mode='wb')
+        self.w.poll()
+        self.w.poll()
+        self.assertEqual([e['after']['model'] for e in self.sent], ['B', 'C'])
+
+    def test_multiple_days_and_projects_keep_exact_targets_and_source_order(self):
+        self.w.poll()
+        for index in (3, 2, 1):
+            self.write([meta('s' + str(index)), settings('M' + str(index), sid='s' + str(index),
+                        timestamp='2026-10-25T00:00:0' + str(index) + 'Z')],
+                       name=f'2026/10/{index:02}/project-{index}.jsonl')
+        self.w.poll()
+        self.assertEqual([e['target'] for e in self.sent], ['s1', 's2', 's3'])
+
+
+class SelectionPresentationTests(unittest.TestCase):
+    def test_selection_and_runtime_have_distinct_user_visible_evidence(self):
+        from app import event_kind, event_description
+        event = {'kind': 'settings', 'target': 's', 'before': {'model': 'A'},
+                 'after': {'model': 'B'}, 'configuration_evidence': '설정 기록; 실행 인증 아님'}
+        self.assertIn('선택 설정', event_kind(event))
+        self.assertIn('설정 기록; 실행 인증 아님', event_description(event))
+        self.assertNotEqual(event_kind(event), event_kind({**event, 'kind': 'observed'}))
+
+    def test_real_monitor_detects_appended_selection_without_two_second_wait(self):
+        from qt_test_support import wait_qt
+        from PySide6.QtWidgets import QApplication
+        from app import Monitor
+        qt = QApplication.instance() or QApplication([])
+        with tempfile.TemporaryDirectory() as folder:
+            root = Path(folder)
+            sessions = root / 'sessions'
+            sessions.mkdir()
+            path = sessions / 'one.jsonl'
+            path.write_text(''.join(json.dumps(row) + '\n' for row in [meta(), settings(), context()]), encoding='utf-8')
+            worker = Monitor(sessions, root / 'data')
+            statuses, events = [], []
+            worker.status.connect(statuses.append)
+            worker.notification.connect(events.append)
+            worker.start()
+            try:
+                deadline = time.monotonic() + 2
+                while not statuses and time.monotonic() < deadline:
+                    wait_qt(10)
+                self.assertTrue(statuses)
+                with path.open('a', encoding='utf-8') as handle:
+                    handle.write(json.dumps(settings('B')) + '\n')
+                deadline = time.monotonic() + 0.9
+                while not events and time.monotonic() < deadline:
+                    wait_qt(10)
+                self.assertEqual([e['after']['model'] for e in events], ['B'])
+            finally:
+                worker.requestInterruption()
+                self.assertTrue(worker.wait(2000))
+
+    def test_partial_baseline_reports_preparation_instead_of_completed_monitoring(self):
+        from qt_test_support import wait_qt
+        from PySide6.QtWidgets import QApplication
+        from app import Monitor
+        qt = QApplication.instance() or QApplication([])
+        with tempfile.TemporaryDirectory() as folder:
+            root = Path(folder)
+            sessions = root / 'sessions'
+            sessions.mkdir()
+            (sessions / 'large.jsonl').write_text(''.join(json.dumps(row) + '\n'
+                for row in [meta(), *[context() for _ in range(10)]]), encoding='utf-8')
+            worker = Monitor(sessions, root / 'data')
+            statuses = []
+            worker.status.connect(statuses.append)
+            with patch.object(notifier, 'READ_BYTES', 30):
+                worker.start()
+                try:
+                    deadline = time.monotonic() + 2
+                    while not statuses and time.monotonic() < deadline:
+                        wait_qt(10)
+                    self.assertTrue(statuses)
+                    self.assertEqual(statuses[0]['state'], '기준선 준비 중')
+                    self.assertGreater(statuses[0]['baseline_remaining_bytes'], 0)
+                finally:
+                    worker.requestInterruption()
+                    self.assertTrue(worker.wait(2000))
+
+
+if __name__ == '__main__':
+    unittest.main()
--- before/tests/test_speed_ui48.py
+++ after/tests/test_speed_ui48.py
@@ -0,0 +1,54 @@
+import os,sys,unittest
+from pathlib import Path
+os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
+sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
+from PySide6.QtWidgets import QApplication,QFrame,QGridLayout
+from app import NoticeValue,display_notice_comparison,event_kind
+
+class SpeedUITests(unittest.TestCase):
+    @classmethod
+    def setUpClass(cls):cls.app=QApplication.instance() or QApplication([])
+    def test_shared_comparison_shows_previous_and_current_speed(self):
+        owner=QFrame();owner.values_layout=QGridLayout(owner)
+        for field in ('model_previous','model_current','effort_previous','effort_current'):
+            setattr(owner,field,NoticeValue(owner))
+        event={'kind':'speed','before':{'model':'gpt-6.1-sol','effort':'medium'},
+               'after':{'model':'gpt-6.1-sol','effort':'medium'},'speed_before':'default','speed_after':'fast'}
+        display_notice_comparison(owner,event)
+        self.assertIn('꺼짐',owner.speed_previous.text())
+        self.assertIn('켜짐',owner.speed_current.text())
+        self.assertEqual(owner.speed_previous.symbol_kind,'fast_off')
+        self.assertEqual(owner.speed_current.symbol_kind,'fast_on')
+        self.assertIn('패스트',event_kind(event))
+        owner.close();owner.deleteLater()
+    def test_first_observed_speed_is_not_labelled_as_a_change(self):
+        text=event_kind({'kind':'speed','speed_before':None,'speed_after':'default'})
+        self.assertIn('확인',text)
+        self.assertNotIn('변경',text)
+
+    def test_existing_fast_caption_updates_when_switching_language(self):
+        from i18n import set_language
+        owner=QFrame();owner.values_layout=QGridLayout(owner)
+        for field in ('model_previous','model_current','effort_previous','effort_current'):
+            setattr(owner,field,NoticeValue(owner))
+        event={'kind':'speed','before':{'model':'gpt-6.1-sol','effort':'medium'},
+            'after':{'model':'gpt-6.1-sol','effort':'medium'},'speed_before':'default','speed_after':'priority'}
+        try:
+            set_language('ko');display_notice_comparison(owner,event)
+            set_language('en');display_notice_comparison(owner,event)
+            self.assertEqual(owner.speed_caption.text(),'Fast mode')
+        finally:set_language('ko');owner.close();owner.deleteLater()
+
+    def test_english_speed_explanation_does_not_keep_korean_field_name(self):
+        from i18n import set_language
+        from notice_format import observed_action
+        set_language('en')
+        try:
+            text=observed_action({'kind':'speed','speed_before':'default','speed_after':'fast'})
+            self.assertIn('Fast mode',text)
+            self.assertIn('Off (Standard)',text)
+            self.assertIn('On (Fast)',text)
+            self.assertNotIn('패스트',text)
+        finally:set_language('ko')
+
+if __name__=='__main__':unittest.main(verbosity=2)
--- before/tests/test_usage_integer49.py
+++ after/tests/test_usage_integer49.py
@@ -0,0 +1,21 @@
+"""Account labels are whole percentages; the actual fill remains unrounded."""
+import os,sys,unittest
+from pathlib import Path
+os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
+sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
+from PySide6.QtWidgets import QApplication
+from percentage_display import usage_percentage
+from usage_limit48 import UsageLimitRow
+APP=QApplication.instance() or QApplication([])
+
+class UsageIntegerTests(unittest.TestCase):
+    def test_integer_labels_and_real_bar_agree_without_losing_precision(self):
+        for value,expected in ((9.,'9%'),(9.49,'9%'),(9.5,'10%'),(0.,'0%'),(100.,'100%')):
+            self.assertEqual(usage_percentage(value),expected)
+            row=UsageLimitRow('codex','주간',value,'—')
+            self.assertIn(expected,row.amount.text())
+            self.assertEqual(row.bar.value(),round(value*10000))
+            self.assertNotIn('.0%',row.amount.text())
+            row.close();row.deleteLater()
+
+if __name__=='__main__':unittest.main()
--- before/tools/build49.py
+++ after/tools/build49.py
@@ -0,0 +1,104 @@
+"""49차 기능 업데이트를 배포합니다. 전체 그림 제작 완료와 구분합니다."""
+from pathlib import Path
+import tempfile
+import argparse,os,shutil,sys,json,hashlib,zipfile,re
+from build_common49 import ROOT,copy_runtime_assets,distributable_catalogs,run
+
+def main():
+    parser=argparse.ArgumentParser()
+    parser.add_argument('--compiler',type=Path,required=True)
+    parser.add_argument('--runtime-assets',type=Path,help='이번 차수에서 이미 복사·검증한 자산 재사용')
+    parser.add_argument('--output-subdirectory',help='잠긴 이전 산출물을 건드리지 않고 새 폴더에 제작')
+    args=parser.parse_args()
+    if not args.compiler.is_file():raise ValueError('확인한 설치 컴파일러가 필요합니다.')
+    for name in ('orbit_weather_guard.dll','astryx-theme.exe'):
+        path=ROOT/'assets'/name
+        if not path.is_file() or path.stat().st_size==0:raise ValueError('기존 검증 네이티브 자원 누락: '+name)
+    sys.path.insert(0,str(ROOT/'src'))
+    from daily_subjects import DailyAssignments
+    from app_version import VERSION,REVISION
+    from i18n import _EN
+    from locale_catalog48 import require_release_catalogs
+    # The user requested twenty languages before this formal functional release.
+    # Draft catalogs must not be shipped as completed language support.
+    locale_report=require_release_catalogs(_EN)
+    from design_names48 import name_coverage
+    name_source=json.loads((ROOT/'assets/daily-subjects/subjects.json').read_bytes())['subjects']
+    # UI language readiness is mandatory above. Artwork translations are a
+    # separately delivered catalog: keep the verified original name when a
+    # translation is absent, and record that coverage without claiming it done.
+    name_report=name_coverage(name_source)
+    # Numbered local revisions must agree; ordinary downloaded checkout names are valid.
+    if ROOT.name.endswith('차') and ROOT.name[:-1].isdigit() and ROOT.name!=str(REVISION)+'차':
+        raise ValueError('작업 차수와 프로그램 버전이 다릅니다.')
+    if 'AppVersion='+VERSION not in (ROOT/'tools/installer49.iss').read_text(encoding='utf-8'):
+        raise ValueError('설치본 버전이 프로그램과 다릅니다.')
+    # 제작기와 동시에 실행하더라도 검증 뒤 다른 사전을 묶지 않습니다.
+    tracked=[*sorted((ROOT/'src').glob('*.py')),
+             *sorted((ROOT/'assets/daily-subjects').glob('*.json')),
+             *sorted((ROOT/'assets/locales').glob('*.json')),
+             *sorted((ROOT/'assets/design-names').glob('*.json')),
+             *sorted(path for path in (ROOT/'assets/fonts').glob('*') if path.is_file()),
+             *sorted((ROOT/'assets/daily-subjects/topic-groups').glob('*.json'))]
+    frozen={path:hashlib.sha256(path.read_bytes()).hexdigest() for path in tracked}
+    (ROOT/'evidence').mkdir(exist_ok=True)
+    (ROOT/'work').mkdir(exist_ok=True)
+    (ROOT/'evidence/기능배포_그림이름현황49.json').write_text(
+        json.dumps(name_report,ensure_ascii=False,indent=2),encoding='utf-8')
+    readiness=DailyAssignments.load(ROOT/'assets/daily-subjects').require_app_release_ready()
+    (ROOT/'evidence/기능배포_그림현황49.json').write_text(json.dumps(readiness,ensure_ascii=False,indent=2),encoding='utf-8')
+    release=ROOT/'배포';release.mkdir(exist_ok=True)
+    versioned=release/VERSION;versioned.mkdir(exist_ok=True)
+    if args.output_subdirectory:
+        if not re.fullmatch(r'[A-Za-z0-9_-]{1,64}',args.output_subdirectory):
+            raise ValueError('배포 하위 폴더 이름이 올바르지 않습니다.')
+        versioned=versioned/args.output_subdirectory;versioned.mkdir(exist_ok=True)
+    runtime=args.runtime_assets
+    if runtime is None:
+        runtime=Path(tempfile.mkdtemp(prefix='runtime-assets49-',dir=ROOT/'work'))
+        print(json.dumps({'stage':'copy_runtime','runtime':str(runtime)},ensure_ascii=False),flush=True)
+        copy_runtime_assets(ROOT/'assets',runtime)
+    else:
+        runtime=runtime.resolve()
+        if not runtime.is_dir() or not runtime.is_relative_to((ROOT/'work').resolve()):
+            raise ValueError('이번 차수 작업 폴더의 자산만 재사용할 수 있습니다.')
+        expected, withholding = distributable_catalogs(ROOT/'assets/daily-subjects')
+        for name, value in expected.items():
+            if json.loads((runtime/'daily-subjects'/name).read_bytes()) != value:
+                raise ValueError('재사용 배포 사전이 다릅니다: '+name)
+        required=('month-plan.json','production-batches.json','scope.json','monthly-editorial-reviews.json')
+        for name in required:
+            if (runtime/'daily-subjects'/name).read_bytes()!=(ROOT/'assets/daily-subjects'/name).read_bytes():
+                raise ValueError('재사용 자산의 달력 사전이 다릅니다: '+name)
+        for directory,pattern in (('locales','*.json'),('design-names','*.json'),('fonts','*')):
+            for source in (ROOT/'assets'/directory).glob(pattern):
+                if not source.is_file():continue
+                candidate=runtime/directory/source.name
+                if not candidate.is_file() or candidate.read_bytes()!=source.read_bytes():
+                    raise ValueError('Reused language/font asset differs: '+directory+'/'+source.name)
+        print(json.dumps({'stage':'reuse_verified_runtime','version':VERSION},ensure_ascii=False),flush=True)
+    if any(hashlib.sha256(path.read_bytes()).hexdigest()!=digest for path,digest in frozen.items()):
+        raise ValueError('검증 중 소스 또는 날짜 사전이 변경됐습니다. 기능 빌드를 다시 시작해 주세요.')
+    os.environ['ORBIT_RUNTIME_ASSETS']=str(runtime)
+    os.environ['PYINSTALLER_CONFIG_DIR']=str(ROOT/'work/pyinstaller-cache49')
+    os.environ['PYTHONUTF8']='1';os.environ['PYTHONIOENCODING']='utf-8'
+    run([sys.executable,'-m','PyInstaller','--noconfirm','--distpath',str(versioned),'--workpath',str(ROOT/'work/pyinstaller49'),str(ROOT/'tools/orbit49.spec')],'build-exe49-'+VERSION,1800)
+    for source,name in [('assets/사용법.md','사용법.md'),('assets/기본_지침.md','기본_지침.md'),('README.md','배포안내.md'),
+                        ('README.en.md','Usage.en.md'),('assets/calendar-art/themes.md','연도별_월_테마.md'),
+                        ('assets/calendar-art/themes.csv','연도별_월_테마.csv'),('docs/연도별_월별_테마_전체.md','연도별_월별_테마_전체.md'),
+                        ('docs/연도별_월별_테마_전체.csv','연도별_월별_테마_전체.csv')]:
+        shutil.copy2(ROOT/source,release/name)
+    with zipfile.ZipFile(ROOT/'assets/라이선스.zip') as archive:
+        target=(release/'라이선스').resolve()
+        for entry in archive.infolist():
+            if not (target/entry.filename).resolve().is_relative_to(target):raise ValueError('라이선스 압축 경로 범위 오류')
+        archive.extractall(target)
+    run([str(args.compiler),'/DOrbitBinaryFile='+str(versioned/'CodexOrbit.exe'),'/O'+str(versioned),str(ROOT/'tools/installer49.iss')],'build-installer49-'+VERSION,300)
+    rows=[]
+    for name in ('CodexOrbit.exe','CodexOrbit-Setup.exe'):
+        path=versioned/name
+        rows.append({'name':name,'path':str(path.relative_to(ROOT)),'version':VERSION,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
+    (ROOT/'evidence/배포49_메타.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
+    print(json.dumps(rows,ensure_ascii=False))
+
+if __name__=='__main__':main()
--- before/tools/build_common49.py
+++ after/tools/build_common49.py
@@ -0,0 +1,163 @@
+"""검증된 소스에서 단일 실행 파일과 현재 사용자용 설치본을 만듭니다."""
+import hashlib
+import importlib.metadata
+import json
+import os
+from pathlib import Path
+import shutil
+import subprocess
+import sys
+import threading
+import tempfile
+import time
+import zipfile
+from concurrent.futures import ThreadPoolExecutor
+
+ROOT = Path(__file__).resolve().parents[1]
+
+
+def distributable_catalogs(folder):
+    """Leave authoring files intact; exclude explicitly held artwork in shipping data."""
+    folder = Path(folder)
+    names = ('subjects.json', 'assignments.json', 'runtime-index.json', 'regional-specials.json')
+    values = {name: json.loads((folder / name).read_bytes()) for name in names}
+    held = {row['render_key'] for row in values['subjects.json']['subjects']
+            if row.get('source_info', {}).get('original_artwork_rights', {}).get('status')
+            == 'not_cleared_by_this_record'}
+    held_ids = {row['key'] for row in values['subjects.json']['subjects'] if row['render_key'] in held}
+    values['subjects.json']['subjects'] = [row for row in values['subjects.json']['subjects']
+                                          if row['render_key'] not in held]
+    values['assignments.json']['assignments'] = [row for row in values['assignments.json']['assignments']
+                                                if row['subject'] not in held_ids]
+    withheld_dates = []
+    for day, row in list(values['runtime-index.json']['dates'].items()):
+        if row.get('subject', {}).get('render_key') in held:
+            withheld_dates.append(day)
+            values['runtime-index.json']['dates'][day] = {
+                'date': day, 'status': 'unprepared', 'theme': row.get('theme', ''),
+                'topic_id': row.get('topic_id'), 'planned_render_key': row['subject']['render_key'],
+                'festival_exception': False}
+    regional = values['regional-specials.json']['dates']
+    for day, row in list(regional.items()):
+        if row.get('subject', {}).get('render_key') in held:
+            withheld_dates.append(day)
+            del regional[day]
+    report = {'held_render_keys': sorted(held), 'withheld_dates': sorted(set(withheld_dates)),
+              'source_artwork_modified': False, 'all_artwork_complete': False}
+    return values, report
+
+
+def run(argv, name, timeout):
+    """실제 인자와 종료 결과를 별도 파일에 보존합니다."""
+    started = time.time()
+    build_env = os.environ.copy()
+    base_python = Path(sys.base_prefix)
+    windows = Path(os.environ.get('SystemRoot', r'C:\Windows'))
+    # 외부 PDF 도구 등의 동명 ICU DLL이 Qt 의존성으로 들어오지 않게 합니다.
+    build_env['PATH'] = os.pathsep.join(map(str, [Path(sys.executable).parent, base_python,
+                                                windows / 'System32', windows]))
+    process = subprocess.Popen(argv, cwd=ROOT, stdout=subprocess.PIPE,
+                               stderr=subprocess.STDOUT, shell=False, env=build_env)
+    captured = bytearray()
+    total_bytes = 0
+    def collect():
+        nonlocal total_bytes
+        while True:
+            chunk = process.stdout.read(65536)
+            if not chunk:
+                break
+            total_bytes += len(chunk)
+            captured.extend(chunk[:max(0, 524288 - len(captured))])
+    reader = threading.Thread(target=collect, daemon=True)
+    reader.start()
+    timed_out = False
+    try:
+        exit_code = process.wait(timeout=timeout)
+    except subprocess.TimeoutExpired:
+        timed_out = True
+        subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
+                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15)
+        exit_code = process.wait(timeout=15)
+    reader.join(timeout=5)
+    process.stdout.close()
+    raw = bytes(captured)
+    (ROOT / 'work' / (name + '.raw')).write_bytes(raw)
+    try:
+        decoded = raw.decode('utf-8')
+        valid_utf8 = True
+    except UnicodeDecodeError:
+        decoded = raw.decode('utf-8', errors='replace')
+        valid_utf8 = False
+    output = decoded.encode('utf-8')
+    (ROOT / 'work' / (name + '.log')).write_bytes(output)
+    record = {'argv': argv, 'cwd': str(ROOT), 'exit_code': exit_code, 'timed_out': timed_out,
+              'started_at': started, 'elapsed_seconds': time.time() - started,
+              'output_bytes': total_bytes, 'captured_bytes': len(raw),
+              'valid_utf8': valid_utf8, 'output_truncated': total_bytes > len(raw)}
+    (ROOT / 'work' / (name + '.json')).write_text(
+        json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
+    print(json.dumps(record, ensure_ascii=False), flush=True)
+    if exit_code or timed_out:
+        print(output[-7000:].decode('utf-8', errors='replace'))
+        raise SystemExit(exit_code or 1)
+
+
+def copy_runtime_assets(source, destination):
+    """기존 실행 자산 범위를 유지하고 내부 생성 기록 두 개만 제외합니다."""
+    source = Path(source)
+    destination = Path(destination)
+    excluded = {Path('atom3d/creation_report.json'), Path('icons3d/direct_validation.json')}
+
+    def ignore(directory, names):
+        relative = Path(directory).relative_to(source)
+        return [name for name in names if relative / name in excluded]
+
+    jobs=[]
+    def tree(origin,target):
+        for directory,_,names in os.walk(origin):
+            relative=Path(directory).relative_to(source)
+            output=destination/relative;output.mkdir(parents=True,exist_ok=True)
+            for name in names:
+                if relative/name not in excluded:jobs.append((Path(directory)/name,output/name))
+    for item in source.iterdir():
+        if item.name == 'elements3d':
+            continue
+        if item.name == 'daily-subjects':
+            # 상속 원본·미검토 외부 후보는 납품하지 않고 확정 사전의 실제 참조만 복사합니다.
+            target=destination/item.name;target.mkdir()
+            catalogs, withholding = distributable_catalogs(item)
+            catalog=catalogs['subjects.json']
+            for name, value in catalogs.items():
+                (target/name).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')
+            (target/'release-artwork-state.json').write_text(
+                json.dumps(withholding,ensure_ascii=False,indent=2),encoding='utf-8')
+            for name in ('month-plan.json','production-batches.json','scope.json',
+                         'monthly-editorial-reviews.json'):
+                if not (item/name).is_file():raise ValueError('월별 주제·실제 제작 묶음 사전 누락: '+name)
+                shutil.copy2(item/name,target/name)
+            shutil.copytree(item/'topic-groups',target/'topic-groups')
+            for row in catalog['subjects']:
+                relative=Path(row['preview']);origin=(item/relative).resolve()
+                if not origin.is_relative_to(item.resolve()):raise ValueError('그림 경로 범위 오류')
+                output=target/relative;output.parent.mkdir(parents=True,exist_ok=True);jobs.append((origin,output))
+            external_path=item/'external-models.json'
+            if external_path.exists():
+                external=json.loads(external_path.read_bytes())
+                keys={row['render_key'] for row in catalog['subjects'] if row['renderer']=='mesh_npz'}
+                selected={key:value for key,value in external['models'].items() if key in keys and value.get('subject_reviewed') is True}
+                if keys!=set(selected):raise ValueError('확정하지 않은 외부 소재의 배포 참조')
+                (target/'external-models.json').write_text(json.dumps({'schema_version':1,'models':selected},ensure_ascii=False),encoding='utf-8')
+                for row in selected.values():
+                    relative=Path(row['file']);origin=(item/relative).resolve()
+                    if not origin.is_relative_to(item.resolve()):raise ValueError('메시 경로 범위 오류')
+                    output=target/relative;output.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(origin,output)
+            continue
+        if item.is_dir():
+            tree(item,destination/item.name)
+        else:
+            jobs.append((item,destination/item.name))
+    # 서로 다른 출력 파일의 디스크 대기만 병렬 처리합니다. 실패는 빌드로 전달합니다.
+    def copy(pair):shutil.copy2(*pair)
+    with ThreadPoolExecutor(max_workers=12) as pool:
+        for _ in pool.map(copy,jobs):pass
+
--- before/tools/installer49.iss
+++ after/tools/installer49.iss
@@ -0,0 +1,105 @@
+#ifndef OrbitSourceDir
+#define OrbitSourceDir SourcePath
+#endif
+#ifndef OrbitBinaryFile
+#define OrbitBinaryFile "..\배포\4.9.0\CodexOrbit.exe"
+#endif
+
+[Setup]
+SourceDir={#OrbitSourceDir}
+AppId=CodexOrbit.Desktop
+AppName=Codex Orbit
+AppVersion=4.9.0
+AppPublisher=Codex Orbit
+DefaultDirName={localappdata}\Programs\CodexOrbit
+DefaultGroupName=Codex Orbit
+PrivilegesRequired=lowest
+ArchitecturesAllowed=x64compatible
+ArchitecturesInstallIn64BitMode=x64compatible
+MinVersion=10.0
+WizardStyle=modern light includetitlebar
+SetupIconFile=..\assets\Orbit.ico
+WizardImageFile=..\assets\SetupBanner.bmp
+WizardSmallImageFile=..\assets\SetupSmall.bmp
+DisableProgramGroupPage=yes
+DisableDirPage=no
+OutputDir=..\배포
+OutputBaseFilename=CodexOrbit-Setup
+Compression=lzma2
+SolidCompression=yes
+UninstallDisplayIcon={app}\CodexOrbit.exe
+CloseApplications=yes
+SetupLogging=yes
+
+[Languages]
+Name: "english"; MessagesFile: "compiler:Default.isl"
+Name: "korean"; MessagesFile: "compiler:Languages\Korean.isl"
+
+[LangOptions]
+DialogFontName=NanumGothic
+WelcomeFontName=NanumGothic
+
+[CustomMessages]
+korean.DesktopShortcut=바탕화면 바로가기 만들기
+english.DesktopShortcut=Create a desktop shortcut
+korean.UserGuide=사용법
+english.UserGuide=User guide
+korean.GuideFile=사용법.md
+english.GuideFile=Usage.en.md
+korean.LaunchApp=Codex Orbit 실행
+english.LaunchApp=Launch Codex Orbit
+korean.FontError=내장 글꼴을 읽을 수 없습니다. 설치 파일을 다시 확인해 주세요.
+english.FontError=Could not load the bundled font. Please check the installer.
+
+[Files]
+Source: "..\배포\Usage.en.md"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\assets\NanumGothic-Bold.ttf"; DestDir: "{app}\assets"; Flags: ignoreversion
+Source: "..\assets\NanumGothic-Regular.ttf"; DestDir: "{app}\assets"; Flags: ignoreversion
+Source: "..\assets\SUIT-Regular.ttf"; DestDir: "{app}\assets"; Flags: ignoreversion
+Source: "{#OrbitBinaryFile}"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\사용법.md"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\기본_지침.md"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\연도별_월_테마.md"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\연도별_월_테마.csv"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\연도별_월별_테마_전체.md"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\연도별_월별_테마_전체.csv"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\배포안내.md"; DestDir: "{app}"; Flags: ignoreversion
+Source: "..\배포\라이선스\*"; DestDir: "{app}\라이선스"; Flags: ignoreversion recursesubdirs
+
+[Icons]
+Name: "{autodesktop}\Codex Orbit"; Filename: "{app}\CodexOrbit.exe"
+Name: "{group}\Codex Orbit"; Filename: "{app}\CodexOrbit.exe"
+Name: "{group}\{cm:UserGuide}"; Filename: "{app}\{cm:GuideFile}"
+
+[Run]
+Filename: "{app}\CodexOrbit.exe"; Flags: nowait skipifsilent runasoriginaluser
+
+[Code]
+var
+  PrivateFontPath: String;
+
+function AddFontResourceExW(FileName: String; Flags: Cardinal; Reserved: Integer): Integer;
+  external 'AddFontResourceExW@gdi32.dll stdcall';
+function RemoveFontResourceExW(FileName: String; Flags: Cardinal; Reserved: Integer): Boolean;
+  external 'RemoveFontResourceExW@gdi32.dll stdcall';
+
+function InitializeSetup(): Boolean;
+begin
+  ExtractTemporaryFile('NanumGothic-Bold.ttf');
+  PrivateFontPath := ExpandConstant('{tmp}\NanumGothic-Bold.ttf');
+  Result := AddFontResourceExW(PrivateFontPath, $10, 0) > 0;
+  if not Result then
+    MsgBox(ExpandConstant('{cm:FontError}'), mbError, MB_OK);
+end;
+
+procedure InitializeWizard();
+begin
+  WizardForm.Font.Name := 'NanumGothic';
+  WizardForm.Font.Style := [fsBold];
+end;
+
+procedure DeinitializeSetup();
+begin
+  if PrivateFontPath <> '' then
+    RemoveFontResourceExW(PrivateFontPath, $10, 0);
+end;
--- before/tools/orbit49.spec
+++ after/tools/orbit49.spec
@@ -0,0 +1,37 @@
+# 빌드 대상 두 패키지의 자료·바이너리·하위 모듈·메타를 명시적으로 수집합니다.
+import os,json,runpy,ssl
+from pathlib import Path
+from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs, collect_submodules, copy_metadata
+root=Path(SPECPATH).parent
+runtime=Path(os.environ['ORBIT_RUNTIME_ASSETS'])
+datas=[(str(runtime),'assets')];binaries=[];hiddenimports=['daily_subjects','daily_runtime46','calendar_subjects45','calendar_month46','external_subjects46','decade_registry46','decade_botanical46','decade_nature46','decade_objects46']
+# This Python distribution's SSLContext loads its runtime trust policy beside
+# ssl.py. Keep that required public certificate data at the same frozen path.
+trust_policy=Path(ssl.__file__).with_name('codex-rejected-cas.pem')
+if trust_policy.is_file():
+    if b'PRIVATE KEY' in trust_policy.read_bytes():raise ValueError('Unexpected private key in runtime trust policy')
+    datas.append((str(trust_policy),'.'))
+elif 'codex-rejected-cas.pem' in Path(ssl.__file__).read_text(encoding='utf-8'):
+    raise ValueError('Required Python runtime trust policy is missing')
+hiddenimports += ['month_topics46','seed_geometry46','emoji_widgets47','design_sync47']
+hiddenimports += ['cereal_meals_followup46','survey_functional_sections46','waterworks_cutaways46','climber_attachment_scene46','fern_reproductive_scene46','mammal_january_actions46','subject_names46','regional_calendar46','nature_b06_readability46','culture_source46','vegetable_root_readability46','spacecraft_focal_followup46','bread_focal_followup46','seed_readability46','spacecraft_readability46','bread_month_scene46','botanical_b07_readable46','mammal_january_scene46','objects_furniture_scene46','flowers_month_scene46','nature_b05_visual46','objects_b05_visual46','nature_fish_followup46','dessert_structure46','ray_silhouette46','botanical_b06_silhouette46','botanical_b05_ingredient_silhouette46','mathematical_space_visual46','nature_b04_visual46','pastry_scenes46','botanical_b05_finalcontrast46','botanical_b05_scenes46','instrument_scenes46','string_instruments46','leaf_scenes46','paleo_inventory46','botanical_durian_material46','botanical_drink_scenes46','botanical_inventory_shape46','paleo_visual46','pasta_visual46','art_direction46','legacy_visual46','botanical_festive46','botanical_food_identity46','botanical_fruits46','botanical_flowers46','botanical_organs_meals46','botanical_remaining46','botanical_parts46','botanical_color46','botanical_visual46','nature_visual46','objects_visual46']
+manifest=runtime/'daily-subjects/production-batches.json'
+if manifest.exists():hiddenimports += [row['module'] for row in json.loads(manifest.read_bytes())['modules']]
+# Keep future authored appearance modules in the executable as well as source runs.
+# Read the final dispatcher value, including later additions. Reading only the
+# first AST assignment silently omitted revision 48's detailed food modules.
+appearance_modules=runpy.run_path(str(root/'src/art_direction46.py'))['MODULES']
+for name in appearance_modules:
+    if not (root/'src'/(name+'.py')).is_file():raise ValueError('디자인 모듈 파일 누락: '+name)
+hiddenimports=list(dict.fromkeys([*hiddenimports,*appearance_modules]))
+for name in ('moderngl','glcontext'):
+    datas+=collect_data_files(name,include_py_files=True)
+    binaries+=collect_dynamic_libs(name)
+    hiddenimports+=collect_submodules(name)
+    # 모든 설치 패키지의 파일 존재 여부를 조사하지 않고 실제 대상 메타를 보존합니다.
+    datas+=copy_metadata(name)
+datas.append((str(root/'assets/orbit_weather_guard.dll'),'assets'))
+datas.append((str(root/'assets/astryx-theme.exe'),'assets'))
+a=Analysis([str(root/'src/orbit_entry.py')],pathex=[str(root/'src')],binaries=binaries,datas=datas,hiddenimports=hiddenimports,hookspath=[],hooksconfig={},runtime_hooks=[],excludes=[],noarchive=False,optimize=0)
+pyz=PYZ(a.pure)
+exe=EXE(pyz,a.scripts,a.binaries,a.datas,[],name='CodexOrbit',debug=False,bootloader_ignore_signals=False,strip=False,upx=True,upx_exclude=[],runtime_tmpdir=None,console=False,disable_windowed_traceback=False,argv_emulation=False,target_arch=None,codesign_identity=None,entitlements_file=None,icon=[str(root/'assets/Orbit.ico')])

```
