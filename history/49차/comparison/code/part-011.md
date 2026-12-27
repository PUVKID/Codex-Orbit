# Full comparison

[Index](README.md) · [Previous](part-010.md) · [Next](part-012.md)

```diff
+        set_ui_style(self.summary,'color:#55736b;font-size:11px;')
+        self.summary.setTextFormat(Qt.TextFormat.PlainText)
+        self.summary.setWordWrap(True)
+        self.summary.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
+        layout.addWidget(self.summary)
+        self.notice_summary = QLabel(t('알림 대기 0건'))
+        set_ui_style(self.notice_summary,'color:#55736b;font-size:11px;')
+        layout.addWidget(self.notice_summary)
+        self.notice_summary.setWordWrap(True)
+        split = QSplitter();self.history_splitter=split
+        self.history_layout_timer=QTimer(self);self.history_layout_timer.setSingleShot(True);self.history_layout_timer.timeout.connect(self.update_history_layout)
+        self.history = QListWidget()
+        self.history.setObjectName('historyList')
+        self.history.setWordWrap(True)
+        self.history.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
+        self.history.currentItemChanged.connect(self.select_event)
+        panel = QWidget();panel.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        cards = QVBoxLayout(panel)
+        cards.setContentsMargins(16, 6, 0, 0)
+        cards.setSizeConstraint(QLayout.SizeConstraint.SetMinAndMaxSize)
+        self.card = QFrame()
+        self.card.setObjectName('eventCard')
+        self.card.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Minimum)
+        card_layout = QVBoxLayout(self.card)
+        card_layout.setContentsMargins(18, 16, 18, 16)
+        card_layout.setSpacing(8)
+        self.chat_title = QLabel(t('변경을 기다리고 있습니다'))
+        set_ui_style(self.chat_title,'font-size:20px;font-weight:700;color:#193c36;padding:0;')
+        self.change_heading = QLabel(t('변경을 기다리고 있습니다'))
+        set_ui_style(self.change_heading,'font-size:13px;color:#14785d;padding:5px 8px;')
+        self.model_previous = NoticeValue()
+        self.model_transition = self.model_previous
+        self.model_current = NoticeValue()
+        self.effort_previous = NoticeValue()
+        self.effort_transition = self.effort_previous
+        self.effort_current = NoticeValue()
+        self.before_value = QLabel(t('변경 전  ·  —'))
+        self.after_value = QLabel(t('변경 후  ·  —'))
+        set_ui_style(self.after_value,'font-size:12px;color:#55736b;padding:0;')
+        set_ui_style(self.before_value,'font-size:12px;color:#55736b;')
+        self.activity_message = QLabel()
+        self.activity_message.setWordWrap(True)
+        set_ui_style(self.activity_message,'font-size:13px;color:#193c36;padding:0;')
+        self.activity_message.hide()
+        self.task_value = QLabel(t('공개된 작업 설명을 기다립니다.'))
+        self.selection_reason = QLabel(t('모델·추론 강도 선택 이유는 공개되지 않았습니다.'))
+        set_ui_style(self.task_value,'font-size:13px;color:#193c36;padding:0;')
+        set_ui_style(self.selection_reason,'font-size:11px;color:#55736b;padding:4px 0;')
+        self.reason_title = QLabel(t('왜 맡겼나요? · 공개 설명'))
+        set_ui_style(self.reason_title,'color:#355c50;font-size:11px;padding-top:10px;')
+        self.reason_value = QLabel(t('첫 실행은 과거 기록을 기준선으로 읽으며 과거 알림을 만들지 않습니다.'))
+        set_ui_style(self.reason_value,'font-size:14px;color:#193c36;padding:6px 0;')
+        self.event_time = QLabel('')
+        set_ui_style(self.event_time,'color:#355c50;font-size:11px;padding:0;')
+        all_labels = (self.chat_title, self.event_time, self.change_heading, self.model_previous, self.model_current,
+                      self.effort_previous, self.effort_current, self.before_value, self.after_value,
+                      self.reason_title, self.reason_value, self.task_value, self.selection_reason, self.activity_message)
+        for label in all_labels:
+            label.setTextFormat(Qt.TextFormat.PlainText)
+            label.setWordWrap(True)
+            label.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Minimum)
+            label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
+        card_layout.addWidget(with_symbol(self.event_time, 'time'))
+        for label in (self.chat_title, self.change_heading):
+            card_layout.addWidget(label)
+        self.comparison = QFrame()
+        self.comparison.setObjectName('noticeComparison')
+        set_ui_style(self.comparison,'QFrame#noticeComparison {background:#edf8f2;border:1px solid #c4dfd0;border-radius:10px;}')
+        values = QGridLayout(self.comparison)
+        self.values_layout = values
+        values.setContentsMargins(10,10,10,10)
+        values.setHorizontalSpacing(8)
+        values.setVerticalSpacing(8)
+        self.notice_after_heading = QLabel(t('변경 후'))
+        for column, text in ((1, t('이전')), (2, ''), (3, t('현재'))):
+            label = self.notice_after_heading if column == 3 else QLabel(text)
+            if column==2:label.setPixmap(notice_symbol('arrow',16))
+            set_ui_style(label,'font-size:12px;color:#193c36;')
+            values.addWidget(label, 0, column)
+        self.comparison_labels=[]
+        for row, caption in ((1,'모델'),(2,'추론 강도')):
+            label=QLabel(t(caption));label.setWordWrap(True)
+            label.setMinimumWidth(60)
+            label.setMaximumWidth(66)
+            set_ui_style(label,'font-size:12px;color:#193c36;padding-right:4px;')
+            values.addWidget(label,row,0);self.comparison_labels.append(label)
+        for row, (previous, current) in enumerate(((self.model_previous, self.model_current),
+                                                    (self.effort_previous, self.effort_current)), 1):
+            for column, label in ((1, previous), (3, current)):
+                label.setWordWrap(True)
+                label.setTextFormat(Qt.TextFormat.PlainText)
+                set_ui_style(label,'font-size:16px;font-weight:700;color:#193c36;padding:3px;')
+                values.addWidget(label, row, column)
+        values.setColumnStretch(1, 1)
+        values.setColumnStretch(3, 1)
+        card_layout.addWidget(self.comparison)
+        self.model_transition = self.model_previous
+        self.effort_transition = self.effort_previous
+        self.history_comparison_grid = self.values_layout
+        self.history_comparison_headers = [self.values_layout.itemAtPosition(0, 1).widget(), self.notice_after_heading]
+        self.history_comparison_arrows = [self.values_layout.itemAtPosition(0, 2).widget()]
+        self.after_headings = []
+        for label in (self.before_value,self.after_value):card_layout.addWidget(label);label.hide()
+        self.reason_title.hide()
+        card_layout.addWidget(self.reason_value)
+        # 긴 작업 내용과 선택 설명은 원문 펼치기에서 함께 읽습니다.
+        self.activity_message.hide()
+        self.task_value.hide()
+        self.selection_reason.hide()
+        self.diagnostics = DiagnosticLabel()
+        cards.addWidget(self.diagnostics)
+        cards.addWidget(self.card)
+        self.evidence_toggle = EvidenceButton48(t('▸ 원문 · ID · 근거 펼치기'))
+        self.evidence_toggle.setObjectName('disclosure')
+        self.evidence_toggle.setCheckable(True)
+        cards.addWidget(self.evidence_toggle)
+        self.detail = QPlainTextEdit()
+        self.detail.setReadOnly(True)
+        self.detail.setMinimumHeight(180)
+        self.empty_history_text = t(EMPTY_HISTORY_GUIDANCE)
+        self.detail.setPlainText(self.empty_history_text)
+        self.detail.hide()
+        self.evidence_toggle.toggled.connect(self.toggle_evidence)
+        cards.addWidget(self.detail, 1)
+        cards.addStretch()
+        # 카드와 펼친 원문이 서로 높이를 빼앗지 않도록 우측 전체를 스크롤합니다.
+        self.history_detail_scroll = QScrollArea()
+        self.history_detail_scroll.setWidgetResizable(True)
+        self.history_detail_scroll.setFrameShape(QFrame.Shape.NoFrame)
+        self.history_detail_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
+        self.history_detail_scroll.setWidget(panel)
+        split.addWidget(self.history)
+        split.addWidget(self.history_detail_scroll)
+        split.setChildrenCollapsible(False)
+        self.history.setMinimumWidth(200)
+        split.setSizes([310, 700])
+        layout.addWidget(split, 1)
+        self.tabs.addTab(page, symbol_icon('history'), t('변경 기록'))
+
+    def select_event(self, current, _previous):
+        if current:
+            value = current.data(Qt.ItemDataRole.UserRole)
+            from observatory_panel import present_event
+            value = present_event(value, bool(self.controller and self.controller.settings.values.get('broadcast_mode',False)))
+            self.detail.setPlainText(event_description(value))
+            self.chat_title.setText(str(value.get('chat_name') or t('채팅 제목 확인 불가')))
+            before, after = value.get('before') or {}, value.get('after') or {}
+            model_changed = bool(before.get('model') and after.get('model') and before['model'] != after['model'])
+            effort_changed = bool(before.get('effort') and after.get('effort') and before['effort'] != after['effort'])
+            if value.get('kind') in ('activity','speed') or value.get('before') is None:
+                heading = event_kind(value)
+            else:
+                heading = (t('모델·추론 변경') if model_changed and effort_changed
+                           else t('모델 변경') if model_changed
+                           else t('추론 강도 변경') if effort_changed else t('설정 관측'))
+            if value.get('kind') == 'settings':
+                heading += ' · ' + t('선택 설정')
+            if value.get('kind') == 'activity' and value.get('before') is not None and value['before'] == value.get('after'):
+                heading += ' · ' + t('설정 유지')
+            icon = '📋' if value.get('kind') == 'activity' and value.get('activity_type') == 'assigned' else '▶️' if value.get('kind') == 'activity' else '✅' if value.get('kind') == 'settings' else '🔄'
+            self.change_heading.setText(icon + ' ' + t(heading))
+            set_ui_style(self.change_heading,'font-size:13px;padding:2px 0;color:#193c36;')
+            self.activity_message.setText(activity_message(value))
+            self.activity_message.hide()
+            self.task_value.setText(task_explanation(value))
+            self.selection_reason.setText(selection_explanation(value))
+            self.selection_reason.setVisible(bool(re.search(r'(?:모델(?:·추론 강도)? 선택 이유|선택 이유)\s*[:：]',str(value.get('reason') or ''))))
+            self.notice_after_heading.setText(t('현재'))
+            for label, caption in ((self.model_previous, '이전 모델'), (self.model_current, '현재 모델'), (self.effort_previous, '이전 추론 강도'), (self.effort_current, '현재 추론 강도')):
+                label.setAccessibleName(t(caption))
+            display_notice_comparison(self, value)
+            self.before_value.setText(t('이전 기록 없음') if value.get('before') is None
+                                      else t('이전') + '  ' + model_card_label(value['before']))
+            self.after_value.setText((t('현재') + '  ' if value.get('kind') == 'activity' else '→  ') + model_card_label(value.get('after')))
+            self.reason_title.setText(t('💬 이유'))
+            self.reason_value.setText(notice_reason_caption(value) + notice_reason(value, 140, max_sentences=1))
+            self.reason_value.setToolTip(notice_reason_original(value))
+            self.event_time.setText(kst_label(value.get('time')))
+            self.history_layout_timer.start(0)
+
+    def toggle_evidence(self, checked):
+        self.detail.setVisible(checked)
+        self.evidence_toggle.setText(t('▾ 원문 · ID · 근거 접기') if checked else t('▸ 원문 · ID · 근거 펼치기'))
+
+    def _history_items_by_id(self):
+        items = {}
+        for index in range(self.history.count()):
+            item = self.history.item(index)
+            identity = item.data(Qt.ItemDataRole.UserRole).get('id')
+            if isinstance(identity, str) and identity:
+                # 중복 ID가 있어도 기존 선두 행 우선 동작을 유지합니다.
+                items.setdefault(identity, item)
+        return items
+
+    def update_event(self, event, item_index=None):
+        identity = event.get('id')
+        if item_index is not None and isinstance(identity, str) and identity:
+            item = item_index.get(identity)
+            candidates = () if item is None else (item,)
+        else:
+            candidates = (self.history.item(index) for index in range(self.history.count()))
+        for item in candidates:
+            old = item.data(Qt.ItemDataRole.UserRole)
+            if identity and old.get('id') == identity:
+                if old == event:
+                    return True
+                item.setData(Qt.ItemDataRole.UserRole, event)
+                item.setText(history_label(event))
+                item.setIcon(event_icon(event))
+                if item == self.history.currentItem():
+                    self.select_event(item, None)
+                return True
+        return False
+
+    def promote_first_observation(self, event):
+        """실제 첫 관측 한 행만 안정된 활동 ID로 보강하며 다른 변경은 보존합니다."""
+        identity = event.get('first_observation_id')
+        for index in range(self.history.count()):
+            item = self.history.item(index)
+            old = item.data(Qt.ItemDataRole.UserRole)
+            if old.get('id') != identity:
+                continue
+            if old.get('target') != event.get('target') or old.get('before') is not None or old.get('kind') == 'activity':
+                return False
+            item.setData(Qt.ItemDataRole.UserRole, event)
+            item.setText(history_label(event))
+            item.setIcon(event_icon(event))
+            if item == self.history.currentItem():
+                self.select_event(item, None)
+            return True
+        return None
+
+    def add_event(self, event):
+        if self.update_event(event):
+            return
+        item = QListWidgetItem(history_label(event))
+        item.setIcon(event_icon(event))
+        item.setData(Qt.ItemDataRole.UserRole, event)
+        self.history.insertItem(0, item)
+        while self.history.count() > 500:
+            self.history.takeItem(self.history.count() - 1)
+        self.history.setCurrentItem(item)
+
+
+
+class QuitGuard(QObject):
+    """직접 앱 종료 요청도 감시 작업자의 비동기 정리 뒤에 처리합니다."""
+    def __init__(self, controller):
+        super().__init__(QApplication.instance())
+        self.controller = controller
+
+    def eventFilter(self, watched, event):
+        if watched is QApplication.instance() and event.type() == QEvent.Type.Quit and not self.controller.quit_ready:
+            event.ignore()
+            QTimer.singleShot(0, self.controller.request_quit)
+            return True
+        return False
+
+
+class Controller(QObject):
+    def __init__(self, settings, start_worker=True, start_usage=None, start_weather=False):
+        # 필수 이미지와 오늘의 조형을 창과 타이머 생성 전에 검사합니다.
+        validated_theme_country(settings.values.get('theme_country','KR'))
+        get_atom_frames()
+        design_for_date(current_date())
+        validate_symbols()
+        from theme import normalize_theme_mode
+        mode=normalize_theme_mode(settings.values.get('ui_theme',settings.values.get('defaultTheme','system')))
+        if settings.values.get('ui_theme')!=mode:
+            settings.values['ui_theme']=mode;settings.save()
+        from theme import configure_appearance
+        configure_appearance(settings.values.get('appearance35'), refresh=False)
+        apply_theme(mode)
+        # Qt 수신자 문맥에 수명을 결합해 종료된 Python 객체로 예약 신호가 전달되지 않게 합니다.
+        super().__init__(_application_gui_root())
+        self.settings = settings
+        from operations37 import NotificationPolicy
+        self.workspace_policy = NotificationPolicy(settings)
+        self.country_estimated = False
+        if settings.values.get('theme_country_mode') == 'auto' and settings.values.get('weather_location'):
+            city = normalize_city(settings.values['weather_location'])
+            settings.values.update(theme_country_mode='selected',theme_country=validated_theme_country(city['country_code']))
+            settings.save()
+        from orbit_features import FeatureStore
+        self.features = FeatureStore(settings.directory)
+        set_language(settings.values.get('language', 'ko'))
+        QApplication.instance().setLayoutDirection(
+            Qt.LayoutDirection.RightToLeft if get_language()=='ar' else Qt.LayoutDirection.LeftToRight)
+        from calendar_motion import set_calendar_motion_speed
+        set_calendar_motion_speed(settings.values['motion_speed'])
+        self.last_monitor_status = None
+        self.monitor = None
+        self.closing = False
+        self.cleaned = False
+        self.quit_requested = False
+        self.quit_ready = False
+        self.monitor_enabled = start_worker
+        self.last_monitor_progress = time.monotonic()
+        self.monitor_retries = 0
+        self.monitor_restart_pending = False
+        self.notices = {}
+        self.notice_delivery = NoticeDelivery()
+        self.notice_queue = deque()
+        self.max_visible_notices = 8
+        self.notice_overflow = 0
+        self.replacing_notice = False
+        self.presentation_error = None
+        self.operation_log_error = None
+        # 앱이 보관한 부모 아래에 두어 worker GC가 창과 타이머를 파괴하지 못하게 합니다.
+        self.gui_owner = QWidget(_application_gui_root())
+        self.gui_owner.setObjectName('codexOrbitControllerOwner')
+        from city_festival_updates import CityFestivalUpdater
+        self.city_updater=CityFestivalUpdater(settings.directory,self.gui_owner)
+        self.city_updater.changed.connect(self.city_catalog_changed)
+        self.setParent(self.gui_owner)
+        self.notice_delivery_timer = QTimer(self.gui_owner)
+        self.notice_delivery_timer.setSingleShot(True)
+        self.notice_delivery_timer.timeout.connect(self.deliver_next_notice)
+        self.monitor_retry_timer = QTimer(self.gui_owner)
+        self.monitor_retry_timer.setSingleShot(True)
+        self.monitor_retry_timer.timeout.connect(self.restart_dead_monitor)
+        self.monitor_health_timer = QTimer(self.gui_owner)
+        self.monitor_health_timer.setInterval(1000)
+        self.monitor_health_timer.timeout.connect(self.check_monitor_health)
+        self.window = Details(self)
+        self.orbit = OrbitWidget(settings, self.show, self.request_quit, self.gui_owner)
+        self.orbit.language_changed = self.set_language
+        self.orbit.motion_speed_changed = self.change_motion_speed
+        self.orbit.special_mode_changed = self.change_special_mode
+        from observatory_panel import OrbitExperience
+        self.orbit29 = OrbitExperience(self)
+        self.orbit.experience = self.orbit29
+        self.notice = None
+        self.screen_connections = []
+        for screen in QApplication.screens():
+            self.screen_connections.append(screen.availableGeometryChanged.connect(self.layout_notices))
+        self.screen_connections.append(QApplication.instance().screenRemoved.connect(self.layout_notices))
+        self.usage = UsageClient(settings.values.get('codex_exe', ''), self.gui_owner)
+        self.usage.changed.connect(self.update_usage)
+        self.update_usage(self.usage.snapshot)
+        self.weather = WeatherClient(self.gui_owner, language=provider_language(), location_override=settings.values.get('weather_location'),
+                                     auto_correction=settings.values.get('weather_auto_correction'))
+        self.weather.changed.connect(self.update_weather)
+        self._apply_theme_country(settings.values.get('theme_country','KR'), estimated=False)
+        self.update_weather(self.weather.snapshot)
+        self.quit_guard = QuitGuard(self)
+        QApplication.instance().installEventFilter(self.quit_guard)
+        if start_worker:
+            try:
+                self.start_monitor()
+                self.monitor_health_timer.start()
+            except Exception:
+                # 필수 준비 실패 시 오류창의 이벤트 루프에 회전 위젯을 남기지 않습니다.
+                self.close()
+                raise
+        self.orbit.show()
+        if (start_worker if start_usage is None else start_usage):
+            self.usage.start()
+        if start_weather:
+            self.weather.start()
+        from operations37 import install_workspace
+        install_workspace(self)
+        from design_sync47 import DesignSync,install
+        config_path=asset('design-channel47.json')
+        config=json.loads(Path(config_path).read_bytes()) if Path(config_path).exists() else {}
+        self.design_sync47=DesignSync(settings.directory,config,parent=self)
+        install(self.design_sync47)
+        self.design_sync47.changed.connect(self._design_changed47)
+        self.design_sync47.status.connect(self._network_status47)
+        if start_worker:self.design_sync47.start()
+
+    @Slot()
+    def _design_changed47(self):
+        if self.closing:return
+        from calendar_motion import refresh_calendar_city_catalog
+        design_for_date.cache_clear();refresh_calendar_city_catalog('drive:'+str(time.monotonic()))
+        self.orbit._request_motion_size();self.orbit.update()
+
+    @Slot(dict)
+    def _network_status47(self,value):
+        if self.closing:return
+        state=value.get('state')
+        labels={'current':'디자인 최신 상태','updated':'새 디자인 적용 완료','offline':'저장된 디자인 사용 중','not_published':'디자인 배포 연결 준비 중','not_prepared':'이 달의 디자인 제작 중'}
+        if state in labels:self.orbit.network_sync_text=t(labels[state])
+        self.network_update47=value
+        if state=='app_update':
+            self.available_update47=value.get('result')
+            if self.available_update47 and self.available_update47.get('available'):
+                self.orbit.network_sync_text=t('새 프로그램 버전이 있습니다.')+' '+self.available_update47['version']
+        self.orbit.refresh_tooltip()
+
+    def retry_monitor37(self):
+        """사용자 재연결은 기존 작업자의 정상 종료를 기다린 뒤 이어갑니다."""
+        try:
+            self.monitor_retries = 0
+            self.start_monitor()
+        except Exception as error:
+            QMessageBox.warning(self.window, t('감시 시작 실패'), str(error))
+
+    def dismiss_unpinned37(self):
+        for notice in list(self.notices.values()):
+            if not notice.pinned:
+                notice.dismiss()
+
+    def preview_notice37(self, kind):
+        """가상 카드는 감시·기록·실제 알림 표시 로그에 넣지 않습니다."""
+        from operations37 import tr
+        if kind not in ('model', 'effort', 'activity'):
+            raise ValueError('지원하지 않는 미리보기입니다.')
+        old = getattr(self, 'preview_card37', None)
+        if old is not None and isValid(old):
+            old.hide(); old.deleteLater()
+        before = {'model': 'gpt-6.1-sol', 'effort': 'medium'}
+        after = dict(before)
+        if kind == 'model':
+            after['model'] = 'gpt-6.1-terra'
+        elif kind == 'effort':
+            after['effort'] = 'high'
+        event = {'id': 'preview37', 'target': 'preview37', 'kind': 'activity' if kind == 'activity' else 'settings',
+                 'chat_name': tr('미리보기 · 실제 변경이 아닙니다', 'Preview · Not a real change'),
+                 'title': 'Preview', 'before': before, 'after': after, 'time': stamp(),
+                 'reason': tr('알림 모양을 확인하는 가상 예시입니다.', 'A sample for checking the notification layout.'),
+                 'activity_type': 'resumed', 'task_summary': tr('알림 미리보기', 'Notification preview')}
+        card = Notice(lambda *_: None, self.gui_owner)
+        card.broadcast_mode = False
+        card.apply_text_scale(self.settings.values.get('text_scale', 100) / 100)
+        card.display(event, self.orbit, self.workspace_policy.options['notice_duration_seconds'] * 1000)
+        card.detail_hint.setText(tr('가상 예시 · 변경 기록에 저장하지 않습니다', 'Sample · Not saved to activity'))
+        self.preview_card37 = card
+
+    @Slot(float)
+    def change_motion_speed(self, value):
+        """사용자 조작의 실패는 실제 속도를 복원한 뒤 상세창에서 안내합니다."""
+        try:
+            self.set_motion_speed(value)
+        except Exception as error:
+            self.window.update_motion_speed()
+            self.window.show_motion_speed_error(str(error) or type(error).__name__)
+            self.window.show()
+            self.window.raise_()
+            self.window.activateWindow()
+
+    @Slot(float)
+    def set_motion_speed(self, value):
+        application = QApplication.instance()
+        if QThread.currentThread() != application.thread():
+            raise RuntimeError(t('회전 속도는 GUI 메인 스레드에서만 변경할 수 있습니다.'))
+        value = validated_motion_speed(value)
+        previous = self.settings.values['motion_speed']
+        from calendar_motion import set_calendar_motion_speed
+        try:
+            set_calendar_motion_speed(value)
+        except Exception:
+            self.window.update_motion_speed()
+            raise
+        self.settings.values['motion_speed'] = value
+        try:
+            self.settings.save()
+        except Exception:
+            self.settings.values['motion_speed'] = previous
+            # 저장 실패를 숨기지 않고 표시와 실제 모션을 이전 배율로 되돌립니다.
+            set_calendar_motion_speed(previous)
+            self.window.update_motion_speed()
+            raise
+        self.window.update_motion_speed()
+        self.window.show_motion_speed_error('')
+
+    @Slot(str)
+    def set_language(self, language):
+        application = QApplication.instance()
+        if QThread.currentThread() != application.thread():
+            raise RuntimeError('언어는 GUI 메인 스레드에서만 변경할 수 있습니다.')
+        language = normalize_language(language)
+        # 설정 저장 성공 뒤 표시 언어를 변경합니다.
+        previous = self.settings.values.get('language', 'ko')
+        self.settings.values['language'] = language
+        try:
+            self.settings.save()
+        except Exception:
+            self.settings.values['language'] = previous
+            raise
+        set_language(language)
+        application.setLayoutDirection(
+            Qt.LayoutDirection.RightToLeft if get_language()=='ar' else Qt.LayoutDirection.LeftToRight)
+        self.window.retranslate()
+        self.orbit29.panel.refresh()
+        self.orbit29.retranslate()
+        self.window.history_layout_timer.start(0)
+        if hasattr(self,"update_dialog29"):self.update_dialog29.retranslate()
+        if self.window.diagnostics.original_text:
+            self.window.diagnostics.setPlainText(self.window.diagnostics.original_text)
+        self.weather.set_language(provider_language(language))
+        if hasattr(self, 'location_dialog') and isValid(self.location_dialog):
+            self.location_dialog.retranslate()
+        self.update_weather(self.weather.snapshot)
+        self.update_usage(self.usage.snapshot)
+        if self.last_monitor_status is not None:
+            self.status(self.last_monitor_status)
+        for notice in self.notices.values():
+            retranslate_widgets(notice)
+            notice.update_event(notice.notice_event)
+        self.update_notice_count()
+        from observatory_panel import mask_details
+        mask_details(self.window)
+        self.orbit.update()
+        from operations37 import refresh_workspace
+        refresh_workspace(self, translate=True)
+
+    def show_weather_location(self):
+        dialog = getattr(self, 'location_dialog', None)
+        if dialog is not None and isValid(dialog) and dialog.isVisible():
+            dialog.raise_()
+            return
+        self.location_dialog = WeatherLocationDialog(self)
+        self.orbit29.apply_text_size()
+        self.location_dialog.show()
+
+    def change_special_mode(self,value):
+        from regional_calendar46 import normalize_mode,set_mode
+        from calendar_motion import refresh_calendar_city_catalog
+        value=normalize_mode(value);previous=self.settings.values.get('special_mode','auto')
+        self.settings.values['special_mode']=value
+        try:self.settings.save()
+        except Exception:self.settings.values['special_mode']=previous;raise
+        set_mode(value);refresh_calendar_city_catalog('special-mode:'+value)
+        self.orbit.update();self.refresh_region_summary()
+
+    def set_theme_country(self, country):
+        """국가만 고르면 행사 기준만 바꾸며 날씨 좌표는 유지합니다."""
+        if self.closing:return
+        code = validated_theme_country(country)
+        previous = dict(self.settings.values)
+        self.settings.values.update(theme_country_mode='selected',theme_country=code)
+        try:self.settings.save()
+        except Exception:
+            self.settings.values.clear();self.settings.values.update(previous)
+            raise
+        self._apply_theme_country(code, estimated=False)
+
+    def set_weather_location(self, value):
+        """선택 지역의 행사 국가와 실제 날씨 좌표를 한 번에 저장합니다."""
+        if self.closing:return
+        city = normalize_city(value)
+        code = validated_theme_country(city['country_code']) if city else None
+        previous = dict(self.settings.values)
+        self.settings.values['weather_location'] = city
+        self.settings.values['theme_country_mode'] = 'selected' if city else 'auto'
+        if code:self.settings.values['theme_country'] = code
+        try:self.settings.save()
+        except Exception:
+            self.settings.values.clear();self.settings.values.update(previous)
+            raise
+        if code:self._apply_theme_country(code,estimated=False)
+        else:self.country_estimated=False
+        changed = self.weather.set_location_override(city)
+        if city is None and changed is False:
+            self.weather.refresh()
+        self.refresh_region_summary()
+
+    def _apply_theme_country(self, country, estimated=False):
+        code = validated_theme_country(country)
+        from calendar_motion import set_calendar_country
+        set_calendar_country(code)
+        from regional_calendar46 import set_mode
+        set_mode(self.settings.values.get('special_mode','auto'))
+        self.orbit.theme_country = code
+        if (getattr(self.orbit,'city_ref',None) or {}).get('country_code',code)!=code:
+            self.orbit.city_ref=None
+        self.country_estimated = bool(estimated)
+        self._sync_calendar_timezone()
+        self.orbit._request_motion_size()
+        self.orbit.update()
+        self.refresh_region_summary()
+        self.window.usage_panel.setAccessibleName(t('계정 사용 한도'))
+
+    def city_catalog_changed(self,revision):
+        if self.closing:return
+        design_for_date.cache_clear()
+        self._sync_calendar_city(self.weather.snapshot,catalog_revision=revision)
+        if hasattr(self,'location_dialog') and isValid(self.location_dialog):self.location_dialog.refresh_city_summary()
+        self.orbit.update()
+
+    def _sync_calendar_city(self,value,catalog_revision=None):
+        from calendar_motion import set_calendar_city_ref
+        from calendar_city import normalize_calendar_city
+        from city_festivals import city_coverage
+        ref=value.get('city_ref')
+        if ref is not None and ref.get('country_code')!=self.orbit.theme_country:ref=None
+        try:
+            ref=normalize_calendar_city(ref)
+            if ref is not None:city_coverage(ref,self.orbit.theme_country,regional_calendar_date().year)
+        except (ValueError,OSError):ref=None
+        self.orbit.city_ref=ref
+        if catalog_revision is None:set_calendar_city_ref(ref)
+        else:set_calendar_city_ref(ref,catalog_revision=catalog_revision)
+
+    def _sync_calendar_timezone(self, value=None):
+        from calendar_motion import set_calendar_utc_offset
+        value = self.weather.snapshot if value is None else value
+        offset = value.get('utc_offset_seconds')
+        matched = value.get('country_code') == self.orbit.theme_country
+        valid = type(offset) is int and -43200 <= offset <= 50400
+        set_calendar_utc_offset(offset if matched and valid else None)
+
+    def refresh_region_summary(self):
+        code = self.orbit.theme_country
+        name = next(row['name'] for row in available_countries(provider_language()) if row['code']==code)
+        mode = t('수동') if self.settings.values.get('theme_country_mode')=='selected' else t('자동')
+        self.orbit29.location_label.setText(t('날씨: ')+self.orbit.location_text+'\n'+t('행사: ')+name+' · '+mode)
+        status = country_status(code,regional_calendar_date().year)
+        warning = t('행사는 국가 단위 자료이며 규칙과 법이 바뀔 수 있습니다.')
+        if not status['supported'] or status['warnings']:
+            warning += '\n'+t('일부 행사 자료는 지원되지 않거나 확인이 필요합니다.')
+        from calendar_motion import get_calendar_utc_offset
+        warning += '\n'+(t('날짜·시각: 선택한 지역의 현지 기준') if get_calendar_utc_offset() is not None else t('날짜·시각: 기본 한국 시각 · 도시나 장소를 고르면 현지 기준을 적용합니다.'))
+        warning += '\n'+t('기념일을 먼저 표시합니다. 새 특집 그림이 아직 없으면 기념일 이름과 제작 상태를 표시합니다.')
+        self.orbit29.location_label.setToolTip(warning)
+
+    @Slot(dict)
+    def update_weather(self, value):
+        if self.closing:
+            return
+        temperature = value.get("temperature")
+        self.orbit.location_text = value.get("region") or t("위치 정보 없음")
+        if self.settings.values.get('theme_country_mode') == 'auto' and value.get('location_mode') == 'automatic' and value.get('country_code'):
+            code=value['country_code']
+            if any(row['code']==code for row in available_countries()):self._apply_theme_country(code, estimated=True)
+            else:self.country_estimated=False
+        self._sync_calendar_timezone(value)
+        self._sync_calendar_city(value)
+        self.refresh_region_summary()
+        self.orbit.weather_text, self.orbit.weather_extras = weather_widget_text(value)
+        self.orbit.weather_metrics = desktop_weather_metrics(value)
+        if value.get('busy') and temperature is None:self.orbit.weather_text = t('기온 조회 중')
+        checked = value.get("checked_at")
+        checked_label = datetime.fromtimestamp(checked).astimezone().strftime("%Y-%m-%d %H:%M:%S") if checked is not None else t("미확인")
+        observed = value.get("observed_at")
+        observed_label = datetime.fromtimestamp(observed).astimezone().strftime("%Y-%m-%d %H:%M:%S") if observed is not None else t("미확인")
+        location_heading = t('지역: ')
+        location_source = t('지정한 도시 좌표') if value.get('location_mode') == 'manual' else 'ipwho.is'
+        self.orbit.weather_tooltip = (location_heading + (value.get("region") or t("미확인")) +
+                                     t("\n지역 원문: ") + (value.get("region_original") or t("미확인")) +
+                                     t('\n기온 출처: Open-Meteo · 위치: ') + location_source +
+                                     t("\n제공 시각: ") + observed_label +
+                                     t("\n조회 시각: ") + checked_label + "\n" + t(value.get("status", "기온 미확인")))
+        self.orbit.weather_tooltip += t("\n지명 출처: ") + t(str(value.get("region_source") or "GeoNames / Open-Meteo (CC BY 4.0)"))
+        self.orbit.weather_tooltip += '\n'+self.orbit.weather_text+'\n'+'\n'.join(self.orbit.weather_extras)
+        self.orbit.weather_tooltip += '\n'+t('기온·강수량은 소수 둘째 자리 아래 버림 · 백분율은 소수 첫째 자리 반올림 · 원값: ')+json.dumps(
+            {key:value.get(key) for key in ('temperature','humidity','precipitation','precipitation_interval_seconds')},ensure_ascii=False)
+        self.orbit.weather_tooltip += '\n'+percentage_tooltip(value.get('humidity'))
+        self.orbit._request_motion_size()
+        self.orbit.refresh_tooltip()
+        self.orbit.update()
+
+    def restart_usage(self):
+        self.usage.close()
+        self.usage.deleteLater()
+        self.usage = UsageClient(self.settings.values.get('codex_exe', ''), self.gui_owner)
+        self.usage.changed.connect(self.update_usage)
+        self.update_usage(self.usage.snapshot)
+        self.usage.start()
+
+    @Slot(dict)
+    def update_usage(self, value):
+        if self.closing:
+            return
+        self.window.display_usage(value)
+        if hasattr(self,'orbit29'):self.orbit29.apply_text_size()
+        valid = [row for row in value.get('rows', []) if row.get('remaining') is not None]
+        self.orbit.usage_fraction = min(row['remaining'] for row in valid) / 100 if valid else None
+        self.orbit.usage_state = 'stale' if value.get('stale') and value.get('checked_at') else 'fresh' if valid and not value.get('stale') else 'unknown'
+        if value.get('stale'):
+            self.orbit.usage_badge = '?' if value.get('checked_at') else '—'
+        elif valid:
+            from percentage_display import usage_percentage
+            self.orbit.usage_badge = usage_percentage(min(row['remaining'] for row in valid))
+        else:
+            self.orbit.usage_badge = '—'
+        self.orbit.usage_tooltip = (t('Codex Orbit · 계정 한도 ') + self.orbit.usage_badge +
+                                    ' · ' + t(value.get('status', '미확인')) + t('\n클릭: 기간별 잔량과 변경 이력 · 드래그: 이동'))
+        if valid:self.orbit.usage_tooltip+='\n'+percentage_tooltip(min(row['remaining'] for row in valid))
+        self.orbit.refresh_tooltip()
+        self.orbit._request_motion_size()
+        self.orbit.update()
+        self.orbit29.feed_scene()
+
+    def stop_monitor(self):
+        if self.monitor:
+            self.monitor.requestInterruption()
+            if self.monitor.isRunning():
+                # 실행 중인 감시기의 정리는 finished 신호에 맡기며 GUI에서 기다리지 않습니다.
+                return False
+            self.monitor = None
+        return True
+
+    def start_monitor(self):
+        if self.closing:
+            return False
+        if self.monitor is not None and self.monitor.isRunning():
+            self.monitor_enabled = True
+            self.monitor_retry_timer.stop()
+            if not self.monitor_restart_pending:
+                self.monitor_restart_pending = True
+                self.monitor.requestInterruption()
+            self.orbit.healthy = False
+            self.window.summary.setText(t('감시 재시작 대기 · 이전 작업자 종료 후 최종 설정으로 자동 시작합니다.'))
+            return False
+        self.monitor_restart_pending = False
+        self.monitor_retry_timer.stop()
+        if not self.stop_monitor():
+            self.orbit.healthy = False
+            self.window.summary.setText(t('감시 지연 · 이전 작업자가 종료 중입니다. 종료 후 다시 시작하세요.'))
+            return False
+        self.monitor_enabled = True
+        self.orbit.healthy = False
+        self.window.summary.setText(t('감시 준비 중 · 첫 진행 확인 대기'))
+        self.last_monitor_progress = time.monotonic()
+        self.operation_log_error = operation_record(self.settings.directory, 'monitor-preparation', self.settings.values['sessions'])
+        try:
+            self.monitor = Monitor(self.settings.values['sessions'], self.settings.directory)
+            self.monitor.delivery_gate = self.notice_delivery
+            self.monitor.notification.connect(self.queue_receive)
+            self.monitor.notification[object, dict].connect(self.queue_delivery)
+            self.monitor.status.connect(self.status)
+            self.monitor.enriched.connect(self.refresh_history)
+            self.monitor.lifecycle_event.connect(self.receive_lifecycle)
+            self.monitor.finished.connect(self.check_monitor_health)
+            history, problems = read_jsonl_tail(self.monitor.work / 'history.jsonl')
+            self.window.history.clear()
+            titles = title_catalog(Path(self.settings.values['sessions']).parent / 'session_index.jsonl', self.settings.directory / 'title-cache.json')
+            for event in history:
+                self.window.add_event(resolve_title(event, titles))
+            if problems:
+                self.window.diagnostics.setPlainText('\n'.join(problems))
+            self.monitor.start()
+        except Exception as error:
+            self.monitor_enabled = False
+            self.operation_log_error = operation_record(self.settings.directory, 'monitor-preparation-failed',
+                                                        self.settings.values['sessions'], error) or self.operation_log_error
+            raise
+        self.monitor_health_timer.start()
+        return True
+
+    @Slot()
+    def check_monitor_health(self):
+        if self.closing or not self.monitor_enabled or self.monitor is None:
+            return
+        if not self.monitor.isRunning():
+            if self.monitor_restart_pending:
+                self.monitor_restart_pending = False
+                try:
+                    self.start_monitor()
+                except Exception as error:
+                    self.window.summary.setText(t('감시 시작 실패 · 변경 기록의 진단을 확인하세요.'))
+                    self.window.diagnostics.setPlainText(str(error))
+                return
+            self.orbit.healthy = False
+            self.window.summary.setText(t('감시 중단 · ') + (t('자동 재시도 대기') if self.monitor_retries < 3 else t('앱 다시 실행 필요')))
+            if self.monitor_retries < 3 and not self.monitor_retry_timer.isActive():
+                self.monitor_retry_timer.start(3000 * (self.monitor_retries + 1))
+        elif time.monotonic() - self.last_monitor_progress > 20:
+            self.orbit.healthy = False
+            self.window.summary.setText(t('감시 지연 · 20초 이상 진행 확인 없음. 작업자는 실행 중이며 강제 재시작하지 않습니다.'))
+        self.orbit.update()
+
+    @Slot()
+    def restart_dead_monitor(self):
+        if self.closing or not self.monitor_enabled or self.monitor_retries >= 3:
+            return
+        if self.monitor is not None and self.monitor.isRunning():
+            return
+        self.monitor_retries += 1
+        self.start_monitor()
+
+    @Slot(dict)
+    def queue_receive(self, event):
+        if not self.closing:
+            self.queue_delivery(self.notice_delivery.acquire(), event)
+
+    @Slot(object, dict)
+    def queue_delivery(self, ticket, event):
+        if self.closing:
+            ticket.release()
+            return
+        self.notice_queue.append((ticket, event))
+        if not self.notice_delivery_timer.isActive():
+            self.notice_delivery_timer.start(0)
+
+    @Slot()
+    def deliver_next_notice(self):
+        if self.closing or not self.notice_queue:
+            return
+        ticket, event = self.notice_queue.popleft()
+        try:
+            self.receive(event)
+        finally:
+            ticket.release()
+            if self.notice_queue and not self.closing:
+                self.notice_delivery_timer.start(0)
+
+    def close_notice_delivery(self):
+        self.notice_delivery_timer.stop()
+        self.notice_queue.clear()
+        self.notice_delivery.close()
+
+    @Slot(dict)
+    def receive_lifecycle(self, event):
+        if not self.closing:
+            self.orbit29.ingest(event)
+
+    @Slot(dict)
+    def receive(self, event):
+        if self.closing:
+            return
+        self.orbit29.ingest(event)
+        if (event.get('kind') == 'activity' and event.get('first_observation_already_delivered') is True
+                and isinstance(event.get('first_observation_id'), str)):
+            promoted = self.window.promote_first_observation(event)
+            if promoted is not False:
+                if promoted is None:
+                    self.window.add_event(event)
+                prior_id = event['first_observation_id']
+                notice = self.notices.get(prior_id)
+                if (notice is not None and notice.notice_event.get('target') == event.get('target')
+                        and notice.notice_event.get('before') is None and notice.notice_event.get('kind') != 'activity'):
+                    self.notices.pop(prior_id)
+                    self.notices[event.get('id')] = notice
+                    # 만료 시간·최초 표시 기록·애니메이션을 재시작하지 않고 정확한 ID만 보강합니다.
+                    notice.update_event(event)
+                self.update_notice_count()
+                return
+        self.window.add_event(event)
+        if self.settings.values.get('broadcast_mode'):
+            from observatory_panel import mask_details
+            mask_details(self.window)
+        self.orbit.unread = True
+        if self.settings.values.get('popup', True) and self.workspace_policy.allows(event):
+            self.enqueue_notice(event)
+
+    def update_notice_count(self):
+        text = t('알림 표시 {count}건 · 새 변경은 즉시 표시', count=len(self.notices))
+        if self.notice_overflow:
+            text += t(' · 표시 상한으로 숨긴 {count}건은 변경 이력에서 확인하세요.', count=self.notice_overflow)
+        self.window.notice_summary.setText(text)
+        for notice in self.notices.values():
+            notice.queue_hint.setText(text if len(self.notices)>1 or self.notice_overflow else '')
+        self.layout_notices()
+
+    @Slot()
+    def layout_notices(self, *_):
+        if self.closing or not self.notices:
+            return
+        screen = QApplication.screenAt(self.orbit.pos()) or QApplication.primaryScreen()
+        rect = screen.availableGeometry()
+        cards = [card for card in self.notices.values() if not card._dismissing]
+        corner = self.settings.values.get('notice_position', 'bottom_right')
+        for card in cards:
+            card.reduced_motion = bool(self.settings.values.get('reduced_motion', False))
+            card.fit_content(rect)
+        positions = notice_positions(rect, [(card.width(), card.height()) for card in cards], corner)
+        for card, position in zip(cards, positions):
+            card.place_animated(position.x(), position.y())
+            card.raise_()
+
+    def enqueue_notice(self, event, replay=False):
+        if self.closing:
+            return
+        notice = self.notices.get(event.get('id'))
+        if notice is not None:
+            if replay:
+                notice.display(event, self.orbit, self.settings.values.get('notice_timeout_ms', 30000), replay=True)
+            else:
+                notice.update_event(event)
+            self.update_notice_count()
+            return
+        unpinned = [n for n in self.notices.values() if not getattr(n,'pinned',False) and not n._dismissing]
+        if len(unpinned) >= self.max_visible_notices:
+            oldest = unpinned[0]
+            # 교체 도중의 중간 정렬은 새 카드가 들어간 뒤 최종 정렬 한 번으로 합칩니다.
+            self.replacing_notice = True
+            try:
+                oldest.dismiss()
+            finally:
+                self.replacing_notice = False
+            self.notice_overflow += 1
+        self.display_notice(event, replay=replay)
+        self.update_notice_count()
+
+    def display_notice(self, event, replay=False):
+        self.notice = Notice(self.show, self.gui_owner)
+        self.notices[event.get('id')] = self.notice
+        self.notice.reduced_motion = bool(self.settings.values.get('reduced_motion', False))
+        self.notice.anchor_corner = self.settings.values.get('notice_position', 'bottom_right')
+        self.notice.broadcast_mode = bool(self.settings.values.get('broadcast_mode', False))
+        self.notice.apply_text_scale(self.settings.values.get('text_scale',100)/100)
+        self.notice.bookmark_callback = lambda key: self.features.set_bookmark(key, key not in self.features.bookmarks)
+        self.notice.completed.connect(self.remove_notice)
+        self.notice.display(event, self.orbit, self.workspace_policy.options['notice_duration_seconds'] * 1000, replay=replay)
+        if event.get('kind') == 'activity' and self.workspace_policy.options['compact_activity']:
+            self.notice.layout().setContentsMargins(14, 10, 14, 10)
+            self.notice.layout().setSpacing(3)
+            self.notice.fit_content()
+        after = event.get('after') or {}
+        value = {'event': 'display_requested', 'time': stamp(), 'id': event.get('id'),
+                 'target': event.get('target'), 'model': after.get('model'), 'effort': after.get('effort'),
+                 'source_time': event.get('source_time'), 'event_time': event.get('time'),
+                 'queue_depth': 0, 'visible_count': len(self.notices),
+                 'replay': replay, 'user_confirmed': False}
+        try:
+            append_log(self.settings.directory / 'notice-presentations.jsonl', value)
+        except Exception as error:
+            self.presentation_error = str(error)
+            self.window.diagnostics.setPlainText(json.dumps({'state': '알림 표시 기록 실패', 'error': str(error)},
+                                                            ensure_ascii=False, indent=2))
+
+    @Slot(str)
+    def remove_notice(self, event_id):
+        notice = self.notices.pop(event_id, None)
+        if notice is not None:
+            notice.deleteLater()
+        if not self.replacing_notice:
+            self.update_notice_count()
+
+    def replay_event(self, event_id):
+        for index in range(self.window.history.count()):
+            item = self.window.history.item(index)
+            event = item.data(Qt.ItemDataRole.UserRole)
+            if event_id in (event.get('id'), event.get('target')):
+                self.window.history.setCurrentItem(item)
+                self.enqueue_notice(event, replay=True)
+                return True
+        return False
+
+    @Slot(list)
+    def refresh_history(self, events):
+        if self.closing:
+            return
+        self.features.load_history(events)
+        self.orbit29.panel.refresh()
+        self.orbit29.feed_scene()
+        items = self.window._history_items_by_id()
+        notice_changed = False
+        for event in events:
+            self.window.update_event(event, items)
+            notice = self.notices.get(event.get('id'))
+            if notice is not None and notice.notice_event != event:
+                notice.update_event(event)
+                notice_changed = True
+        if self.settings.values.get('broadcast_mode'):
+            from observatory_panel import mask_details
+            mask_details(self.window)
+        if notice_changed:
+            self.layout_notices()
+
+    @Slot(dict)
+    def status(self, value):
+        if self.closing:
+            return
+        if self.monitor_restart_pending:
+            return
+        self.last_monitor_progress = time.monotonic()
+        if self.presentation_error or self.operation_log_error:
+            value = {**value, 'notice_presentation_error': self.presentation_error,
+                     'operation_log_error': self.operation_log_error}
+        self.last_monitor_status = dict(value)
+        self.orbit.healthy = value.get('state') == '감시 중'
+        self.orbit29.health(value)
+        from operations37 import refresh_workspace
+        refresh_workspace(self)
+        self.window.summary.setText('● ' + t(value.get('state', '')) + '  ·  ' + kst_label(value.get('time')))
+        self.window.diagnostics.setPlainText(json.dumps(value, ensure_ascii=False, indent=2))
+        if self.settings.values.get('broadcast_mode'):self.window.diagnostics.hide()
+
+    def show(self, event_id=None):
+        if event_id:
+            found = False
+            for index in range(self.window.history.count()):
+                item = self.window.history.item(index)
+                if item.data(Qt.ItemDataRole.UserRole).get('id') == event_id:
+                    self.window.history.setCurrentItem(item)
+                    found = True
+                    break
+            if not found and event_id in self.notices:
+                # 화면 이력 상한 밖으로 밀려나도 클릭한 원래 알림을 정확히 엽니다.
+                self.window.add_event(self.notices[event_id].notice_event)
+        self.orbit29.open_page(0)
+        self.orbit29.panel.refresh()
+        self.features.mark_seen()
+        self.window.show()
+        self.window.raise_()
+        self.window.activateWindow()
+        self.orbit.unread = False
+
+    def request_quit(self):
+        if self.quit_requested or self.cleaned:
+            return
+        self.quit_requested = True
+        self.closing = True
+        self.close_notice_delivery()
+        self.monitor_restart_pending = False
+        self.monitor_enabled = False
+        self.monitor_health_timer.stop()
+        self.monitor_retry_timer.stop()
+        self.usage.close()
+        self.weather.close()
+        self.city_updater.close()
+        if hasattr(self,"design_sync47"):self.design_sync47.close()
+        if hasattr(self, 'location_dialog') and isValid(self.location_dialog):
+            self.location_dialog.reject()
+        for notice in list(self.notices.values()):
+            notice.dismiss()
+        self.orbit.healthy = False
+        self.window.summary.setText(t('종료 중 · 감시 작업자의 안전한 종료를 기다리고 있습니다.'))
+        if self.monitor is not None and self.monitor.isRunning():
+            self.monitor.finished.connect(self.finish_quit)
+            self.monitor.requestInterruption()
+            # 신호 연결 직전에 종료된 경우도 대기 상태로 남지 않도록 다시 확인합니다.
+            if self.monitor.isRunning():
+                return
+        self.finish_quit()
+
+    @Slot()
+    def finish_quit(self):
+        if not self.quit_requested or (self.monitor is not None and self.monitor.isRunning()):
+            return
+        self.quit_ready = True
+        self.close()
+        QApplication.instance().quit()
+
+    def close(self):
+        if self.cleaned:
+            return
+        self.cleaned = True
+        self.closing = True
+        if hasattr(self,"orbit29"):self.orbit29.timer.stop()
+        self.close_notice_delivery()
+        self.monitor_restart_pending = False
+        self.monitor_enabled = False
+        self.monitor_health_timer.stop()
+        self.monitor_retry_timer.stop()
+        self.usage.close()
+        self.weather.close()
+        self.city_updater.close()
+        if hasattr(self,"design_sync47"):self.design_sync47.close()
+        if hasattr(self, 'location_dialog') and isValid(self.location_dialog):
+            self.location_dialog.reject()
+        worker = self.monitor
+        self.stop_monitor()
+        for notice in list(self.notices.values()):
+            notice.close()
+        self.notices.clear()
+        self.orbit.close()
+        self.window.close()
+        QApplication.instance().removeEventFilter(self.quit_guard)
+        self.quit_guard.deleteLater()
+        for connection in self.screen_connections:
+            QObject.disconnect(connection)
+        self.screen_connections.clear()
+        if worker is not None and worker.isRunning():
+            # 실행 중 QThread를 자식으로 묶지 않고 종료 신호 뒤 GUI에서 정리합니다.
+            worker.finished.connect(self._finish_closed_gui, Qt.ConnectionType.QueuedConnection)
+            if not worker.isRunning():
+                self._finish_closed_gui()
+        else:
+            self._finish_closed_gui()
+
+    @Slot()
+    def _finish_closed_gui(self):
+        """외부 QThread 참조를 무효화하지 않고 종료된 감시기와 GUI 소유자를 해제합니다."""
+        if self.monitor is not None and self.monitor.isRunning():
+            return
+        self.monitor = None
+        self.gui_owner.deleteLater()
+
+
+def usage_smoke_state(controller):
+    """지연된 신호 인자 대신 최신 스냅샷과 현재 레이아웃의 실제 표시를 대조합니다."""
+    value = controller.usage.snapshot
+    rows = value.get('rows', [])
+    valid = [row for row in rows if row.get('remaining') is not None]
+    expected = min((row['remaining'] for row in valid), default=None)
+    layout = controller.window.usage_rows_layout
+    widgets = [layout.itemAt(i).widget() for i in range(layout.count())]
+    from usage_limit48 import UsageLimitRow
+    current_rows=[widget for widget in widgets if isinstance(widget,UsageLimitRow)]
+    bars = [row.bar for row in current_rows]
+    labels = [row.amount.text() for row in current_rows if row.amount.isVisible()]
+    expected_values = [round(row['remaining'] * 10000) if row.get('remaining') is not None else 0 for row in rows]
+    expected_labels = [remaining_text(row['remaining']) for row in rows]
+    presented = {'badge': controller.orbit.usage_badge, 'fraction': controller.orbit.usage_fraction,
+                 'state': controller.orbit.usage_state, 'bar_values': [bar.value() for bar in bars],
+                 'remaining_labels': [label for label in labels if label in expected_labels]}
+    fresh = not value.get('stale', True) and not value.get('busy', False) and value.get('checked_at') is not None
+    from percentage_display import usage_percentage
+    matches = (expected is not None and presented['badge'] == usage_percentage(expected)
+               and presented['fraction'] == expected / 100 and presented['state'] == 'fresh'
+               and presented['bar_values'] == expected_values
+               and presented['remaining_labels'] == expected_labels
+               and all(bar.isVisible() and bar.maximum() == 1000000 for bar in bars))
+    return value, presented, bool(fresh and matches)
+
+
+def motion_smoke_stage(status, baseline_count, expired):
+    """실제 GPU 렌더 수를 기준으로 준비·비교 단계를 판정합니다."""
+    if status.get('error'):
+        return 'error'
+    if expired:
+        return 'timeout'
+    if not status.get('running') or not status.get('renderer'):
+        return 'wait'
+    count = status.get('render_count', 0)
+    if baseline_count is None:
+        return 'baseline' if count >= 2 else 'wait'
+    return 'compare' if count >= baseline_count + 2 else 'wait'
+
+
+def main():
+    if '--design-sync-probe' in sys.argv[1:]:
+        from design_probe49 import run
+        return run(sys.argv[1:])
+    if '--startup-overlay48' in sys.argv[1:]:
+        from startup_overlay48 import run_overlay
+        return run_overlay(sys.argv[1:])
+    from safe_update import handle_update_cli
+    result = None if '--ui-smoke-test' in sys.argv[1:] else handle_update_cli(sys.argv[1:])
+    if result is not None:return result
+    parser = argparse.ArgumentParser(description='Codex Orbit · 로컬 모델 변경 투명 궤도')
+    parser.add_argument('--data-dir', type=Path, default=Path(os.environ.get('LOCALAPPDATA', Path.home())) / 'CodexOrbit')
+    parser.add_argument('--sessions', type=Path)
+    parser.add_argument('--ui-smoke-test', action='store_true', help='새 격리 폴더에서 합성 화면 조작 검사 후 종료')
+    parser.add_argument('--smoke-test', action='store_true')
+    parser.add_argument('--workspace-smoke-test', action='store_true', help='새 알림 센터의 격리된 합성 화면 연결 검사')
+    parser.add_argument('--usage-smoke-test', action='store_true', help='실제 계정 잔량과 표시를 조회한 뒤 종료')
+    parser.add_argument('--smoke-report', type=Path)
+    parser.add_argument('--show-details', action='store_true')
+    parser.add_argument('--show-event', help='기존 이력의 이벤트 ID 또는 대상 ID를 다시 표시')
+    args = parser.parse_args()
+    if args.workspace_smoke_test:
+        if '--data-dir' not in sys.argv[1:] or (args.data_dir.exists() and any(args.data_dir.iterdir())):
+            parser.error('새 알림 센터 검사는 명시한 빈 격리 데이터 폴더가 필요합니다.')
+        args.smoke_test = True
+    if args.ui_smoke_test:
+        from ui_smoke32 import run_ui_smoke
+        return run_ui_smoke(args, sys.argv[1:])
+    args.data_dir = args.data_dir.absolute()
+    app = QApplication(sys.argv[:1])
+    app.setApplicationName('Codex Orbit')
+    apply_theme()
+    app.setWindowIcon(QIcon(str(asset('Orbit.ico'))))
+    app.setQuitOnLastWindowClosed(False)
+    effective_sessions = args.sessions or (Path(os.environ.get('CODEX_HOME') or (Path.home() / '.codex')) / 'sessions')
+    stage = 'settings-load'
+    startup = None
+    log_error = operation_record(args.data_dir, stage, effective_sessions)
+    try:
+        stage = 'font-load'
+        app.setFont(app_font())
+        families = [app.font().family()]
+        settings = Settings(args.data_dir)
+        if args.sessions:
+            settings.values['sessions'] = str(args.sessions.absolute())
+        effective_sessions = settings.values['sessions']
+        stage = 'lock-acquire'
+        log_error = operation_record(args.data_dir, stage, effective_sessions) or log_error
+        lock = QLockFile(str(args.data_dir / 'app.lock'))
+        if not lock.tryLock(100):
+            raise RuntimeError('같은 데이터 폴더의 Codex Orbit가 이미 실행 중이거나 잠금 파일에 접근할 수 없습니다.')
+        if not (args.smoke_test or args.usage_smoke_test):
+            from startup_overlay48 import StartupSession
+            startup=StartupSession(args.data_dir,t('감시 준비 중'),
+                theme=settings.values.get('ui_theme','system'),reduced=bool(settings.values.get('reduced_motion',False)),
+                quality=settings.values.get('render_quality','balanced'))
+        if not (args.smoke_test or args.usage_smoke_test):
+            # 필수 캐시 오류를 UI 구성보다 먼저 알리고 준비 중 변경은 start_monitor에서 다시 검사합니다.
+            stage = 'monitor-preflight'
+            log_error = operation_record(args.data_dir, stage, effective_sessions, lock_acquired=True) or log_error
+            title_catalog(Path(effective_sessions).parent / 'session_index.jsonl', args.data_dir / 'title-cache.json')
+        stage = 'visual-assets-preflight'
+        if startup:startup.stage(t('입체 이미지 준비 중'))
+        log_error = operation_record(args.data_dir, stage, effective_sessions, lock_acquired=True) or log_error
+        get_atom_frames()
+        design_for_date(current_date())
+        validate_symbols()
+        stage = 'calendar-motion-prepare'
+        from calendar_motion import prepare_calendar_motion
+        preparation = prepare_calendar_motion()
+        log_error = operation_record(args.data_dir, stage, effective_sessions,
+                                     ready=preparation['ready'], error=preparation['error'] or None,
+                                     renderer=preparation['renderer']) or log_error
+        stage = 'controller-prepare'
+        if startup:startup.stage(t('감시 준비 중'))
+        log_error = operation_record(args.data_dir, stage, effective_sessions, lock_acquired=True) or log_error
+        controller = Controller(settings, start_worker=not (args.smoke_test or args.usage_smoke_test),
+                                start_weather=not (args.smoke_test or args.usage_smoke_test))
+    except Exception as error:
+        if startup:startup.close()
+        log_error = operation_record(args.data_dir, stage + '-failed', effective_sessions, error) or log_error
+        message = str(error) + ('\n시작 운영 기록 실패: ' + log_error if log_error else '')
+        if args.smoke_report:
+            args.smoke_report.write_text(json.dumps({'ok': False, 'error': str(error), 'operation_log_error': log_error}, ensure_ascii=False), encoding='utf-8')
+        else:
+            QMessageBox.critical(None, 'Codex Orbit 시작 실패', message)
+        return 1
+    if startup:startup.finish()
+    controller.operation_log_error = operation_record(args.data_dir, 'controller-ready', effective_sessions) or log_error or controller.operation_log_error
+    app.aboutToQuit.connect(controller.close)
+    from calendar_motion import close_calendar_motion
+    app.aboutToQuit.connect(close_calendar_motion)
+    if args.show_details:
+        controller.show()
+    if args.usage_smoke_test and not args.smoke_test:
+        controller.show()
+        controller.window.tabs.setCurrentIndex(1)
+        usage_finished = False
+        def finish_usage(timed_out=False):
+            nonlocal usage_finished
+            if usage_finished:
+                return
+            value, presented, ok = usage_smoke_state(controller)
+            if not ok and not timed_out:
+                return
+            usage_finished = True
+            report = {**value, 'ok': ok, 'frozen': bool(getattr(sys, 'frozen', False)),
+                      'language': get_language(),
+                      'detail_tabs': [controller.window.tabs.tabText(index) for index in range(controller.window.tabs.count())],
+                      'widget_badge': controller.orbit.usage_badge,
+                      'widget_fraction': controller.orbit.usage_fraction,
+                      'widget_state': controller.orbit.usage_state,
+                      'bar_fill_width': usage_bar(controller.orbit.usage_badge,controller.orbit.usage_fraction,controller.orbit.usage_state)[0].width(),
+                      'display_text': controller.window.usage_values.text(),
+                      'display_status': controller.window.usage_status.text(),
+                      'latest': {'checked_at': value.get('checked_at'), 'stale': value.get('stale'),
+                                 'remaining': [row.get('remaining') for row in value.get('rows', [])]},
+                      'presented': presented,
+                      'error': '' if ok else '최신 계정 한도와 현재 화면 표시가 일치하지 않습니다.',
+                      'time': stamp()}
+            if args.smoke_report:
+                controller.orbit.grab().save(str(args.smoke_report.with_suffix('.orbit.png')))
+                controller.window.grab().save(str(args.smoke_report.with_suffix('.details.png')))
+                args.smoke_report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
+            app.exit(0 if ok else 1)
+        controller.usage.changed.connect(lambda _value: QTimer.singleShot(100, finish_usage))
+        QTimer.singleShot(18000, lambda: finish_usage(timed_out=True))

```
