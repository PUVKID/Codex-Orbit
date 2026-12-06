"""Old stored placeholders must not masquerade as a public explanation."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from notice_format import task_display,notice_reason,notice_reason_caption,public_reason_original

class MissingExplanationTests(unittest.TestCase):
    def test_legacy_placeholders_use_the_observed_action(self):
        for reason in ('확인 불가','이유가 기록되지 않았습니다.'):
            event={'kind':'activity','activity_type':'resumed','reason':reason,
                   'task_summary':'작업 설명이 비공개로 저장되어 읽을 수 없습니다.'}
            self.assertEqual(notice_reason_caption(event),'변경 내용: ')
            self.assertIn('이어 달라고 요청',notice_reason(event))
            self.assertEqual(task_display(event),'기존 작업을 이어 달라는 요청')
            self.assertNotIn(reason,public_reason_original(event))

    def test_public_assignment_is_preserved_separately(self):
        event={'kind':'activity','activity_type':'resumed','reason':'화면의 글자가 겹쳐 수정하기 위해 요청했어요.',
               'task_summary':'알림 글자의 간격을 조정해 주세요.'}
        self.assertEqual(task_display(event),event['task_summary'])
        self.assertEqual(notice_reason_caption(event),'이유: ')
        self.assertEqual(public_reason_original(event),event['reason'])

if __name__=='__main__':unittest.main()
