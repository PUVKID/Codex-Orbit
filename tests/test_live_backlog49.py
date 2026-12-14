"""An oversized/incomplete message must not trap new native speed changes."""
import json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from notifier import Watcher
def setting(tier):
    return {'type':'event_msg','payload':{'type':'thread_settings_applied','thread_id':'sample',
        'thread_settings':{'model':'gpt-6.1-sol','reasoning_effort':'medium','service_tier':tier}}}
class BacklogTests(unittest.TestCase):
    def test_previous_setting_outside_tail_is_not_lost(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);sessions=root/'sessions';sessions.mkdir();path=sessions/'sample.jsonl'
            rows=[{'type':'session_meta','payload':{'id':'sample'}},setting('default')]
            rows.extend({'type':'padding','payload':{'text':'x'*100000}} for _ in range(40))
            path.write_text(''.join(json.dumps(row)+'\n' for row in rows),encoding='utf-8')
            sent=[];watcher=Watcher(sessions,root/'work',sent.append);watcher.poll()
            self.assertEqual(watcher.state['speeds']['sample'],'default')
            with path.open('a',encoding='utf-8') as handle:handle.write(json.dumps(setting('priority'))+'\n')
            watcher.poll()
            self.assertEqual([(e['speed_before'],e['speed_after']) for e in sent],[('default','priority')])
            for _ in range(12):watcher.poll()
            self.assertEqual(watcher.state['speeds']['sample'],'priority');self.assertEqual(len(sent),1)

    def test_foreign_selection_still_updates_ownership_after_live_duplicate(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);sessions=root/'sessions';sessions.mkdir();path=sessions/'sample.jsonl'
            rows=[{'type':'session_meta','payload':{'id':'sample'}}]
            rows.extend({'type':'padding','payload':{'text':'x'*100000}} for _ in range(40))
            foreign=setting('priority');foreign['payload']['thread_id']='parent'
            rows.extend((setting('default'),foreign))
            path.write_text(''.join(json.dumps(row)+'\n' for row in rows),encoding='utf-8')
            watcher=Watcher(sessions,root/'work',lambda _:None)
            for _ in range(12):watcher.poll()
            self.assertFalse(watcher.state['files'][str(path)]['owner_active'])

    def test_oversized_and_partial_record_do_not_block_settings(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);sessions=root/'sessions';sessions.mkdir();path=sessions/'sample.jsonl'
            rows=[{'type':'session_meta','payload':{'id':'sample'}}]
            rows.extend({'type':'padding','payload':{'text':'x'*100000}} for _ in range(40))
            rows.append(setting('default'))
            path.write_text(''.join(json.dumps(row)+'\n' for row in rows),encoding='utf-8')
            sent=[];watcher=Watcher(sessions,root/'work',sent.append);watcher.poll()
            raw=json.dumps(setting('priority')).encode()
            with path.open('ab') as handle:handle.write(b'x'*(2*1024*1024+10)+b'\n'+raw[:-2])
            watcher.poll();watcher.poll();self.assertEqual(sent,[])
            with path.open('ab') as handle:handle.write(raw[-2:]+b'\n')
            watcher.poll()
            self.assertEqual([e.get('speed_after') for e in sent],['priority'])
if __name__=='__main__':unittest.main()
