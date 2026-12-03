"""실제 감시 신호의 유한 전달·순서·GUI 양보·종료 반환을 검증합니다."""
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest
from app import Controller, Monitor, Settings
from notifier import MAX_PENDING, Watcher, atomic_json
from qt_test_support import cleanup_qt_widgets
from theme import apply_theme
from typography import app_font


class NoticeDeliveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=QApplication.instance() or QApplication([])
        apply_theme();cls.app.setFont(app_font())

    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.addCleanup(cleanup_qt_widgets,self)
        root=Path(self.temp.name);(root/'sessions').mkdir()
        settings=Settings(root);settings.values['sessions']=str(root/'sessions')
        self.controller=Controller(settings,start_worker=False,start_usage=False)

    def wait_for(self,predicate):
        deadline=time.monotonic()+2
        while not predicate() and time.monotonic()<deadline:QTest.qWait(5)
        self.assertTrue(predicate())

    def test_real_monitor_burst_yields_between_events_and_keeps_order(self):
        trace=[];original=Controller.receive
        def observed(controller,event):
            trace.append(event['id']);QTimer.singleShot(0,lambda:trace.append('양보'))
            return original(controller,event)
        class Burst(Monitor):
            def run(worker):
                for i in range(16):worker.send({'id':str(i),'target':str(i),'after':{'model':'m'}})
        with patch('app.Monitor',Burst),patch.object(Controller,'receive',observed):
            self.controller.start_monitor()
            self.wait_for(lambda:len([v for v in trace if v!='양보'])==16)
            self.assertEqual([v for v in trace if v!='양보'],[str(i) for i in range(16)])
            self.assertLess(trace.index('양보'),trace.index('15'))
            self.assertEqual(len(self.controller.notices),8)
            self.assertTrue(all(card.timer.isActive() and card.timer.remainingTime()>28000 for card in self.controller.notices.values()))
            self.assertEqual(self.controller.notice_delivery.available(),MAX_PENDING)

    def test_full_credit_keeps_watcher_pending_and_retries_without_loss(self):
        self.assertTrue(hasattr(self.controller,'notice_delivery'))
        gate=self.controller.notice_delivery
        tickets=[gate.acquire() for _ in range(MAX_PENDING)]
        worker=Monitor(self.controller.settings.values['sessions'],self.temp.name)
        worker.delivery_gate=gate
        worker.event[object,dict].connect(self.controller.queue_delivery)
        watcher=Watcher(worker.sessions,worker.work,worker.send)
        payload={'id':'원본','target':'대상','after':{'model':'m'}}
        watcher.state['pending']=[dict(payload)]
        atomic_json(watcher.state_path,watcher.state)
        watcher.poll()
        self.assertEqual([x['id'] for x in watcher.state['pending']],['원본'])
        tickets.pop().release();watcher.poll()
        self.assertEqual(watcher.state['pending'],[])
        self.wait_for(lambda:'원본' in self.controller.notices)
        self.assertNotIn('ticket',self.controller.notices['원본'].notice_event)
        for ticket in tickets:ticket.release()
        self.assertEqual(gate.available(),MAX_PENDING)

    def test_overflow_has_one_final_layout_and_individual_close_is_immediate(self):
        controller=self.controller
        for i in range(8):controller.receive({'id':str(i),'after':{'model':'m'}})
        calls=[];original=Controller.layout_notices
        def observed(value,*args):
            calls.append(list(value.notices))
            return original(value,*args)
        with patch.object(Controller,'layout_notices',observed):
            controller.receive({'id':'8','after':{'model':'m'}})
            self.assertEqual(calls,[list(map(str,range(1,9)))])
            calls.clear();controller.notices['4'].dismiss()
            self.assertEqual(calls,[['1','2','3','5','6','7','8']])
        self.assertEqual(controller.notice_overflow,1)
        self.assertTrue(all(card.timer.isActive() for card in controller.notices.values()))

    def test_emit_failure_returns_credit_and_watcher_retries(self):
        gate=self.controller.notice_delivery
        worker=Monitor(self.controller.settings.values['sessions'],self.temp.name)
        worker.event[object,dict].connect(self.controller.queue_delivery)
        class FailedSignal:
            def __getitem__(self,key):return self
            def emit(self,*args):raise RuntimeError('의도한 신호 전송 실패')
        context=SimpleNamespace(titles={},delivery_gate=gate,event=FailedSignal())
        watcher=Watcher(worker.sessions,worker.work,lambda event:Monitor.send(context,event))
        watcher.state['pending']=[{'id':'재시도','after':{'model':'m'}}]
        atomic_json(watcher.state_path,watcher.state)
        watcher.poll()
        self.assertEqual(gate.available(),MAX_PENDING)
        self.assertEqual([x['id'] for x in watcher.state['pending']],['재시도'])
        context.event=worker.event
        watcher.poll();self.wait_for(lambda:'재시도' in self.controller.notices)
        self.assertEqual(watcher.state['pending'],[])
        self.assertEqual(gate.available(),MAX_PENDING)

    def test_replaced_monitor_shares_inflight_tickets_and_direct_signal(self):
        gate=self.controller.notice_delivery
        workers=[Monitor(self.controller.settings.values['sessions'],self.temp.name) for _ in range(2)]
        for worker in workers:
            worker.delivery_gate=gate
            worker.event[object,dict].connect(self.controller.queue_delivery)
            worker.event.connect(self.controller.queue_receive)
        for i in range(MAX_PENDING):workers[i%2].send({'id':str(i),'after':{'model':'m'}})
        self.assertEqual(gate.available(),0)
        with self.assertRaises(RuntimeError):workers[1].send({'id':'초과'})
        self.controller.close_notice_delivery()
        self.assertEqual(gate.available(),MAX_PENDING)
        # 직접 신호에는 이미 획득한 ticket이 없으므로 별도 컨트롤러 종료 경계에서 폐기합니다.
        self.controller.closing=True
        workers[0].event.emit({'id':'직접'})
        self.assertEqual(gate.available(),MAX_PENDING)

    def test_close_returns_tickets_even_before_queued_delivery(self):
        self.assertTrue(hasattr(self.controller,'notice_delivery'))
        sent=threading.Event()
        class Burst(Monitor):
            def run(worker):
                for i in range(7):worker.send({'id':'같은ID','reason':str(i),'after':{'model':'m'}})
                sent.set()
        with patch('app.Monitor',Burst):
            self.controller.start_monitor()
            self.assertTrue(sent.wait(1))
            gate=self.controller.notice_delivery
            self.assertEqual(gate.available(),MAX_PENDING-7)
            self.controller.close()
            self.assertEqual(gate.available(),MAX_PENDING)
            QTest.qWait(20)
            self.assertEqual(gate.available(),MAX_PENDING)


if __name__=='__main__':unittest.main()
