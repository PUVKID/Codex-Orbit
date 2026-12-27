# Full comparison

[Index](README.md) · [Previous](part-008.md) · [Next](part-010.md)

```diff
-            self.window.summary.setText(t('감시 지연 · 20초 이상 진행 확인 없음. 작업자는 실행 중이며 강제 재시작하지 않습니다.'))
-        self.orbit.update()
-
-    @Slot()
-    def restart_dead_monitor(self):
-        if self.closing or not self.monitor_enabled or self.monitor_retries >= 3:
-            return
-        if self.monitor is not None and self.monitor.isRunning():
-            return
-        self.monitor_retries += 1
-        self.start_monitor()
-
-    @Slot(dict)
-    def queue_receive(self, event):
-        if not self.closing:
-            self.queue_delivery(self.notice_delivery.acquire(), event)
-
-    @Slot(object, dict)
-    def queue_delivery(self, ticket, event):
-        if self.closing:
-            ticket.release()
-            return
-        self.notice_queue.append((ticket, event))
-        if not self.notice_delivery_timer.isActive():
-            self.notice_delivery_timer.start(0)
-
-    @Slot()
-    def deliver_next_notice(self):
-        if self.closing or not self.notice_queue:
-            return
-        ticket, event = self.notice_queue.popleft()
-        try:
-            self.receive(event)
-        finally:
-            ticket.release()
-            if self.notice_queue and not self.closing:
-                self.notice_delivery_timer.start(0)
-
-    def close_notice_delivery(self):
-        self.notice_delivery_timer.stop()
-        self.notice_queue.clear()
-        self.notice_delivery.close()
-
-    @Slot(dict)
-    def receive_lifecycle(self, event):
-        if not self.closing:
-            self.orbit29.ingest(event)
-
-    @Slot(dict)
-    def receive(self, event):
-        if self.closing:
-            return
-        self.orbit29.ingest(event)
-        if (event.get('kind') == 'activity' and event.get('first_observation_already_delivered') is True
-                and isinstance(event.get('first_observation_id'), str)):
-            promoted = self.window.promote_first_observation(event)
-            if promoted is not False:
-                if promoted is None:
-                    self.window.add_event(event)
-                prior_id = event['first_observation_id']
-                notice = self.notices.get(prior_id)
-                if (notice is not None and notice.notice_event.get('target') == event.get('target')
-                        and notice.notice_event.get('before') is None and notice.notice_event.get('kind') != 'activity'):
-                    self.notices.pop(prior_id)
-                    self.notices[event.get('id')] = notice
-                    # 만료 시간·최초 표시 기록·애니메이션을 재시작하지 않고 정확한 ID만 보강합니다.
-                    notice.update_event(event)
-                self.update_notice_count()
-                return
-        self.window.add_event(event)
-        if self.settings.values.get('broadcast_mode'):
-            from observatory_panel import mask_details
-            mask_details(self.window)
-        self.orbit.unread = True
-        if self.settings.values.get('popup', True) and self.workspace_policy.allows(event):
-            self.enqueue_notice(event)
-
-    def update_notice_count(self):
-        text = t('알림 표시 {count}건 · 새 변경은 즉시 표시', count=len(self.notices))
-        if self.notice_overflow:
-            text += t(' · 표시 상한으로 숨긴 {count}건은 변경 이력에서 확인하세요.', count=self.notice_overflow)
-        self.window.notice_summary.setText(text)
-        for notice in self.notices.values():
-            notice.queue_hint.setText(text)
-        self.layout_notices()
-
-    @Slot()
-    def layout_notices(self, *_):
-        if self.closing or not self.notices:
-            return
-        screen = QApplication.screenAt(self.orbit.pos()) or QApplication.primaryScreen()
-        rect = screen.availableGeometry()
-        cards = [card for card in self.notices.values() if not card._dismissing]
-        corner = self.settings.values.get('notice_position', 'bottom_right')
-        for card in cards:
-            card.reduced_motion = bool(self.settings.values.get('reduced_motion', False))
-            card.fit_content(rect)
-        positions = notice_positions(rect, [(card.width(), card.height()) for card in cards], corner)
-        for card, position in zip(cards, positions):
-            card.place_animated(position.x(), position.y())
-            card.raise_()
-
-    def enqueue_notice(self, event, replay=False):
-        if self.closing:
-            return
-        notice = self.notices.get(event.get('id'))
-        if notice is not None:
-            if replay:
-                notice.display(event, self.orbit, self.settings.values.get('notice_timeout_ms', 30000), replay=True)
-            else:
-                notice.update_event(event)
-            self.update_notice_count()
-            return
-        unpinned = [n for n in self.notices.values() if not getattr(n,'pinned',False) and not n._dismissing]
-        if len(unpinned) >= self.max_visible_notices:
-            oldest = unpinned[0]
-            # 교체 도중의 중간 정렬은 새 카드가 들어간 뒤 최종 정렬 한 번으로 합칩니다.
-            self.replacing_notice = True
-            try:
-                oldest.dismiss()
-            finally:
-                self.replacing_notice = False
-            self.notice_overflow += 1
-        self.display_notice(event, replay=replay)
-        self.update_notice_count()
-
-    def display_notice(self, event, replay=False):
-        self.notice = Notice(self.show, self.gui_owner)
-        self.notices[event.get('id')] = self.notice
-        self.notice.reduced_motion = bool(self.settings.values.get('reduced_motion', False))
-        self.notice.anchor_corner = self.settings.values.get('notice_position', 'bottom_right')
-        self.notice.broadcast_mode = bool(self.settings.values.get('broadcast_mode', False))
-        self.notice.apply_text_scale(self.settings.values.get('text_scale',100)/100)
-        self.notice.bookmark_callback = lambda key: self.features.set_bookmark(key, key not in self.features.bookmarks)
-        self.notice.completed.connect(self.remove_notice)
-        self.notice.display(event, self.orbit, self.workspace_policy.options['notice_duration_seconds'] * 1000, replay=replay)
-        if event.get('kind') == 'activity' and self.workspace_policy.options['compact_activity']:
-            self.notice.layout().setContentsMargins(14, 10, 14, 10)
-            self.notice.layout().setSpacing(3)
-            self.notice.fit_content()
-        after = event.get('after') or {}
-        value = {'event': 'display_requested', 'time': stamp(), 'id': event.get('id'),
-                 'target': event.get('target'), 'model': after.get('model'), 'effort': after.get('effort'),
-                 'source_time': event.get('source_time'), 'event_time': event.get('time'),
-                 'queue_depth': 0, 'visible_count': len(self.notices),
-                 'replay': replay, 'user_confirmed': False}
-        try:
-            append_log(self.settings.directory / 'notice-presentations.jsonl', value)
-        except Exception as error:
-            self.presentation_error = str(error)
-            self.window.diagnostics.setPlainText(json.dumps({'state': '알림 표시 기록 실패', 'error': str(error)},
-                                                            ensure_ascii=False, indent=2))
-
-    @Slot(str)
-    def remove_notice(self, event_id):
-        notice = self.notices.pop(event_id, None)
-        if notice is not None:
-            notice.deleteLater()
-        if not self.replacing_notice:
-            self.update_notice_count()
-
-    def replay_event(self, event_id):
-        for index in range(self.window.history.count()):
-            item = self.window.history.item(index)
-            event = item.data(Qt.ItemDataRole.UserRole)
-            if event_id in (event.get('id'), event.get('target')):
-                self.window.history.setCurrentItem(item)
-                self.enqueue_notice(event, replay=True)
-                return True
-        return False
-
-    @Slot(list)
-    def refresh_history(self, events):
-        if self.closing:
-            return
-        self.features.load_history(events)
-        self.orbit29.panel.refresh()
-        self.orbit29.feed_scene()
-        items = self.window._history_items_by_id()
-        notice_changed = False
-        for event in events:
-            self.window.update_event(event, items)
-            notice = self.notices.get(event.get('id'))
-            if notice is not None and notice.notice_event != event:
-                notice.update_event(event)
-                notice_changed = True
-        if self.settings.values.get('broadcast_mode'):
-            from observatory_panel import mask_details
-            mask_details(self.window)
-        if notice_changed:
-            self.layout_notices()
-
-    @Slot(dict)
-    def status(self, value):
-        if self.closing:
-            return
-        if self.monitor_restart_pending:
-            return
-        self.last_monitor_progress = time.monotonic()
-        if self.presentation_error or self.operation_log_error:
-            value = {**value, 'notice_presentation_error': self.presentation_error,
-                     'operation_log_error': self.operation_log_error}
-        self.last_monitor_status = dict(value)
-        self.orbit.healthy = value.get('state') == '감시 중'
-        self.orbit29.health(value)
-        from operations37 import refresh_workspace
-        refresh_workspace(self)
-        self.window.summary.setText('● ' + t(value.get('state', '')) + '  ·  ' + kst_label(value.get('time')))
-        self.window.diagnostics.setPlainText(json.dumps(value, ensure_ascii=False, indent=2))
-        if self.settings.values.get('broadcast_mode'):self.window.diagnostics.hide()
-
-    def show(self, event_id=None):
-        if event_id:
-            found = False
-            for index in range(self.window.history.count()):
-                item = self.window.history.item(index)
-                if item.data(Qt.ItemDataRole.UserRole).get('id') == event_id:
-                    self.window.history.setCurrentItem(item)
-                    found = True
-                    break
-            if not found and event_id in self.notices:
-                # 화면 이력 상한 밖으로 밀려나도 클릭한 원래 알림을 정확히 엽니다.
-                self.window.add_event(self.notices[event_id].notice_event)
-        self.orbit29.open_page(0)
-        self.orbit29.panel.refresh()
-        self.features.mark_seen()
-        self.window.show()
-        self.window.raise_()
-        self.window.activateWindow()
-        self.orbit.unread = False
-
-    def request_quit(self):
-        if self.quit_requested or self.cleaned:
-            return
-        self.quit_requested = True
-        self.closing = True
-        self.close_notice_delivery()
-        self.monitor_restart_pending = False
-        self.monitor_enabled = False
-        self.monitor_health_timer.stop()
-        self.monitor_retry_timer.stop()
-        self.usage.close()
-        self.weather.close()
-        self.city_updater.close()
-        if hasattr(self, 'location_dialog') and isValid(self.location_dialog):
-            self.location_dialog.reject()
-        for notice in list(self.notices.values()):
-            notice.dismiss()
-        self.orbit.healthy = False
-        self.window.summary.setText(t('종료 중 · 감시 작업자의 안전한 종료를 기다리고 있습니다.'))
-        if self.monitor is not None and self.monitor.isRunning():
-            self.monitor.finished.connect(self.finish_quit)
-            self.monitor.requestInterruption()
-            # 신호 연결 직전에 종료된 경우도 대기 상태로 남지 않도록 다시 확인합니다.
-            if self.monitor.isRunning():
-                return
-        self.finish_quit()
-
-    @Slot()
-    def finish_quit(self):
-        if not self.quit_requested or (self.monitor is not None and self.monitor.isRunning()):
-            return
-        self.quit_ready = True
-        self.close()
-        QApplication.instance().quit()
-
-    def close(self):
-        if self.cleaned:
-            return
-        self.cleaned = True
-        self.closing = True
-        if hasattr(self,"orbit29"):self.orbit29.timer.stop()
-        self.close_notice_delivery()
-        self.monitor_restart_pending = False
-        self.monitor_enabled = False
-        self.monitor_health_timer.stop()
-        self.monitor_retry_timer.stop()
-        self.usage.close()
-        self.weather.close()
-        self.city_updater.close()
-        if hasattr(self, 'location_dialog') and isValid(self.location_dialog):
-            self.location_dialog.reject()
-        worker = self.monitor
-        self.stop_monitor()
-        for notice in list(self.notices.values()):
-            notice.close()
-        self.notices.clear()
-        self.orbit.close()
-        self.window.close()
-        QApplication.instance().removeEventFilter(self.quit_guard)
-        self.quit_guard.deleteLater()
-        for connection in self.screen_connections:
-            QObject.disconnect(connection)
-        self.screen_connections.clear()
-        if worker is not None and worker.isRunning():
-            # 실행 중 QThread를 자식으로 묶지 않고 종료 신호 뒤 GUI에서 정리합니다.
-            worker.finished.connect(self._finish_closed_gui, Qt.ConnectionType.QueuedConnection)
-            if not worker.isRunning():
-                self._finish_closed_gui()
-        else:
-            self._finish_closed_gui()
-
-    @Slot()
-    def _finish_closed_gui(self):
-        """외부 QThread 참조를 무효화하지 않고 종료된 감시기와 GUI 소유자를 해제합니다."""
-        if self.monitor is not None and self.monitor.isRunning():
-            return
-        self.monitor = None
-        self.gui_owner.deleteLater()
-
-
-def usage_smoke_state(controller):
-    """지연된 신호 인자 대신 최신 스냅샷과 현재 레이아웃의 실제 표시를 대조합니다."""
-    value = controller.usage.snapshot
-    rows = value.get('rows', [])
-    valid = [row for row in rows if row.get('remaining') is not None]
-    expected = min((row['remaining'] for row in valid), default=None)
-    layout = controller.window.usage_rows_layout
-    widgets = [layout.itemAt(i).widget() for i in range(layout.count())]
-    bars = [widget for widget in widgets if isinstance(widget, QProgressBar)]
-    labels = [widget.text() for widget in widgets if isinstance(widget, QLabel) and widget.isVisible()]
-    expected_values = [round(row['remaining'] * 10000) if row.get('remaining') is not None else 0 for row in rows]
-    expected_labels = [remaining_text(row['remaining']) for row in rows]
-    presented = {'badge': controller.orbit.usage_badge, 'fraction': controller.orbit.usage_fraction,
-                 'state': controller.orbit.usage_state, 'bar_values': [bar.value() for bar in bars],
-                 'remaining_labels': [label for label in labels if label in expected_labels]}
-    fresh = not value.get('stale', True) and not value.get('busy', False) and value.get('checked_at') is not None
-    matches = (expected is not None and presented['badge'] == percentage_text(expected)
-               and presented['fraction'] == expected / 100 and presented['state'] == 'fresh'
-               and presented['bar_values'] == expected_values
-               and presented['remaining_labels'] == expected_labels
-               and all(bar.isVisible() and bar.maximum() == 1000000 for bar in bars))
-    return value, presented, bool(fresh and matches)
-
-
-def motion_smoke_stage(status, baseline_count, expired):
-    """실제 GPU 렌더 수를 기준으로 준비·비교 단계를 판정합니다."""
-    if status.get('error'):
-        return 'error'
-    if expired:
-        return 'timeout'
-    if not status.get('running') or not status.get('renderer'):
-        return 'wait'
-    count = status.get('render_count', 0)
-    if baseline_count is None:
-        return 'baseline' if count >= 2 else 'wait'
-    return 'compare' if count >= baseline_count + 2 else 'wait'
-
-
-def main():
-    from safe_update import handle_update_cli
-    result = None if '--ui-smoke-test' in sys.argv[1:] else handle_update_cli(sys.argv[1:])
-    if result is not None:return result
-    parser = argparse.ArgumentParser(description='Codex Orbit · 로컬 모델 변경 투명 궤도')
-    parser.add_argument('--data-dir', type=Path, default=Path(os.environ.get('LOCALAPPDATA', Path.home())) / 'CodexOrbit')
-    parser.add_argument('--sessions', type=Path)
-    parser.add_argument('--ui-smoke-test', action='store_true', help='새 격리 폴더에서 합성 화면 조작 검사 후 종료')
-    parser.add_argument('--smoke-test', action='store_true')
-    parser.add_argument('--workspace-smoke-test', action='store_true', help='새 알림 센터의 격리된 합성 화면 연결 검사')
-    parser.add_argument('--usage-smoke-test', action='store_true', help='실제 계정 잔량과 표시를 조회한 뒤 종료')
-    parser.add_argument('--smoke-report', type=Path)
-    parser.add_argument('--show-details', action='store_true')
-    parser.add_argument('--show-event', help='기존 이력의 이벤트 ID 또는 대상 ID를 다시 표시')
-    args = parser.parse_args()
-    if args.workspace_smoke_test:
-        if '--data-dir' not in sys.argv[1:] or (args.data_dir.exists() and any(args.data_dir.iterdir())):
-            parser.error('새 알림 센터 검사는 명시한 빈 격리 데이터 폴더가 필요합니다.')
-        args.smoke_test = True
-    if args.ui_smoke_test:
-        from ui_smoke32 import run_ui_smoke
-        return run_ui_smoke(args, sys.argv[1:])
-    args.data_dir = args.data_dir.absolute()
-    app = QApplication(sys.argv[:1])
-    app.setApplicationName('Codex Orbit')
-    apply_theme()
-    app.setWindowIcon(QIcon(str(asset('Orbit.ico'))))
-    app.setQuitOnLastWindowClosed(False)
-    effective_sessions = args.sessions or (Path(os.environ.get('CODEX_HOME') or (Path.home() / '.codex')) / 'sessions')
-    stage = 'settings-load'
-    log_error = operation_record(args.data_dir, stage, effective_sessions)
-    try:
-        stage = 'font-load'
-        app.setFont(app_font())
-        families = [app.font().family()]
-        settings = Settings(args.data_dir)
-        if args.sessions:
-            settings.values['sessions'] = str(args.sessions.absolute())
-        effective_sessions = settings.values['sessions']
-        stage = 'lock-acquire'
-        log_error = operation_record(args.data_dir, stage, effective_sessions) or log_error
-        lock = QLockFile(str(args.data_dir / 'app.lock'))
-        if not lock.tryLock(100):
-            raise RuntimeError('같은 데이터 폴더의 Codex Orbit가 이미 실행 중이거나 잠금 파일에 접근할 수 없습니다.')
-        if not (args.smoke_test or args.usage_smoke_test):
-            # 필수 캐시 오류를 UI 구성보다 먼저 알리고 준비 중 변경은 start_monitor에서 다시 검사합니다.
-            stage = 'monitor-preflight'
-            log_error = operation_record(args.data_dir, stage, effective_sessions, lock_acquired=True) or log_error
-            title_catalog(Path(effective_sessions).parent / 'session_index.jsonl', args.data_dir / 'title-cache.json')
-        stage = 'visual-assets-preflight'
-        log_error = operation_record(args.data_dir, stage, effective_sessions, lock_acquired=True) or log_error
-        get_atom_frames()
-        design_for_date(current_date())
-        validate_symbols()
-        stage = 'calendar-motion-prepare'
-        from calendar_motion import prepare_calendar_motion
-        preparation = prepare_calendar_motion()
-        log_error = operation_record(args.data_dir, stage, effective_sessions,
-                                     ready=preparation['ready'], error=preparation['error'] or None,
-                                     renderer=preparation['renderer']) or log_error
-        stage = 'controller-prepare'
-        log_error = operation_record(args.data_dir, stage, effective_sessions, lock_acquired=True) or log_error
-        controller = Controller(settings, start_worker=not (args.smoke_test or args.usage_smoke_test),
-                                start_weather=not (args.smoke_test or args.usage_smoke_test))
-    except Exception as error:
-        log_error = operation_record(args.data_dir, stage + '-failed', effective_sessions, error) or log_error
-        message = str(error) + ('\n시작 운영 기록 실패: ' + log_error if log_error else '')
-        if args.smoke_report:
-            args.smoke_report.write_text(json.dumps({'ok': False, 'error': str(error), 'operation_log_error': log_error}, ensure_ascii=False), encoding='utf-8')
-        else:
-            QMessageBox.critical(None, 'Codex Orbit 시작 실패', message)
-        return 1
-    controller.operation_log_error = operation_record(args.data_dir, 'controller-ready', effective_sessions) or log_error or controller.operation_log_error
-    app.aboutToQuit.connect(controller.close)
-    from calendar_motion import close_calendar_motion
-    app.aboutToQuit.connect(close_calendar_motion)
-    if args.show_details:
-        controller.show()
-    if args.usage_smoke_test and not args.smoke_test:
-        controller.show()
-        controller.window.tabs.setCurrentIndex(1)
-        usage_finished = False
-        def finish_usage(timed_out=False):
-            nonlocal usage_finished
-            if usage_finished:
-                return
-            value, presented, ok = usage_smoke_state(controller)
-            if not ok and not timed_out:
-                return
-            usage_finished = True
-            report = {**value, 'ok': ok, 'frozen': bool(getattr(sys, 'frozen', False)),
-                      'language': get_language(),
-                      'detail_tabs': [controller.window.tabs.tabText(index) for index in range(controller.window.tabs.count())],
-                      'widget_badge': controller.orbit.usage_badge,
-                      'widget_fraction': controller.orbit.usage_fraction,
-                      'widget_state': controller.orbit.usage_state,
-                      'bar_fill_width': usage_bar(controller.orbit.usage_badge,controller.orbit.usage_fraction,controller.orbit.usage_state)[0].width(),
-                      'display_text': controller.window.usage_values.text(),
-                      'display_status': controller.window.usage_status.text(),
-                      'latest': {'checked_at': value.get('checked_at'), 'stale': value.get('stale'),
-                                 'remaining': [row.get('remaining') for row in value.get('rows', [])]},
-                      'presented': presented,
-                      'error': '' if ok else '최신 계정 한도와 현재 화면 표시가 일치하지 않습니다.',
-                      'time': stamp()}
-            if args.smoke_report:
-                controller.orbit.grab().save(str(args.smoke_report.with_suffix('.orbit.png')))
-                controller.window.grab().save(str(args.smoke_report.with_suffix('.details.png')))
-                args.smoke_report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
-            app.exit(0 if ok else 1)
-        controller.usage.changed.connect(lambda _value: QTimer.singleShot(100, finish_usage))
-        QTimer.singleShot(18000, lambda: finish_usage(timed_out=True))
-        controller.usage.start()
-    if args.show_event and not controller.replay_event(args.show_event):
-        controller.window.summary.setText('지정한 이력을 찾지 못했습니다. 감시가 기록을 읽은 뒤 이력에서 확인하세요.')
-    if args.smoke_test:
-        from calendar_motion import calendar_motion_status
-        first = None
-        baseline_count = None
-        # 실제 첫 프레임과 프레임 변화를 요구하되 초기화와 프레임 교환의 서로 다른 총기한을 따릅니다.
-        from calendar_gpu_process import INITIALIZE_TIMEOUT_SECONDS, FRAME_TIMEOUT_SECONDS
-        deadline = time.monotonic() + 2 * INITIALIZE_TIMEOUT_SECONDS + 2 * FRAME_TIMEOUT_SECONDS
-        smoke_timer = QTimer()
-        smoke_timer.setInterval(33)
-        def finish():
-            nonlocal first, baseline_count
-            status = calendar_motion_status()
-            stage = motion_smoke_stage(status, baseline_count, time.monotonic() >= deadline)
-            if stage == 'wait':
-                return
-            if stage == 'baseline':
-                first = controller.orbit.grab().toImage()
-                baseline_count = status['render_count']
-                if args.smoke_report:
-                    first.save(str(args.smoke_report.with_suffix('.frame1.png')))
-                return
-            smoke_timer.stop()
-            second = controller.orbit.grab().toImage()
-            changed = first is not None and hashlib.sha256(bytes(first.constBits())).digest() != hashlib.sha256(bytes(second.constBits())).digest()
-            alpha = first.pixelColor(0, 0).alpha() if first is not None else None
-            error = status.get('error') or ('GPU 프레임 준비가 5초 제한을 넘었습니다.' if stage == 'timeout' else '')
-            if args.smoke_report:
-                second.save(str(args.smoke_report.with_suffix('.frame2.png')))
-            report = {'ok': bool(stage == 'compare' and changed and alpha == 0 and second.pixelColor(0, 0).alpha() == 0 and families),
-                      'frame_changed': changed, 'corner_alpha': alpha,
-                      'gpu': status, 'baseline_render_count': baseline_count, 'error': error,
-                      'translucent': controller.orbit.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground),
-                      'always_on_top': bool(controller.orbit.windowFlags() & Qt.WindowType.WindowStaysOnTopHint),
-                      'font_families': families, 'time': stamp(), 'frozen': bool(getattr(sys, 'frozen', False)),
-                      'language': get_language(),
-                      'detail_tabs': [controller.window.tabs.tabText(index) for index in range(controller.window.tabs.count())]}
-            if args.workspace_smoke_test:
-                try:
-                    from ui_workspace_smoke37 import check_workspace
-                    report['workspace37'] = check_workspace(controller, args.smoke_report.parent)
-                except Exception as error:
-                    report['ok'] = False
-                    report['workspace_error'] = str(error)
-            if args.smoke_report:
-                args.smoke_report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
-            if sys.stdout:
-                print(json.dumps(report, ensure_ascii=False))
-            app.exit(0 if report['ok'] else 1)
-        smoke_timer.timeout.connect(finish)
-        smoke_timer.start()
-    return app.exec()
-
-
-if __name__ == '__main__':
-    sys.exit(main())
+"""Codex Orbit: 독립 회전 위젯과 로컬 변경 기록·사용 한도."""
+import argparse
+from app_version import VERSION
+import hashlib
+import math
+import json
+import os
+from pathlib import Path
+import sys
+import time
+import threading
+from datetime import datetime, timezone, timedelta
+import re
+from collections import deque
+from shiboken6 import isValid
+
+from i18n import (translate as t, get_language, set_language, remember_translations, retranslate_widgets,
+                  available_languages, normalize_language, provider_language)
+from notice_format import (display_model, friendly_effort, previous_field, short_reason, public_text,
+                           public_reason_original, notice_model_label, notice_previous_model,
+                           notice_reason, notice_reason_original, notice_reason_caption)
+from PySide6.QtCore import QEvent, QObject, QLockFile, Qt, QSize, QPoint, QRectF, QThread, QTimer, Signal, Slot, QPropertyAnimation, QParallelAnimationGroup, QEasingCurve
+from PySide6.QtGui import QIcon, QPainter, QPixmap, QColor, QImage, QPen, QPainterPath
+from PySide6.QtWidgets import (QApplication, QDialog,
+                             QFrame, QGridLayout, QHBoxLayout, QLabel, QComboBox,
+                             QListWidget, QListWidgetItem, QMenu, QMessageBox,
+                             QPlainTextEdit, QPushButton, QSplitter, QTabWidget,
+                             QProgressBar, QScrollArea, QScrollBar, QSizePolicy, QSlider, QLayout, QVBoxLayout, QWidget, QLineEdit)
+from emoji_widgets47 import EmojiTextEdit as QPlainTextEdit
+from emoji_widgets47 import EmojiLabel as QLabel
+
+from core import clamp_position, read_jsonl_tail, read_text_strict, title_catalog, resolve_title
+from notifier import Watcher, append_log, atomic_json, stamp, POLL_INTERVAL_SECONDS, MAX_PENDING
+from usage import UsageClient, reset_label
+from weather import WeatherClient, CitySearchClient, PlaceSearchClient, normalize_city
+from holiday_calendar import available_countries, find_countries, country_status, normalize_country
+from visuals import draw_orbit, draw_desktop_orbit, desktop_widget_layout, status_label, usage_bar
+from atom_frames import get_atom_frames
+from calendar_art import design_for_date, current_date
+from brand import brand_image, AnimatedBrand, brand_clock, symbol_icon, with_symbol, validate_symbols
+from theme import apply_theme, set_ui_style, themed_stylesheet
+from ui_layout import OrbitComboBox as QComboBox, EvidenceButton48
+from typography import app_font
+from elements import daily_element
+
+
+EMPTY_HISTORY_GUIDANCE = '변경을 감지하면 이곳에서 전후 값과 공개 이유를 확인할 수 있습니다.\n첫 실행은 과거 기록을 기준선으로 읽으며 과거 알림을 만들지 않습니다.'
+
+
+def validated_motion_speed(value):
+    """설정과 UI의 속도는 유한한 실제 숫자 범위로 제한합니다."""
+    if type(value) not in (int, float) or not .25 <= value <= 3.0 or not math.isfinite(value):
+        raise ValueError(t('회전 속도는 0.25~3배의 유한한 숫자여야 합니다.'))
+    return float(value)
+
+
+def _application_gui_root():
+    """Python 순환 수집과 무관하게 살아 있는 GUI 소유자를 앱에 보관합니다."""
+    application = QApplication.instance()
+    if application is None or QThread.currentThread() != application.thread():
+        raise RuntimeError('GUI 소유자는 QApplication의 메인 스레드에서 생성해야 합니다.')
+    root = getattr(application, '_codex_orbit_gui_root', None)
+    if root is None or not isValid(root):
+        root = QWidget()
+        root.setObjectName('codexOrbitGuiRoot')
+        application._codex_orbit_gui_root = root
+    return root
+
+
+def asset(name):
+    root = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parents[1]))
+    return root / 'assets' / name
+
+
+def operation_record(directory, stage, sessions=None, error=None, **details):
+    """대화 본문 없이 시작·감시 단계와 실제 프로세스 경로를 기록합니다."""
+    value = {'time': stamp(), 'kst': datetime.now(timezone(timedelta(hours=9))).isoformat(),
+             'pid': os.getpid(), 'executable': sys.executable, 'cwd': str(Path.cwd()),
+             'data_dir': str(Path(directory).absolute()),
+             'sessions': str(Path(sessions).absolute()) if sessions is not None else None,
+             'stage': stage, **details}
+    if error is not None:
+        value['error'] = str(error)[:2000]
+    try:
+        append_log(Path(directory) / 'startup.jsonl', value)
+    except Exception as log_error:
+        return str(log_error)
+    return None
+
+
+def model_label(value):
+    if value is None:
+        return t('모델·추론 확인 불가')
+    return display_model(value.get('model')) + " / " + friendly_effort(value.get('effort'))
+
+
+def model_card_label(value):
+    if value is None:
+        return t('모델·추론 확인 불가')
+    return display_model(value.get('model')) + " · " + t('추론') + " " + (friendly_effort(value['effort']) if value.get('effort') else t('확인 불가'))
+
+
+def friendly_model(value):
+    return {'gpt-6.1-sol': 'Sol', 'gpt-6-sol': 'Sol', 'gpt-6-astra': 'Astra',
+            'gpt-6-luna': 'Luna'}.get(value, str(value or t('확인 불가')))
+
+
+
+
+
+
+
+
+
+
+
+
+
+
+ROLE_LABELS = {'main': '부모 조율', 'triage': '작업 분류', 'quick': '간단한 수정',
+               'build': '구현', 'deep': '심층 검토·구현', 'verifier': '독립 검증', 'escalate': '판단 재검토·수리'}
+
+
+def kst_label(value):
+    try:
+        parsed = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
+        if parsed.tzinfo is None:
+            return str(value) + t(' (시간대 미기록)')
+        return parsed.astimezone(timezone(timedelta(hours=9))).strftime('%Y.%m.%d %H:%M:%S KST')
+    except ValueError:
+        return str(value or t('확인 불가'))
+
+
+
+
+def event_kind(event):
+    if event.get('kind') == 'speed':
+        return t('패스트 모드 첫 확인') if event.get('speed_before') is None else t('패스트 모드 변경')
+    if event.get('kind') == 'activity':
+        return {'assigned':t('새 작업 배정'), 'resumed':t('작업 재개')}.get(event.get('activity_type'), t('작업 활동 관측'))
+    if event.get('kind') == 'settings':
+        if event.get('before') is None:
+            return t('자식 작업자 첫 선택 설정 관측') if event.get('parent') else t('채팅 선택 설정 첫 관측')
+        return configuration_change_label(event) + ' · ' + t('선택 설정')
+    if event.get('assignment_type') == 'replacement':
+        return t('새 작업자 배정 · 이전 작업자 교체')
+    if event.get('before') is None:
+        return t('자식 작업자 첫 관측') if event.get('parent') else t('첫 관측')
+    return configuration_change_label(event)
+
+
+def configuration_change_label(event):
+    before, after = event.get('before'), event.get('after')
+    if before is None or after is None:
+        return t('설정 관측 · 현재 값 확인 불가')
+    model_changed = before.get('model') != after.get('model')
+    effort_changed = before.get('effort') != after.get('effort')
+    if model_changed and effort_changed:
+        return t('모델 · 추론 강도 변경')
+    if model_changed:
+        return t('모델 변경')
+    return t('추론 강도 변경') if effort_changed else t('설정 유지')
+
+
+
+
+def task_explanation(event, limit=360):
+    from notice_format import task_display
+    return task_display(event,limit)
+
+
+def selection_explanation(event):
+    """공개된 작업 목적을 모델 선택 이유로 바꾸어 말하지 않습니다."""
+    text = public_text(event.get('reason'), '', 1200)
+    match = re.search(r'(?:모델(?:·추론 강도)? 선택 이유|선택 이유)\s*[:：]\s*([^\n]+)', text)
+    return (t('선택 이유: ')+match.group(1).strip()) if match else t('모델·추론 강도 선택 이유는 공개되지 않았습니다.')
+
+
+def event_accent(event):
+    if event.get('kind') == 'activity':
+        return '#11764f' if event.get('activity_type') == 'assigned' else '#915024'
+    before, after = event.get('before') or {}, event.get('after') or {}
+    if event.get('before') is None:
+        return '#496578'
+    if before.get('model') != after.get('model'):
+        return '#70499d'
+    return '#1a6b83' if before.get('effort') != after.get('effort') else '#496578'
+
+
+def activity_message(event):
+    if event.get('kind') != 'activity':
+        return ''
+    role = t(ROLE_LABELS.get(event.get('role'), '담당'))
+    return (t('기존 {role} 작업자에게 다시 맡겼어요.', role=role) if event.get('activity_type') == 'resumed'
+            else t('{role} 작업자에게 새 작업을 맡겼어요.', role=role))
+
+
+def history_label(event):
+    from orbit_features import clean_chat_title
+    title = clean_chat_title(str(event.get('chat_name') or t('채팅 제목 확인 불가')))
+    # Keep the list scannable; the selected card owns the full task and reason.
+    return title+'\n'+notice_plain(event_kind(event))
+
+
+def event_icon(event):
+    image = QImage(16,16,QImage.Format.Format_ARGB32_Premultiplied)
+    image.fill(Qt.GlobalColor.transparent)
+    painter = QPainter(image)
+    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
+    painter.setPen(Qt.PenStyle.NoPen)
+    painter.setBrush(QColor(event_accent(event)))
+    painter.drawEllipse(3,3,10,10)
+    painter.end()
+    return QIcon(QPixmap.fromImage(image))
+
+
+
+
+def event_description(event):
+    return '\n'.join([
+        t('채팅') + ': ' + str(event.get('chat_name') or event.get('target', t('확인 불가'))),
+        t('채팅 ID') + ': ' + str(event.get('parent') or event.get('target') or t('확인 불가')),
+        t('작업자 ID') + ': ' + str(event.get('target') if event.get('parent') else t('해당 없음')),
+        t('구분') + ': ' + (t('자식 작업') if event.get('parent') else t('main 또는 부모 정보 미기록')),
+        t('역할') + ': ' + str(event.get('role', t('확인 불가'))),
+        t('작업 이름') + ': ' + str(event.get('task_name') or t('기록 없음')),
+        t('부모 ID') + ': ' + str(event.get('parent') or t('기록 없음')),
+        t('작업 경로') + ': ' + str(event.get('agent_path') or t('기록 없음')),
+        t('제목 출처') + ': ' + str(event.get('title_source') or t('확인 불가')),
+        t('제목 확인 시각') + ': ' + kst_label(event.get('title_checked_at')),
+        t('호출 ID') + ': ' + str(event.get('call_id') or t('기록 없음')),
+        t('활동 종류') + ': ' + str(event.get('activity_type') or t('해당 없음')),
+        t('맡긴 일') + ': ' + task_explanation(event, 2000),
+        t('작업 설명 출처') + ': ' + str(event.get('task_source') or t('기록 없음')),
+        t('활동 근거') + ': ' + str(event.get('assignment_evidence') or t('해당 없음')),
+        t('요청 설정') + ': ' + str(event.get('requested') or t('기록 없음')),
+        t('이유 호출 ID') + ': ' + str(event.get('reason_call_id') or t('기록 없음')),
+        t('변경 전') + ': ' + (t('이전 기록 없음') if event.get('before') is None else model_label(event['before'])),
+        t('변경 후') + ': ' + model_label(event.get('after')),
+        t('감지 시각') + ': ' + kst_label(event.get('time')),
+        t('원본 기록 시각') + ': ' + kst_label(event.get('source_time')),
+        t('기록 종류') + ': ' + str(event.get('kind', t('확인 불가'))),
+        '', t('공개 이유 원문'), public_reason_original(event),
+        '', t('모델·추론 강도 선택 이유'), selection_explanation(event),
+        '', t('근거 수준'), str(event.get('evidence') or t('확인 불가')),
+        '', t('선택 설정 관측 근거'), str(event.get('configuration_evidence') or t('해당 없음')),
+        '', t('표시 기록'), str(event.get('delivery') or t('앱 표시 요청; 사용자 수신 미확인')),
+        '', t('로컬 기록과 공개 이유의 연결 근거입니다. 서버 모델 신원이나 비공개 추론을 증명하지 않습니다.')
+    ])
+
+
+def weather_number_text(value):
+    """표시만 소수 둘째 자리 아래를 버리고 저장된 관측값은 바꾸지 않습니다."""
+    from decimal import Decimal, ROUND_DOWN, localcontext
+    if type(value) not in (int, float) or not math.isfinite(value):
+        return '—'
+    with localcontext() as context:
+        context.prec = 330
+        text = format(Decimal(str(value)).quantize(Decimal('0.01'), rounding=ROUND_DOWN), 'f')
+    return text.rstrip('0').rstrip('.') if '.' in text else text
+
+
+def percentage_text(value):
+    from percentage_display import percentage_text as display
+    return display(value)
+
+
+def percentage_tooltip(value):
+    from percentage_display import percentage_tooltip as display
+    return display(value)
+
+
+def remaining_text(value):
+    from percentage_display import usage_percentage
+    return t('{percent} 남음',percent=usage_percentage(value)) if value is not None else t('잔량 미확인')
+
+
+def weather_widget_text(value):
+    """기온과 부가정보를 분리하고 일출·일몰은 제공된 지역 시간대로만 표시합니다."""
+    temperature = value.get('temperature')
+    code = value.get('weather_code')
+    if code is None:
+        description = t('날씨 미확인')
+    else:
+        from weather import weather_description
+        description = t(weather_description(code, 'ko'))
+    primary = (weather_number_text(temperature)+'℃' if type(temperature) in (int,float) and math.isfinite(temperature) else t('기온 미확인')) + ' · ' + description
+    stale = bool(value.get('stale')) and temperature is not None
+    if stale:
+        checked=value.get('checked_at')
+        checked_label=(datetime.fromtimestamp(checked).astimezone().strftime('%m/%d %H:%M')
+                       if type(checked) in (int,float) and math.isfinite(checked) and checked>0 else t('미확인'))
+        primary += t('  ·  최종 조회: ')+checked_label
+    humidity = value.get('humidity')
+    humidity_text = percentage_text(humidity)
+    offset = value.get('utc_offset_seconds')
+    from weather import weather_sun_time
+    def local_time(key):return weather_sun_time(value.get(key), offset)
+    rain = value.get('precipitation')
+    interval = value.get('precipitation_interval_seconds')
+    valid_rain = (type(rain) in (int, float) and math.isfinite(rain) and rain >= 0
+                  and type(interval) is int and interval > 0)
+    rain_text = weather_number_text(rain)+' mm' if valid_rain else '—'
+    interval_text = (t('직전 {minutes:g}분').format(minutes=interval // 60) if interval % 60 == 0
+                     else t('직전 {seconds}초').format(seconds=interval)) if valid_rain else ''
+    rain_label = t('강수 ')
+    extras = (t('습도 ')+humidity_text+' · '+rain_label+rain_text+
+              (' ('+interval_text+')' if interval_text else ''),
+              t('일출 ')+local_time('sunrise')+' · '+t('일몰 ')+local_time('sunset'))
+    return primary, extras
+
+
+def desktop_weather_metrics(value):
+    """Compact values use provider fields, never parse translated display text."""
+    from weather import weather_sun_time
+    rain=value.get('precipitation');interval=value.get('precipitation_interval_seconds')
+    valid=type(rain) in (int,float) and math.isfinite(rain) and rain>=0 and type(interval) is int and interval>0
+    return dict(humidity=percentage_text(value.get('humidity')),
+        precipitation=weather_number_text(rain)+' mm' if valid else '—',
+        sunrise=weather_sun_time(value.get('sunrise'),value.get('utc_offset_seconds')),
+        sunset=weather_sun_time(value.get('sunset'),value.get('utc_offset_seconds')))
+
+
+def regional_calendar_date():
+    """제목과 그림에 같은 공통 지역 날짜를 사용합니다."""
+    from calendar_motion import get_calendar_date
+    return get_calendar_date()
+
+
+def validated_theme_country(value):
+    """검색 목록에 실제로 존재하는 국가·지역 코드만 사용합니다."""
+    code = normalize_country(value)
+    if not any(row['code'] == code for row in available_countries()):
+        raise ValueError(t('국가 목록에서 선택해 주세요.'))
+    return code
+
+
+class Settings:
+    def __init__(self, directory):
+        self.directory = Path(directory)
+        self.directory.mkdir(parents=True, exist_ok=True)
+        self.path = self.directory / 'settings.json'
+        home = Path(os.environ.get('CODEX_HOME') or (Path.home() / '.codex'))
+        self.values = {'sessions': str(home / 'sessions'), 'theme': '자동', 'popup': True, 'notice_timeout_ms': 30000, 'notice_position': 'bottom_right', 'language': 'ko', 'motion_speed': 1.0, 'weather_location': None, 'theme_country_mode': 'auto', 'theme_country': 'KR','special_mode':'auto'}
+        if self.path.exists():
+            value = json.loads(read_text_strict(self.path))
+            if not isinstance(value, dict):
+                raise ValueError('앱 설정은 JSON 객체여야 합니다.')
+            self.values.update(value)
+        if self.values.get('special_mode') not in ('auto','country','city','monthly'):self.values['special_mode']='auto'
+        # Revision 48 removes the model observatory; preserve every other preference.
+        if 'scene_mode' in self.values:self.values['scene_mode']='calendar'
+        if self.values.get('holiday_priority_version')!=2:
+            self.values.update(special_mode='auto',holiday_priority_version=2)
+        self.values['language'] = normalize_language(self.values.get('language'))
+        if self.values.get('notice_position') not in ('top_left', 'bottom_left', 'top_right', 'bottom_right'):
+            self.values['notice_position'] = 'bottom_right'
+        try:
+            self.values['motion_speed'] = validated_motion_speed(self.values['motion_speed'])
+        except ValueError:
+            self.values['motion_speed'] = 1.0
+
+    def save(self):
+        atomic_json(self.path, self.values)
+
+
+class NoticeDelivery:
+    """Qt 예약 호출을 포함한 미처리 전달 수를 스레드 사이에서 제한합니다."""
+    def __init__(self):
+        self.lock = threading.Lock()
+        self.tickets = set()
+        self.closed = False
+
+    def acquire(self):
+        with self.lock:
+            if self.closed or len(self.tickets) >= MAX_PENDING:
+                raise RuntimeError('알림 전달 대기 한도 또는 종료 상태: 다음 감시 주기에 재시도합니다.')
+            ticket = NoticeTicket(self)
+            self.tickets.add(ticket)
+            return ticket
+
+    def available(self):
+        with self.lock:
+            return MAX_PENDING - len(self.tickets)
+
+    def close(self):
+        with self.lock:
+            self.closed = True
+            self.tickets.clear()
+
+
+class NoticeTicket:
+    """중복 반환과 종료 뒤 도착한 신호도 같은 한도를 다시 늘리지 않습니다."""
+    def __init__(self, gate):
+        self.gate = gate
+
+    def release(self):
+        with self.gate.lock:
+            self.gate.tickets.discard(self)
+
+
+class Monitor(QThread):
+    notification = Signal((dict,), (object, dict))
+    status = Signal(dict)
+    enriched = Signal(list)
+    lifecycle_event = Signal(dict)
+
+    def __init__(self, sessions, directory):
+        super().__init__()
+        self.sessions = Path(sessions)
+        key = hashlib.sha256(str(self.sessions.absolute()).encode('utf-8')).hexdigest()[:16]
+        self.work = Path(directory) / 'watches' / key
+        self.directory = Path(directory)
+        self.cache_path = Path(directory) / 'title-cache.json'
+        self.titles = {}
+        self.recent_errors = deque(maxlen=5)
+        self.delivery_gate = None
+
+    def send(self, event):
+        value = resolve_title(event, self.titles)
+        value['delivery'] = '앱 표시 요청; 사용자 수신 미확인'
+        if self.delivery_gate is None:
+            self.notification.emit(value)
+        else:
+            ticket = self.delivery_gate.acquire()
+            try:
+                self.notification[object, dict].emit(ticket, value)
+            except Exception:
+                ticket.release()
+                raise
+        return value['delivery']
+
+    def run(self):
+        watcher = None
+        try:
+            from monitor_reads48 import MonitorReadCache
+            read_cache=MonitorReadCache()
+            watcher = Watcher(self.sessions, self.work, self.send)
+            last_enriched = None
+            while not self.isInterruptionRequested():
+                try:
+                    watcher.diagnostic_failures.clear()
+                    if not self.sessions.is_dir():
+                        raise FileNotFoundError('세션 폴더가 없거나 접근할 수 없습니다: ' + str(self.sessions))
+                    self.titles = read_cache.titles(self.sessions.parent / 'session_index.jsonl', self.cache_path)
+                    watcher.poll()
+                    for lifecycle in watcher.drain_lifecycle():
+                        self.lifecycle_event.emit(resolve_title(lifecycle, self.titles))
+                    history, _ = read_cache.tail(self.work / 'history.jsonl')
+                    values = []
+                    for event in history:
+                        if event.get('reason') == '확인 불가':
+                            watcher.lookup_parent_reason(event)
+                        values.append(resolve_title(watcher.enrich_event(event), self.titles))
+                    # 감지·오류·상태 주기는 유지하고 같은 이력의 GUI 예약 호출만 반복하지 않습니다.
+                    if values != last_enriched:
+                        self.enriched.emit(values)
+                        last_enriched = values
+                    atomic_json(watcher.state_path, watcher.state)
+                    diagnostics, problems = read_cache.tail(self.work / 'diagnostics.jsonl', max_records=5)
+                    remaining = sum(max(0, info.get('baseline_end', 0) - info['offset'])
+                                    for info in watcher.state['files'].values())
+                    remaining += max(0, watcher.state.get('activity_replay_remaining_bytes', 0))
+                    status = {'time': stamp(), 'state': '기준선 준비 중' if remaining else '감시 중', 'sessions': str(self.sessions),
+                              'files': len(watcher.state['files']), 'pending': len(watcher.state['pending']),
+                              'chats': len(watcher.state['models']),
+                              'baseline_remaining_bytes': remaining,
+                              'diagnostics': diagnostics, 'read_problems': problems,
+                              'recent_errors': list(self.recent_errors)}
+                    if watcher.diagnostic_failures:
+                        status['state'] = '오류 · 진단 기록 실패 · 다음 주기 재시도'
+                        status['diagnostic_write_failures'] = list(watcher.diagnostic_failures)
+                        self.recent_errors.extend(watcher.diagnostic_failures)
+                        status['recent_errors'] = list(self.recent_errors)
+                        for failure in watcher.diagnostic_failures:
+                            log_error = operation_record(self.directory, 'monitor-diagnostic-failed', self.sessions,
+                                                         failure['error'], diagnostic_error=failure['diagnostic_error'])
+                            if log_error:
+                                status['operation_log_error'] = log_error
+                    self.status.emit(status)
+                    atomic_json(self.work / 'heartbeat.json', status)
+                except Exception as error:
+                    self.report_failure(error, watcher)
+                for _ in range(max(1, round(POLL_INTERVAL_SECONDS / 0.1))):
+                    if self.isInterruptionRequested():
+                        break
+                    self.msleep(100)
+        except Exception as error:
+            self.report_failure(error, watcher, stopped=True)
+
+    def report_failure(self, error, watcher, stopped=False):
+        value = {'time': stamp(), 'state': '감시 중단 · 상태 점검 필요' if stopped else '오류 · 다음 주기 재시도',
+                 'error': str(error), 'sessions': str(self.sessions)}
+        if watcher is not None:
+            try:
+                diagnostic_failure = watcher.diagnostic(error)
+                if diagnostic_failure:
+                    value['diagnostic_error'] = diagnostic_failure['diagnostic_error']
+                    value['state'] += ' · 진단 기록 실패'
+            except Exception as diagnostic_error:
+                value['diagnostic_error'] = str(diagnostic_error)
+                value['state'] += ' · 진단 기록 실패'
+        log_error = operation_record(self.directory, 'monitor-stopped' if stopped else 'monitor-retry',
+                                     self.sessions, error, diagnostic_error=value.get('diagnostic_error'))
+        if log_error:
+            value['operation_log_error'] = log_error
+        self.recent_errors.append(dict(value))
+        self.status.emit(value)
+
+
+class OrbitWidget(QWidget):
+    def showEvent(self, event):
+        super().showEvent(event)
+        from calendar_motion import set_calendar_motion_visible
+        set_calendar_motion_visible(self, True)
+        self._request_motion_size()
+        if hasattr(self,'timer'):self.timer.start()
+
+    def hideEvent(self, event):
+        from calendar_motion import set_calendar_motion_visible
+        set_calendar_motion_visible(self, False)
+        if hasattr(self,'timer'):self.timer.stop()
+        super().hideEvent(event)
+
+    def closeEvent(self, event):
+        from calendar_motion import set_calendar_motion_visible
+        set_calendar_motion_visible(self, False)
+        if hasattr(self,'timer'):self.timer.stop()
+        super().closeEvent(event)
+
+    def __init__(self, settings, details, quit_app, parent=None):
+        super().__init__(parent if parent is not None else _application_gui_root(),
+                         Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
+        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
+        self.setWindowTitle('Codex Orbit')
+        self.setMinimumSize(180, 250)
+        self.settings, self.details = settings, details
+        self.theme_country = validated_theme_country(settings.values.get('theme_country', 'KR'))
+        self.city_ref = None
+        self.language_changed = lambda language: None
+        self.motion_speed_changed = lambda value: None
+        self.special_mode_changed = lambda value: None
+        size = settings.values.get('size', [220, 432])
+        if not isinstance(size, (list, tuple)) or len(size) != 2 or any(type(v) is not int for v in size):
+            size = [220, 432]
+        self.resize(max(180, min(size[0], 4096)), max(250, min(size[1], 4096)))
+        self.quit_app = quit_app
+        self.origin_time = brand_clock().origin
+        self.render_time = None
+        self.healthy = False
+        self.unread = False
+        self.usage_badge = '—'
+        self.usage_fraction = None
+        self.usage_state = 'unknown'
+        self.weather_text = t('기온 미확인')
+        self.weather_extras = ()
+        self.weather_metrics = None
+        self.location_text = t('위치 정보 없음')
+        self.weather_tooltip = ''
+        self.usage_tooltip = ''
+        self._desktop_content_height48=self.height()
+        self._desktop_canvas_width48=self.width()
+        self.desktop_scroll48=QScrollBar(Qt.Orientation.Vertical,self)
+        self.desktop_scroll48.setObjectName('desktopOverflow48')
+        self.desktop_scroll48.setAccessibleName(t('자세히 보기'))
+        self.desktop_scroll48.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
+        self.desktop_scroll48.valueChanged.connect(self.update)
+        set_ui_style(self.desktop_scroll48,'QScrollBar#desktopOverflow48 {background:transparent;}')
+        self.desktop_scroll48.hide()
+        self.press_global = None
+        self.dragged = False
+        self.resize_edges = (False, False)
+        self.setCursor(Qt.CursorShape.OpenHandCursor)
+        self.setMouseTracking(True)
+        self.setToolTip(t('Codex Orbit · 클릭: 상세 · 드래그: 이동 · 오른쪽/아래 가장자리: 크기 조절 · 우클릭: 기록/종료'))
+        self.timer = QTimer(self)
+        self.timer.timeout.connect(self._refresh_static_clock)
+        self.timer.start(1000)
+        self.restore_position()
+        for screen in QApplication.screens():
+            screen.availableGeometryChanged.connect(self.restore_position)
+        QApplication.instance().screenRemoved.connect(self.restore_position)
+
+    def restore_position(self, *_):
+        screens = [screen.availableGeometry() for screen in QApplication.screens()]
+        value = self.settings.values.get('position', [900000, 900000])
+        if not isinstance(value, (list, tuple)) or len(value) != 2 or any(type(v) is not int for v in value):
+            value = [900000, 900000]
+        if not screens:
+            self.move(24, 24)
+            return
+        screen = next((r for r in screens if r.contains(value[0], value[1])), None)
+        if screen is None:
+            screen = screens[0]
+            value = [screen.left() + 24, screen.top() + 24]
+        self.resize(min(self.width(), max(self.minimumWidth(), screen.width())),
+                    min(self.height(), max(self.minimumHeight(), screen.height())))
+        x = max(screen.left(), min(value[0], screen.right() + 1 - self.width()))
+        y = max(screen.top(), min(value[1], screen.bottom() + 1 - self.height()))
+        self.move(x, y)
+
+    def clock_text(self):
+        from calendar_motion import get_calendar_utc_offset
+        offset=get_calendar_utc_offset()
+        return datetime.now(timezone(timedelta(seconds=9*3600 if offset is None else offset))).strftime('%H:%M:%S')
+
+    def _refresh_static_clock(self):
+        from calendar_motion import calendar_motion_status
+        status=calendar_motion_status()
+        self.update()  # 모션이 정지되어도 시각·기온·잔량 표시는 갱신합니다.
+
+    @Slot()
+    def calendar_frame_ready(self):
+        if self.isVisible():self.update()
+
+    def _request_motion_size(self):
+        if not hasattr(self,'timer') or not self.isVisible() or getattr(self,'_fitting_desktop48',False):return
+        self._fitting_desktop48=True
+        try:
+            from calendar_motion import set_calendar_motion_size
+            from design_names48 import display_design_name
+            design=design_for_date(regional_calendar_date(),country=self.theme_country,city_ref=self.city_ref)
+            title=display_design_name(design)
+            options=dict(show_weather=True,show_location=True,text_scale=self.settings.values.get('text_scale',100)/100,
+                weather_extras=self.weather_extras,clock_text=self.clock_text(),weather_text=self.weather_text,
+                fraction=self.usage_fraction,state=self.usage_state,calendar_date=design.date.strftime('%Y/%m/%d'),
+                weather_metrics=self.weather_metrics,location_text=self.location_text)
+            area=self._desktop_available_geometry()
+            if area is not None:
+                from desktop_fit48 import fit_desktop_layout
+                fitted=fit_desktop_layout(self.width(),self.height(),title,area.width(),area.height(),**options)
+                reserve=0
+                if fitted['scroll_required']:
+                    reserve=min(12,max(0,area.width()-180))
+                    fitted=fit_desktop_layout(max(180,self.width()-reserve),self.height(),title,
+                        max(180,area.width()-reserve),area.height(),**options)
+                layout=fitted['layout'];self.desktop_fits_screen48=fitted['fits']
+                self._desktop_content_height48=fitted['content_height']
+                self._desktop_canvas_width48=fitted['width']
+                self.setMinimumHeight(min(layout['minimum_height'],area.height()));self.resize(fitted['width']+reserve,fitted['height'])
+                self.move(max(area.left(),min(self.x(),area.right()+1-self.width())),
+                          max(area.top(),min(self.y(),area.bottom()+1-self.height())))
+            else:
+                layout=desktop_widget_layout(self.width(),self.height(),title,**options)
+                self.setMinimumHeight(layout['minimum_height'])
+                self._desktop_content_height48=self.height()
+                self._desktop_canvas_width48=self.width()
+            overflow=max(0,self._desktop_content_height48-self.height())
+            self.desktop_scroll48.setRange(0,overflow);self.desktop_scroll48.setPageStep(self.height())
+            self.desktop_scroll48.setSingleStep(round(36*options['text_scale']))
+            self.desktop_scroll48.setGeometry(self.width()-12,8,8,max(1,self.height()-16))
+            self.desktop_scroll48.setVisible(bool(overflow));self.desktop_scroll48.raise_()
+            size=max(32,min(2160,round(layout['art'].width()*self.devicePixelRatioF())))
+            set_calendar_motion_size(self,size)
+        finally:self._fitting_desktop48=False
+
+    def _desktop_available_geometry(self):
+        screen=QApplication.screenAt(self.pos()) or self.screen() or QApplication.primaryScreen()
+        return screen.availableGeometry() if screen is not None else None
+
+    def wheelEvent(self,event):
+        if self.desktop_scroll48.isVisible():
+            delta=event.pixelDelta().y() or event.angleDelta().y()/120*self.desktop_scroll48.singleStep()
+            self.desktop_scroll48.setValue(self.desktop_scroll48.value()-round(delta));event.accept()
+        else:super().wheelEvent(event)
+
+    def resizeEvent(self,event):
+        super().resizeEvent(event)
+        self._request_motion_size()
+
+    def refresh_tooltip(self):
+        self.setToolTip(self.usage_tooltip + '\n' + self.weather_tooltip +
+                        t('\n감시 상태: ') + status_label(self.healthy, self.unread))
+        if hasattr(self, 'health37'):
+            self.setToolTip(self.toolTip() + '\n' + self.health37['label'])
+        if getattr(self,'network_sync_text',''):self.setToolTip(self.toolTip()+'\n'+self.network_sync_text)
+
+    def paintEvent(self, _):
+        self.refresh_tooltip()
+        elapsed = self.render_time if self.render_time is not None else time.monotonic() - self.origin_time
+        painter = QPainter(self)
+        try:
+            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
+            from calendar_motion import get_calendar_frame,record_calendar_presentation
+            design = design_for_date(regional_calendar_date(),country=self.theme_country,city_ref=self.city_ref)
+            if hasattr(self,'experience') and self.settings.values.get('scene_mode','calendar')=='observatory':
+                from dataclasses import replace
+                model=self.experience.scene.get('model')
+                name={'gpt-6.1-sol':'Sol','gpt-6-sol':'Sol','gpt-6-astra':'Astra','gpt-6.1-terra':'Terra','gpt-6-luna':'Luna'}.get(model,t('모델 확인 불가'))
+                design=replace(design,title=name,accent='#77c9aa')
+            source=get_calendar_frame(elapsed)
+            from visuals import DesktopOverlayCache
+            if not hasattr(self, '_desktop_overlay_cache'):
+                self._desktop_overlay_cache = DesktopOverlayCache()
+            painter.save()
+            try:
+                painter.translate(0,-self.desktop_scroll48.value())
+                draw_desktop_orbit(painter, self._desktop_canvas_width48, max(self.height(),self._desktop_content_height48), source, design,
+                                   self.usage_fraction, self.usage_state, self.clock_text(), self.weather_text, self.location_text,
+                                   cache=self._desktop_overlay_cache,text_scale=self.settings.values.get('text_scale',100)/100,weather_extras=self.weather_extras,weather_metrics=self.weather_metrics)
+            finally:painter.restore()
+            record_calendar_presentation(self,source)
+            from theme import colors
+            painter.setPen(QColor(colors()['muted']))
+            painter.drawLine(self.width()-4, self.height()//2-12, self.width()-4, self.height()//2+12)
+            painter.drawLine(self.width()//2-12, self.height()-4, self.width()//2+12, self.height()-4)
+            for offset in (5, 9, 13):
+                painter.drawLine(self.width()-offset, self.height()-3, self.width()-3, self.height()-offset)
+        finally:
+            # 그리기 구간을 벗어나기 전에 모의 호출이 보관한 참조도 비활성화합니다.
+            painter.end()
+
+    def mousePressEvent(self, event):
+        if event.button() == Qt.MouseButton.LeftButton:
+            self.press_global = event.globalPosition().toPoint()
+            self.press_position = self.pos()
+            self.press_size = self.size()
+            point = event.position()
+            self.resize_edges = (point.x() >= self.width()-14, point.y() >= self.height()-14)
+            self.dragged = False
+            self.setCursor(Qt.CursorShape.SizeFDiagCursor if all(self.resize_edges) else
+                           Qt.CursorShape.SizeHorCursor if self.resize_edges[0] else
+                           Qt.CursorShape.SizeVerCursor if self.resize_edges[1] else Qt.CursorShape.ClosedHandCursor)
+
+    def mouseMoveEvent(self, event):
+        if self.press_global is None:
+            point = event.position()
+            if hasattr(self,'experience'):
+                self.experience.pointer=[point.x()/max(1,self.width())*2-1,point.y()/max(1,self.height())*2-1]
+                self.experience.feed_scene()
+            right = point.x() >= self.width()-14
+            bottom = point.y() >= self.height()-14
+            self.setCursor(Qt.CursorShape.SizeFDiagCursor if right and bottom else
+                           Qt.CursorShape.SizeHorCursor if right else
+                           Qt.CursorShape.SizeVerCursor if bottom else Qt.CursorShape.OpenHandCursor)
+        if self.press_global is not None and event.buttons() & Qt.MouseButton.LeftButton:
+            delta = event.globalPosition().toPoint() - self.press_global
+            if delta.manhattanLength() > QApplication.startDragDistance():
+                self.dragged = True
+            if self.dragged:
+                if any(self.resize_edges):
+                    screen = QApplication.screenAt(self.pos()) or QApplication.primaryScreen()
+                    rect = screen.availableGeometry() if screen else None
+                    width = self.press_size.width() + (delta.x() if self.resize_edges[0] else 0)
+                    height = self.press_size.height() + (delta.y() if self.resize_edges[1] else 0)
+                    if rect:
+                        width = min(width, rect.right()+1-self.x())
+                        height = min(height, rect.bottom()+1-self.y())
+                    self.resize(max(self.minimumWidth(), width), max(self.minimumHeight(), height))
+                else:
+                    self.move(self.press_position + delta)
+
+    def mouseReleaseEvent(self, event):
+        if event.button() == Qt.MouseButton.LeftButton and self.press_global is not None:
+            self.press_global = None
+            self.setCursor(Qt.CursorShape.OpenHandCursor)
+            if self.dragged:
+                self.settings.values['position'] = [self.x(), self.y()]
+                if any(self.resize_edges):
+                    self.settings.values['size'] = [self.width(), self.height()]
+                self.restore_position()
+                self.settings.values['position'] = [self.x(), self.y()]
+                try:
+                    self.settings.save()
+                except Exception as error:
+                    QMessageBox.warning(self, '위젯 설정 저장 실패', str(error))
+            elif not any(self.resize_edges):
+                self.unread = False
+                if hasattr(self,'experience') and self.settings.values.get('scene_mode','calendar')=='observatory':
+                    layout=desktop_widget_layout(self.width(),self.height(),'',True,True,text_scale=self.settings.values.get('text_scale',100)/100,weather_extras=self.weather_extras,clock_text=self.clock_text(),weather_text=self.weather_text,fraction=self.usage_fraction,state=self.usage_state)
+                    art=layout['art'];point=event.position()
+                    self.experience.hit((point.x()-art.x())/max(1,art.width()),(point.y()-art.y())/max(1,art.height()))
+                else:self.details()
+            self.resize_edges = (False, False)
+
+    def enterEvent(self, event):
+        if hasattr(self,'experience'):self.experience.expand()
+        super().enterEvent(event)
+
+    def leaveEvent(self, event):
+        if hasattr(self,'experience'):QTimer.singleShot(900, self._dock_if_outside)
+        super().leaveEvent(event)
+
+    def _dock_if_outside(self):

```
