# Full comparison

[Index](README.md) · [Previous](part-009.md) · [Next](part-011.md)

```diff
+        if not self.underMouse() and hasattr(self,'experience'):self.experience.dock()
+
+    def contextMenuEvent(self, event):
+        menu = self.create_menu()
+        menu.exec(event.globalPos())
+
+    def create_menu(self):
+        menu = QMenu(self)
+        menu.addAction(t('상세 이력 열기'), self.details)
+        languages = menu.addMenu(t('언어'))
+        for language, label in available_languages():
+            action = languages.addAction(label)
+            action.setCheckable(True)
+            action.setChecked(get_language() == language)
+            action.triggered.connect(lambda checked=False, value=language: self.language_changed(value))
+        speeds = menu.addMenu(t('회전 속도'))
+        speeds.setObjectName('motionSpeedMenu')
+        for value in (.25, .5, 1.0, 1.5, 2.0, 3.0):
+            action = speeds.addAction(t('{speed:g}배', speed=value))
+            action.setData(value)
+            action.setCheckable(True)
+            action.setChecked(self.settings.values['motion_speed'] == value)
+            action.triggered.connect(lambda checked=False, speed=value: self.motion_speed_changed(speed))
+        specials=menu.addMenu(t('특집 표시'))
+        for mode,label in (('auto','기념일 우선 · 자동'),('country','국가 특집만'),('city','도시 특집만'),('monthly','일반 월별 주제 확인')):
+            action=specials.addAction(t(label));action.setCheckable(True);action.setChecked(self.settings.values.get('special_mode','auto')==mode)
+            action.triggered.connect(lambda checked=False,value=mode:self.special_mode_changed(value))
+        menu.addSeparator()
+        if hasattr(self,'experience'):
+            menu.addMenu(self.experience.menu)
+        menu.addAction(t('종료'), self.quit_app)
+        return menu
+
+
+def notice_plain(value):
+    """알림 장식 문자만 그림으로 분리하며 저장 원문은 그대로 둡니다."""
+    return str(value).strip()
+
+
+def notice_symbol(kind, size=20):
+    """글꼴 설치 여부와 관계없이 동일하게 보이는 고해상도 알림 아이콘입니다."""
+    image=QPixmap(size*3,size*3);image.fill(Qt.GlobalColor.transparent)
+    painter=QPainter(image);painter.setRenderHint(QPainter.RenderHint.Antialiasing)
+    painter.scale(size*3/24,size*3/24)
+    color=QColor({'sol':'#d6a73e','astra':'#a18be5','terra':'#57b8af','luna':'#90a9d7',
+                 'fast_on':'#e9bb4b','fast_off':'#8ca2ae','fast_unknown':'#8ca2ae'}.get(kind,'#759e91'))
+    painter.setPen(QPen(color,1.9,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap,Qt.PenJoinStyle.RoundJoin))
+    if kind.startswith('effort:'):
+        count={'none':0,'minimal':1,'low':2,'medium':3,'high':4,'xhigh':5,'ultra':6}.get(kind[7:],-1)
+        for i in range(6):
+            painter.setPen(Qt.PenStyle.NoPen);painter.setBrush(QColor('#56af93') if i<count else QColor('#7d8c88'))
+            painter.setOpacity(1 if i<count else .24);painter.drawRoundedRect(2+i*3.5,18-i*2,2.4,4+i*2,1,1)
+        if count<0:
+            painter.setOpacity(1);painter.setPen(QPen(color,1.9));painter.drawLine(3,3,21,21)
+    elif kind=='fast_on':
+        path=QPainterPath();path.moveTo(14,2)
+        for x,y in ((5,13),(11,13),(10,22),(20,10),(14,10),(14,2)):path.lineTo(x,y)
+        painter.setBrush(QColor('#e9bb4b'));painter.drawPath(path)
+    elif kind=='fast_off':
+        path=QPainterPath();path.moveTo(4,18);path.cubicTo(-1,2,25,2,20,18)
+        painter.drawPath(path);painter.drawLine(12,13,8,9)
+        painter.drawEllipse(11,12,2,2)
+    elif kind=='fast_unknown':
+        painter.drawEllipse(3,3,18,18);painter.drawLine(8,12,16,12)
+    elif kind=='sol':
+        painter.drawEllipse(7,7,10,10)
+        for i in range(8):
+            a=i*math.pi/4;painter.drawLine(round(12+8*math.cos(a)),round(12+8*math.sin(a)),round(12+10*math.cos(a)),round(12+10*math.sin(a)))
+    elif kind=='astra':
+        path=QPainterPath();path.moveTo(12,2)
+        for x,y in [(15,9),(22,12),(15,15),(12,22),(9,15),(2,12),(9,9),(12,2)]:path.lineTo(x,y)
+        painter.drawPath(path)
+    elif kind=='terra':
+        painter.drawEllipse(3,3,18,18);painter.drawEllipse(8,3,8,18);painter.drawLine(3,12,21,12)
+    elif kind=='luna':
+        path=QPainterPath();path.moveTo(16,3);path.cubicTo(-2,1,-2,23,16,21);path.cubicTo(5,17,5,7,16,3);painter.drawPath(path)
+    elif kind=='close':painter.drawLine(6,6,18,18);painter.drawLine(18,6,6,18)
+    elif kind=='pin':
+        painter.drawLine(8,4,16,4);painter.drawLine(9,4,9,10);painter.drawLine(15,4,15,10)
+        painter.drawLine(9,10,6,14);painter.drawLine(6,14,18,14);painter.drawLine(18,14,15,10);painter.drawLine(12,14,12,21)
+    elif kind=='bookmark':
+        path=QPainterPath();path.moveTo(6,3);path.lineTo(18,3);path.lineTo(18,21);path.lineTo(12,17);path.lineTo(6,21);path.closeSubpath();painter.drawPath(path)
+    elif kind=='arrow':painter.drawLine(3,12,21,12);painter.drawLine(16,7,21,12);painter.drawLine(16,17,21,12)
+    else:
+        painter.drawRoundedRect(4,4,16,16,4,4);painter.drawLine(8,9,16,9);painter.drawLine(8,14,14,14)
+    painter.end();image.setDevicePixelRatio(3)
+    if kind=='arrow' and QApplication.layoutDirection()==Qt.LayoutDirection.RightToLeft:
+        image=QPixmap.fromImage(image.toImage().flipped(Qt.Orientation.Horizontal))
+    return image
+
+
+class NoticeValue(QLabel):
+    """값과 독립된 그림을 함께 그려 글자 누락과 아이콘 겹침을 방지합니다."""
+    def __init__(self, text=''):
+        super().__init__(text);self.symbol_kind='';self.setContentsMargins(26,0,0,0);self.setMinimumHeight(24)
+
+    def set_symbol(self, kind):
+        self.symbol_kind=kind
+        # Technical model identifiers retain their original Latin reading order.
+        if kind in ('sol','astra','terra','luna','model'):
+            self.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
+        else:self.unsetLayoutDirection()
+        self.sync_icon_margin();self.update()
+
+    def sync_icon_margin(self):
+        margin=round(26*float(self.property('orbit_text_scale31') or 1))
+        rtl=self.layoutDirection()==Qt.LayoutDirection.RightToLeft
+        self.setContentsMargins(0 if rtl else margin,0,margin if rtl else 0,0)
+
+    def event(self, event):
+        if event.type() == QEvent.Type.DynamicPropertyChange and event.propertyName() == b'orbit_text_scale31':
+            # 내부 화면의 글자 확대에서도 그림과 글자 사이 여백을 함께 늘립니다.
+            scale = float(self.property('orbit_text_scale31') or 1)
+            self.sync_icon_margin()
+            self.setMinimumHeight(round(24 * scale) + (6 if scale > 1 else 0))
+        if event.type()==QEvent.Type.LayoutDirectionChange:
+            self.sync_icon_margin()
+        return super().event(event)
+
+    def paintEvent(self, event):
+        super().paintEvent(event)
+        if self.symbol_kind:
+            side=round(20*float(self.property('orbit_text_scale31') or 1))
+            x=self.width()-side-2 if self.layoutDirection()==Qt.LayoutDirection.RightToLeft else 2
+            painter=QPainter(self);painter.drawPixmap(x,max(0,(self.height()-side)//2),notice_symbol(self.symbol_kind,side));painter.end()
+
+
+def fit_comparison_captions(owner):
+    """Allow a translated word to wrap without clipping it to the Korean width."""
+    for label in getattr(owner,'comparison_labels',()):
+        label.ensurePolished()
+        scale=float(label.property('orbit_text_scale31') or 1)
+        longest=max((label.fontMetrics().horizontalAdvance(word) for word in label.text().split()),default=0)
+        minimum=max(round(60*scale),longest+round(10*scale))
+        label.setMinimumWidth(minimum)
+        label.setMaximumWidth(max(round(66*scale),minimum))
+    close=getattr(owner,'close_button',None)
+    if close is not None:
+        close.ensurePolished()
+        scale=float(close.property('orbit_text_scale31') or 1)
+        width=close.fontMetrics().horizontalAdvance(close.text())+close.iconSize().width()+round(24*scale)
+        close.setFixedWidth(max(round(64*scale),width))
+
+
+def display_notice_comparison(owner, event):
+    """알림과 내부 기록에서 같은 값·그림·변경 강조를 표시합니다."""
+    arrow=owner.values_layout.itemAtPosition(0,2)
+    if arrow and isinstance(arrow.widget(),QLabel):
+        arrow.widget().setPixmap(notice_symbol('arrow',16))
+    before, after_map = event.get('before'), event.get('after') or {}
+    speed_visible='speed_after' in event
+    if speed_visible and not hasattr(owner,'speed_previous'):
+        owner.speed_caption=QLabel(t('패스트 모드'))
+        owner.speed_previous=NoticeValue();owner.speed_current=NoticeValue()
+        for column,label in ((0,owner.speed_caption),(1,owner.speed_previous),(3,owner.speed_current)):
+            label.setWordWrap(True);label.setTextFormat(Qt.TextFormat.PlainText)
+            set_ui_style(label,'font-size:14px;font-weight:700;padding:5px;')
+            owner.values_layout.addWidget(label,3,column)
+    if hasattr(owner,'speed_previous'):
+        from notice_format import friendly_speed
+        owner.speed_caption.setText(t('패스트 모드'))
+        for label in (owner.speed_caption,owner.speed_previous,owner.speed_current):label.setVisible(speed_visible)
+        if speed_visible:
+            owner.speed_previous.setText(friendly_speed(event.get('speed_before')))
+            owner.speed_current.setText(friendly_speed(event.get('speed_after')))
+            for label,key in ((owner.speed_previous,'speed_before'),(owner.speed_current,'speed_after')):
+                tier=event.get(key)
+                label.set_symbol('fast_on' if tier in ('fast','priority') else 'fast_off' if tier=='default' else 'fast_unknown')
+            owner.speed_previous.setAccessibleName(t('이전 패스트 모드'))
+            owner.speed_current.setAccessibleName(t('현재 패스트 모드'))
+    owner.model_previous.setText(display_model(before.get('model')) if before and before.get('model') else notice_previous_model(before))
+    owner.model_current.setText(display_model(after_map.get('model')) if after_map.get('model') else notice_model_label(None))
+    owner.effort_previous.setText(friendly_effort(before.get('effort')).rsplit(' ',1)[0] if before and before.get('effort') in ('none','minimal','low','medium','high','xhigh','ultra') else previous_field(before,'effort'))
+    owner.effort_current.setText(friendly_effort(after_map.get('effort')).rsplit(' ',1)[0] if after_map.get('effort') in ('none','minimal','low','medium','high','xhigh','ultra') else friendly_effort(after_map.get('effort')))
+    for value,model_label,effort_label in ((before or {},owner.model_previous,owner.effort_previous),(after_map,owner.model_current,owner.effort_current)):
+        family=re.fullmatch(r'gpt-\d+(?:\.\d+)?-(sol|astra|terra|luna)',str(value.get('model') or ''),re.I)
+        model_label.set_symbol(family.group(1).lower() if family else 'model')
+        effort_label.set_symbol('effort:'+str(value.get('effort') or 'unknown'))
+    for key, labels in (('model', (owner.model_previous, owner.model_current)), ('effort', (owner.effort_previous, owner.effort_current))):
+        changed = event.get('kind') != 'activity' and before is not None and before.get(key) and after_map.get(key) and before.get(key) != after_map.get(key)
+        for index,label in enumerate(labels):
+            size=16 if key=='model' else 14
+            set_ui_style(label,f'font-size:{size}px;font-weight:700;color:#193c36;padding:5px;' + ('background:#d4f3e7;border-radius:6px;' if changed and index==1 else ''))
+    fit_comparison_captions(owner)
+
+
+def notice_positions(rect, sizes, corner='bottom_right'):
+    """위젯이 있는 모니터의 가용 화면 네 모서리에 알림을 쌓습니다."""
+    if not sizes:
+        return []
+    margin = min(12, max(0, min(rect.width(), rect.height()) // 10))
+    total = sum(height for width, height in sizes) + 10 * (len(sizes) - 1)
+    bottom = corner in ('bottom_left', 'bottom_right')
+    right = corner in ('top_right', 'bottom_right')
+    y = max(rect.top()+margin, rect.bottom()+1-margin-total) if bottom else rect.top()+margin
+    overlap = total > rect.height()-2*margin
+    span = max(0, rect.height()-2*margin-max(height for width,height in sizes))
+    positions = []
+    for index, (width, height) in enumerate(sizes):
+        x = rect.right()+1-margin-width if right else rect.left()+margin
+        if overlap:
+            y = rect.top()+margin+span*index//max(1,len(sizes)-1)
+        positions.append(QPoint(max(rect.left(), min(x, rect.right()+1-width)),
+                                max(rect.top(), min(y, rect.bottom()+1-height))))
+        if not overlap:y += height+10
+    return positions
+
+
+class Notice(QFrame):
+    completed = Signal(str)
+
+    def paintEvent(self, event):
+        """투명 창 안에 카드만 그려 네 귀퉁이에 사각 배경이 남지 않게 합니다."""
+        from theme import colors
+        palette = colors()
+        painter = QPainter(self)
+        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
+        painter.setPen(QPen(QColor(palette['border']), 1.0))
+        painter.setBrush(QColor(palette['surface']))
+        painter.drawRoundedRect(QRectF(self.rect()).adjusted(.5, .5, -.5, -.5), 18, 18)
+
+    def __init__(self, open_details, parent=None):
+        super().__init__(parent if parent is not None else _application_gui_root(),
+                         Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
+        self.open_details = open_details
+        self.reduced_motion = False
+        self._dismissing = False
+        self._motion_target = None
+        self._motion_phase = ''
+        self.appearance = QParallelAnimationGroup(self)
+        self.position_animation = QPropertyAnimation(self, b'pos', self.appearance)
+        self.opacity_animation = QPropertyAnimation(self, b'windowOpacity', self.appearance)
+        self.appearance.addAnimation(self.position_animation)
+        self.appearance.addAnimation(self.opacity_animation)
+        self.appearance.finished.connect(self._motion_finished)
+        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
+        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
+        self.setAutoFillBackground(False)
+        self.setObjectName('notice')
+        set_ui_style(self,'#notice {background:#f9fffc;border:1px solid #bad8ce;border-radius:16px;} QLabel {color:#193c36;background:transparent;border:none;font-weight:700;}')
+        self.setFixedWidth(500)
+        layout = QVBoxLayout(self)
+        layout.setContentsMargins(18, 14, 18, 14)
+        layout.setSpacing(8)
+        self.title = QLabel(t('모델 · 추론 강도 변경'))
+        self.text = QLabel()
+        self.title.setTextFormat(Qt.TextFormat.PlainText)
+        self.title.setWordWrap(True)
+        set_ui_style(self.title,'font-size:19px;color:#193c36;padding-bottom:4px;')
+        self.text.setTextFormat(Qt.TextFormat.PlainText)
+        self.text.setWordWrap(True)
+        heading = QHBoxLayout()
+        self.brand_mark = AnimatedBrand(32)
+        self.brand_mark.hide()
+        self.title_marker = QLabel('')
+        self.title_marker.setAccessibleName(t('채팅 제목'))
+        set_ui_style(self.title_marker,'font-size:16px;')
+        heading.addWidget(self.title_marker, 0, Qt.AlignmentFlag.AlignTop)
+        heading.addWidget(self.title, 1)
+        close = QPushButton(t('닫기'))
+        self.close_button = close
+        close.setIcon(QIcon(notice_symbol('close',16)))
+        close.setToolTip(t('알림 닫기 · 이력은 유지됩니다'))
+        set_ui_style(close,'padding:0;font-size:12px;min-height:28px;max-height:28px;border-width:1px;')
+        close.setFixedSize(64, 30)
+        close.clicked.connect(self.dismiss)
+        heading.addWidget(close, 0, Qt.AlignmentFlag.AlignTop)
+        layout.addLayout(heading)
+        self.category = QLabel()
+        self.category.setContentsMargins(0,0,0,0)
+        set_ui_style(self.category,'font-size:13px;color:#193c36;padding:2px 0;')
+        self.category.setWordWrap(True)
+        self.category.setTextFormat(Qt.TextFormat.PlainText)
+        layout.addWidget(self.category)
+        self.task_value = QLabel()
+        set_ui_style(self.task_value,'font-size:13px;color:#193c36;padding:0;')
+        self.task_value.setWordWrap(True)
+        self.task_value.setTextFormat(Qt.TextFormat.PlainText)
+        self.task_value.hide()
+        self.comparison = QFrame()
+        self.comparison.setObjectName('noticeComparison')
+        set_ui_style(self.comparison,'QFrame#noticeComparison {background:#edf8f2;border:1px solid #c4dfd0;border-radius:10px;}')
+        values = QGridLayout(self.comparison)
+        self.values_layout = values
+        values.setContentsMargins(10,10,10,10)
+        values.setHorizontalSpacing(8)
+        values.setVerticalSpacing(8)
+        self.model_previous = NoticeValue()
+        self.model_current = NoticeValue()
+        self.effort_previous = NoticeValue()
+        self.effort_current = NoticeValue()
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
+        layout.addWidget(self.comparison)
+        # 기존 필드는 실제 보이는 이전 행과 연결하며 숨김 호환 라벨은 만들지 않습니다.
+        self.before_value = self.model_previous
+        self.transition = self.model_previous
+        self.after_value = QLabel()
+        self.after_value.setWordWrap(True)
+        self.after_value.setTextFormat(Qt.TextFormat.PlainText)
+        set_ui_style(self.after_value,'font-size:10px;color:#193c36;padding:0;')
+        self.after_value.hide()
+        set_ui_style(self.text,'font-size:14px;color:#193c36;padding:10px 0;')
+        layout.addWidget(self.text)
+        self.selection_reason = QLabel()
+        set_ui_style(self.selection_reason,'font-size:10px;color:#193c36;padding:0;')
+        self.selection_reason.setWordWrap(True)
+        self.selection_reason.setTextFormat(Qt.TextFormat.PlainText)
+        self.selection_reason.hide()
+        hint = QPushButton(t('자세히 보기'))
+        hint.clicked.connect(lambda: (self.open_details(self.event_id),self.dismiss()))
+        self.detail_hint = hint
+        set_ui_style(hint,'QPushButton {font-size:12px;padding:6px 0;min-height:24px;text-align:right;background:transparent;border:0;color:#193c36;} QPushButton:focus {border:1px solid #9bdbc9;}')
+        self.reason_disclosure = QPushButton(t('설명 더 보기'))
+        self.reason_disclosure.setCheckable(True)
+        self.reason_disclosure.toggled.connect(self.show_reason_original)
+        set_ui_style(self.reason_disclosure,'QPushButton {font-size:12px;padding:6px 0;min-height:24px;text-align:left;background:transparent;border:0;} QPushButton:focus {border:1px solid #9bdbc9;}')
+        explanation_actions=QHBoxLayout()
+        explanation_actions.addWidget(self.reason_disclosure)
+        explanation_actions.addStretch()
+        explanation_actions.addWidget(hint)
+        layout.addLayout(explanation_actions)
+        self.reason_original = QPlainTextEdit()
+        self.reason_original.setReadOnly(True)
+        self.reason_dialog = QDialog(self)
+        self.reason_dialog.setWindowTitle(t('공개 이유 원문'))
+        reason_layout = QVBoxLayout(self.reason_dialog)
+        reason_layout.addWidget(self.reason_original)
+        self.reason_dialog.finished.connect(lambda _: self.reason_disclosure.setChecked(False))
+        self.queue_hint = QLabel('')
+        self.queue_hint.setWordWrap(True)
+        self.queue_hint.setTextFormat(Qt.TextFormat.PlainText)
+        layout.addWidget(self.queue_hint)
+        self.timer = QTimer(self)
+        self.timer.setSingleShot(True)
+        self.timer.timeout.connect(self.dismiss)
+        self.pinned = False
+        self.hold = QPushButton(t('고정'))
+        self.hold.setIcon(QIcon(notice_symbol('pin',18)))
+        self.hold.setCheckable(True)
+        self.hold.toggled.connect(self.set_pinned)
+        actions = QHBoxLayout()
+        actions.setSpacing(8)
+        actions.addWidget(self.hold)
+        self.bookmark_callback = lambda key: None
+        self.bookmark_button = QPushButton(t('기록 보관'))
+        self.bookmark_button.setIcon(QIcon(notice_symbol('bookmark',18)))
+        self.bookmark_button.clicked.connect(lambda: self.bookmark_callback(self.event_id))
+        actions.addWidget(self.bookmark_button)
+        layout.addLayout(actions)
+        remember_translations(self)
+
+    def apply_text_scale(self, scale):
+        """독립 알림 창도 같은 기준 글꼴에서만 배율을 계산합니다."""
+        from theme import unscaled_font_size
+        widgets = [self, *self.findChildren(QWidget)]
+        bases = [unscaled_font_size(widget) for widget in widgets]
+        self.setFixedWidth(round(500*min(scale,1.25)))
+        for label in self.comparison_labels:
+            label.setMinimumWidth(round(60*scale));label.setMaximumWidth(round(66*scale))
+        for widget,base in zip(widgets,bases):
+            widget.setFont(app_font(round(base*scale)))
+            widget.setProperty('orbit_text_scale31',scale)
+            if isinstance(widget,NoticeValue):
+                widget.sync_icon_margin();widget.setMinimumHeight(round(24*scale)+(6 if scale>1 else 0))
+            source = widget.property('orbit_style_source')
+            set_ui_style(widget,widget.styleSheet() if source is None else source)
+        height=round(30*scale)
+        # 폴리시가 전역 최소 높이로 낮추지 않도록 실제 테두리 안쪽 높이도 명시합니다.
+        set_ui_style(self.close_button,f'padding:0;font-size:12px;min-height:{height-2}px;max-height:{height-2}px;border-width:1px;')
+        self.close_button.setFixedSize(round(64*scale),height)
+        fit_comparison_captions(self)
+        self._last_fit_signature = None
+        if hasattr(self,'notice_event'):self.fit_content()
+
+    def show_reason_original(self, expanded):
+        # 긴 설명은 독립된 스크롤 창에서 읽어 알림의 배치와 높이를 유지합니다.
+        from observatory_panel import pause_notice, resume_notice
+        if expanded:
+            pause_notice(self)
+            screen = self.screen() or QApplication.primaryScreen()
+            available = getattr(self, 'available_rect', screen.availableGeometry())
+            self.reason_dialog.resize(min(self.width(), available.width()), min(360, available.height()))
+            self.reason_dialog.move(max(available.left(), min(self.x(), available.right()-self.reason_dialog.width()+1)),
+                                    max(available.top(), min(self.y(), available.bottom()-self.reason_dialog.height()+1)))
+            self.reason_dialog.show()
+            # 창 테두리와 제목 표시줄까지 포함해 실제 가용 화면 안에 배치합니다.
+            frame = self.reason_dialog.frameGeometry()
+            extra_width = max(0, frame.width() - available.width())
+            extra_height = max(0, frame.height() - available.height())
+            if extra_width or extra_height:
+                self.reason_dialog.resize(max(1,self.reason_dialog.width()-extra_width),
+                                          max(1,self.reason_dialog.height()-extra_height))
+                frame = self.reason_dialog.frameGeometry()
+            target_x = max(available.left(),min(frame.x(),available.right()-frame.width()+1))
+            target_y = max(available.top(),min(frame.y(),available.bottom()-frame.height()+1))
+            position = self.reason_dialog.pos()
+            self.reason_dialog.move(position.x()+target_x-frame.x(),position.y()+target_y-frame.y())
+            self.reason_dialog.raise_()
+        else:
+            self.reason_dialog.hide()
+            if self.isVisible() and not self.underMouse():resume_notice(self)
+        self.reason_disclosure.setText(t('설명 접기') if expanded else t('설명 더 보기'))
+
+    def enterEvent(self, event):
+        from observatory_panel import pause_notice
+        pause_notice(self)
+        super().enterEvent(event)
+
+    def leaveEvent(self, event):
+        from observatory_panel import resume_notice
+        if not self.reason_dialog.isVisible():resume_notice(self)
+        super().leaveEvent(event)
+
+    def set_pinned(self, value):
+        from observatory_panel import pause_notice, resume_notice
+        self.pinned = bool(value)
+        if value:pause_notice(self)
+        elif not self.underMouse() and not self.reason_dialog.isVisible():resume_notice(self)
+
+    def _motion_finished(self):
+        if self._dismissing:
+            self._finish_dismiss()
+        else:
+            self._motion_phase = ''
+            self.setWindowOpacity(1.)
+
+    def _animate_to(self, target, phase):
+        self.appearance.stop()
+        self._motion_target = QPoint(target)
+        self._motion_phase = phase
+        duration = 850 if phase == 'exit' else 1000 if phase == 'enter' else 400
+        curve = QEasingCurve.Type.InOutSine
+        for animation in (self.position_animation, self.opacity_animation):
+            animation.setDuration(duration)
+            animation.setEasingCurve(curve)
+        self.position_animation.setStartValue(self.pos())
+        self.position_animation.setEndValue(target)
+        self.opacity_animation.setStartValue(self.windowOpacity())
+        self.opacity_animation.setEndValue(0. if phase == 'exit' else 1.)
+        self.appearance.start()
+
+    def place_animated(self, x, y, entering=False):
+        """겹쳐 쌓인 알림도 현재 위치에서 이어 움직이고 같은 도착점에서는 재시작하지 않습니다."""
+        if self._dismissing:
+            return
+        target = QPoint(x, y)
+        if self.reduced_motion:
+            self.appearance.stop()
+            self.move(target)
+            self.setWindowOpacity(1.)
+            self._motion_target = target
+            self._motion_phase = ''
+            if entering:self.show()
+            return
+        if entering:
+            self.appearance.stop()
+            self.move(target + QPoint(0, 96))
+            self.setWindowOpacity(0.)
+            self.show()
+        elif self._motion_target == target:
+            return
+        self._animate_to(target, 'enter' if entering or self._motion_phase == 'enter' else 'move')
+
+    def _finish_dismiss(self):
+        self.hide()
+        self.setWindowOpacity(1.)
+        self.reason_dialog.hide()
+        self.completed.emit(str(getattr(self, 'event_id', '')))
+
+    def dismiss(self, immediate=False):
+        # clicked(bool) 신호의 False는 보통 닫기로 처리합니다.
+        if not self.isVisible():
+            return
+        if self._dismissing and not immediate:
+            return
+        self.timer.stop()
+        self.reason_dialog.hide()
+        self._dismissing = True
+        if immediate or self.reduced_motion:
+            self.appearance.stop()
+            self._finish_dismiss()
+        else:
+            self._animate_to(self.pos() + QPoint(0, 96), 'exit')
+
+    def closeEvent(self, event):
+        self.dismiss(immediate=True)
+        super().closeEvent(event)
+
+    def _content_fit_signature(self):
+        """말줄임 전 제목과 실제 높이에 영향을 주는 표시 조건만 비교합니다."""
+        available = getattr(self, 'available_rect', None)
+        compact = available is not None and available.height() <= 400
+        margins = self.layout().contentsMargins()
+        width = max(1, self.contentsRect().width() - margins.left() - margins.right())
+        labels = []
+        queue_height = 0
+        for label in self.findChildren(QLabel):
+            if label is self.title:
+                content = (str(getattr(self, 'notice_event', {}).get('chat_name') or t('채팅 제목 확인 불가')), label.text())
+            elif label is self.queue_hint:
+                queue_height = 0 if compact else label.heightForWidth(width)
+                content = bool(label.text().strip())
+            else:
+                content = label.text()
+            labels.append((content, label.font().toString(), label.styleSheet(), label.isHidden(),
+                           label.minimumHeight(), label.maximumHeight(), label.wordWrap()))
+        buttons = tuple((button.text(), button.font().toString(), button.styleSheet(),
+                         button.minimumSize().toTuple(), button.maximumSize().toTuple())
+                        for button in self.findChildren(QPushButton))
+        return (self.width(), self.title.width(), self.brand_mark.size().toTuple(),
+                available.getRect() if available is not None else None,
+                self.logicalDpiX(), self.logicalDpiY(), self.devicePixelRatioF(), self.font().toString(),
+                self.styleSheet(), QApplication.instance().styleSheet(), self.style().objectName(), tuple(labels), buttons, queue_height)
+
+    def _adjust_content_size(self):
+        """고정된 실제 폭의 줄바꿈 높이를 반영해 값 행이 압축되지 않게 합니다."""
+        self.adjustSize()
+        required = self.layout().totalHeightForWidth(self.width())
+        if required >= 0:
+            self.resize(self.width(), max(self.minimumSizeHint().height(), required))
+        self.layout().activate()
+
+    def fit_content(self, rect=None):
+        # 제목은 닫기 버튼을 뺀 실제 폭으로 측정하며 원본 이벤트는 바꾸지 않습니다.
+        if rect is not None:
+            self.available_rect = rect
+        signature = self._content_fit_signature()
+        previous = getattr(self, '_last_fit_signature', None)
+        if previous == signature:
+            return
+        available = getattr(self, 'available_rect', None)
+        from observatory_panel import present_event
+        full_title = str(present_event(getattr(self, 'notice_event', {}), getattr(self, 'broadcast_mode', False)).get('chat_name') or t('채팅 제목 확인 불가'))
+        if previous is not None and previous[:-1] == signature[:-1] and self.title.text() == full_title:
+            # 안내의 줄 높이만 바뀌었으면 제목·여백을 초기화하지 않고 실제 카드 크기만 갱신합니다.
+            self.layout().activate()
+            self._adjust_content_size()
+            if available is None or self.height() <= available.height():
+                self._last_fit_signature = self._content_fit_signature()
+                return
+        compact = available is not None and available.height() <= 400
+        self.layout().setContentsMargins(*( (10, 6, 10, 6) if compact else (18, 14, 18, 14) ))
+        self.layout().setSpacing(2 if compact else 5)
+        self.values_layout.setVerticalSpacing(2 if compact else 8)
+        for label in (self.after_value, self.selection_reason, self.task_value):
+            label.hide()
+        self.detail_hint.setVisible(True)
+        self.queue_hint.setVisible(not compact and bool(self.queue_hint.text().strip()))
+        self.layout().activate()
+        margins = self.layout().contentsMargins()
+        width = self.contentsRect().width() - margins.left() - margins.right()
+        self.text.setMinimumHeight(self.text.heightForWidth(width))
+        from observatory_panel import present_event
+        full_title = str(present_event(getattr(self, 'notice_event', {}), getattr(self, 'broadcast_mode', False)).get('chat_name') or t('채팅 제목 확인 불가'))
+        self.title.setToolTip(full_title)
+        self.title.setText(full_title)
+        self.title.setMinimumHeight(0)
+        self.title.setMaximumHeight(16777215)
+        title_width = max(1, self.title.width())
+        needed = max(self.title.fontMetrics().height(), self.title.heightForWidth(title_width))
+        self.title.setFixedHeight(needed)
+        self.layout().activate()
+        self._adjust_content_size()
+        rect = getattr(self, 'available_rect', None)
+        if rect is not None and self.height() > rect.height():
+            budget = max(self.title.fontMetrics().height(), needed - (self.height() - rect.height()))
+            # 화면을 넘는 제목만 명시적으로 줄이고 전체 원문은 툴팁과 상세에 남깁니다.
+            self.title.setMinimumHeight(0)
+            self.title.setMaximumHeight(16777215)
+            low, high = 0, len(full_title)
+            while low < high:
+                middle = (low + high + 1) // 2
+                self.title.setText(full_title[:middle].rstrip() + '…')
+                if self.title.heightForWidth(title_width) <= budget:
+                    low = middle
+                else:
+                    high = middle - 1
+            self.title.setText(full_title[:low].rstrip() + '…')
+            self.title.setFixedHeight(max(self.title.fontMetrics().height(), self.title.heightForWidth(title_width)))
+            self.layout().activate()
+            self._adjust_content_size()
+        self._last_fit_signature = self._content_fit_signature()
+
+    def display(self, event, orbit, timeout_ms=30000, replay=False):
+        screen = QApplication.screenAt(orbit.pos()) or QApplication.primaryScreen()
+        self.available_rect = screen.availableGeometry()
+        self.update_event(event, replay)
+        rect = self.available_rect
+        self._dismissing = False
+        target = notice_positions(rect, [(self.width(), self.height())],
+                                  getattr(self, 'anchor_corner', 'bottom_right'))[0]
+        self.place_animated(target.x(), target.y(), entering=True)
+        self.timer.stop()
+        if timeout_ms != 0:
+            self.timer.start(max(5000, min(120000, int(timeout_ms))))
+
+    def update_event(self, event, replay=None):
+        # 제목 보강과 동일 ID 갱신은 다른 카드나 남은 표시 시간을 바꾸지 않습니다.
+        if replay is not None:
+            self.replay = replay
+        self.notice_event = dict(event)
+        self.event_id = event.get('id')
+        from observatory_panel import present_event, style_notice
+        event = present_event(event, getattr(self, 'broadcast_mode', False))
+        name = str(event.get('chat_name') or t('채팅 제목 확인 불가'))
+        self.title.setText(name)
+        before, after = event.get('before'), event.get('after')
+        if event.get('kind') in ('activity','speed') or before is None:
+            category = event_kind(event)
+        else:
+            model_changed = bool(before.get('model') and (after or {}).get('model') and before['model'] != after['model'])
+            effort_changed = bool(before.get('effort') and (after or {}).get('effort') and before['effort'] != after['effort'])
+            category = (t('모델·추론 변경') if model_changed and effort_changed else t('모델 변경') if model_changed
+                        else t('추론 강도 변경') if effort_changed else t('설정 관측'))
+        if event.get('kind') == 'settings':
+            category += ' · ' + t('선택 설정')
+        if event.get('kind') == 'activity' and before is not None and before == after:
+            category += ' · ' + t('설정 유지')
+        icon = '📋' if event.get('kind') == 'activity' and event.get('activity_type') == 'assigned' else '▶️' if event.get('kind') == 'activity' else '✅' if event.get('kind') == 'settings' else '🔄'
+        self.category.setText(('🔁 ' + t('기록 다시 보기 · ') if self.replay else '') + icon + ' ' + t(category))
+        set_ui_style(self.category,'font-size:13px;padding:2px 0;color:#193c36;')
+        self.task_value.setText(task_explanation(event, 100))
+        self.task_value.setToolTip(task_explanation(event, 2000))
+        self.selection_reason.setText(selection_explanation(event))
+        self.selection_reason.setVisible(bool(re.search(r'(?:모델(?:·추론 강도)? 선택 이유|선택 이유)\s*[:：]',str(event.get('reason') or ''))))
+        after_map = after or {}
+        self.notice_after_heading.setText(t('현재'))
+        for label, caption in ((self.model_previous, '이전 모델'), (self.model_current, '현재 모델'), (self.effort_previous, '이전 추론 강도'), (self.effort_current, '현재 추론 강도')):
+            label.setAccessibleName(t(caption))
+        display_notice_comparison(self, event)
+        self.after_value.setText((t('현재 설정 · ') if event.get('kind') == 'activity' else t('→ 변경 후 · ')) + (self.setting_label(after).replace('\n',' · ') if after is not None else t('확인 불가')))
+        self.text.setText(notice_reason_caption(event) + notice_reason(event, 140, max_sentences=1))
+        self.reason_original.setPlainText(notice_reason_original(event))
+        self.reason_disclosure.setText(t('설명 접기') if self.reason_disclosure.isChecked() else t('설명 더 보기'))
+        self.text.setToolTip(notice_reason_original(event))
+        style_notice(self)
+        self.fit_content()
+
+    @staticmethod
+    def setting_label(value):
+        if value is None:
+            return t('이전 기록 없음')
+        effort = value.get('effort')
+        labels = {'none': t('없음'), 'minimal': t('최소'), 'low': t('낮음'), 'medium': t('보통'),
+                  'high': t('높음'), 'xhigh': t('매우 높음'), 'ultra': t('최고')}
+        strength = f'{labels[effort]} ({effort})' if effort in labels else str(effort or t('확인 불가'))
+        return str(value.get('model') or t('모델 확인 불가')) + '\n' + t('추론') + ' ' + strength
+
+    def mouseReleaseEvent(self, event):
+        if event.button() == Qt.MouseButton.LeftButton:
+            self.open_details(self.event_id)
+            self.dismiss()
+
+
+class WeatherLocationDialog(QDialog):
+    """도시 검색은 명시한 요청에만 수행하고 검증된 후보만 저장합니다."""
+    def __init__(self, controller):
+        super().__init__(controller.window)
+        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
+        self.controller = controller
+        self.setWindowTitle(t('지역 선택'))
+        self.resize(640, 560)
+        layout = QVBoxLayout(self)
+        from window_chrome48 import install_dialog_chrome
+        install_dialog_chrome(self,layout)
+        outer = layout
+        self.location_scroll48 = QScrollArea(self)
+        self.location_scroll48.setWidgetResizable(True)
+        self.location_scroll48.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
+        self.location_scroll48.setMinimumSize(160,100)
+        self.location_content48 = QWidget()
+        layout = QVBoxLayout(self.location_content48)
+        layout.setContentsMargins(12,8,12,8)
+        self.location_scroll48.setWidget(self.location_content48)
+        outer.addWidget(self.location_scroll48,1)
+        explanation = QLabel(t('도시·장소를 고르면 행사와 날씨를 함께 바꿉니다.'))
+        explanation.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        explanation.setWordWrap(True)
+        layout.addWidget(explanation)
+        mode_row = QVBoxLayout()
+        mode_row.addWidget(QLabel(t('위치 모드')))
+        self.mode_selector = QComboBox()
+        self.mode_selector.addItem(t('자동'), 'automatic')
+        self.mode_selector.addItem(t('수동'), 'manual')
+        manual = bool(controller.settings.values.get('weather_location'))
+        self.mode_selector.setCurrentIndex(1 if manual else 0)
+        mode_row.addWidget(self.mode_selector, 1)
+        layout.addLayout(mode_row)
+        self.mode_status = QLabel(t('현재 모드: 수동') if manual else t('현재 모드: 자동'))
+        self.mode_status.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        self.mode_status.setWordWrap(True)
+        layout.addWidget(self.mode_status)
+        event_row=QHBoxLayout()
+        from city_ui33 import city_summary
+        snapshot=getattr(getattr(controller,'weather',None),'snapshot',{})
+        self.city_ref=snapshot.get('city_ref')
+        self.city_country=controller.settings.values.get('theme_country','KR')
+        self.city_summary=QLabel(city_summary(self.city_ref,self.city_country,regional_calendar_date().year))
+        self.city_summary.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        self.city_summary.setWordWrap(True);event_row.addWidget(self.city_summary,1)
+        self.city_button=QPushButton(t('축제 목록·출처'))
+        self.city_button.clicked.connect(self.show_city_events);event_row.addWidget(self.city_button)
+        layout.addLayout(event_row)
+        search_row = QHBoxLayout()
+        self.search_kind = QComboBox()
+        for caption, kind in (('도시·지역','city'), ('주소·장소','place'), ('국가','country')):
+            self.search_kind.addItem(t(caption), kind)
+        layout.addWidget(self.search_kind)
+        self.query = QLineEdit()
+        self.query.setMinimumWidth(160)
+        self.query.setMaxLength(80)
+        self.query.setPlaceholderText(t('도시 이름 · 예: 수원, Paris'))
+        self.query.setAccessibleName(t('도시 이름'))
+        self.search_button = QPushButton(t('검색'))
+        search_row.addWidget(self.query, 1)
+        search_row.addWidget(self.search_button)
+        layout.addLayout(search_row)
+        self.status_label = QLabel(t('검색어는 검색 버튼을 누를 때 Open-Meteo로 전송됩니다.'))
+        self.status_label.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        self.status_label.setWordWrap(True)
+        layout.addWidget(self.status_label)
+        self.attribution = QLabel('© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> · Photon')
+        self.attribution.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        self.attribution.setTextFormat(Qt.TextFormat.RichText)
+        self.attribution.setWordWrap(True)
+        self.attribution.setOpenExternalLinks(True)
+        layout.addWidget(self.attribution)
+        self.cities = QListWidget()
+        self.cities.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
+        self.cities.setWordWrap(True)
+        self.cities.setTextElideMode(Qt.TextElideMode.ElideNone)
+        self.cities.setResizeMode(QListWidget.ResizeMode.Adjust)
+        layout.addWidget(self.cities, 1)
+        self.automatic_button = QPushButton(t('자동 모드 적용'))
+        self.apply_button = QPushButton(t('선택한 지역 적용'))
+        self.apply_button.setEnabled(False)
+        self.cancel_button = QPushButton(t('취소'))
+        from ui_layout import ResponsiveRow
+        self.location_actions48 = ResponsiveRow([self.automatic_button,self.apply_button,self.cancel_button])
+        outer.addWidget(self.location_actions48)
+        self.client = None
+        self.search_kind.currentIndexChanged.connect(self.change_search_kind)
+        self.search_button.clicked.connect(self.search)
+        self.query.returnPressed.connect(self.search)
+        self.cities.currentRowChanged.connect(lambda row: self.apply_button.setEnabled(row >= 0))
+        self.cities.itemDoubleClicked.connect(lambda item: self.apply_selection())
+        self.apply_button.clicked.connect(self.apply_selection)
+        self.automatic_button.clicked.connect(lambda: self.apply_city(None))
+        self.cancel_button.clicked.connect(self.reject)
+        self.finished.connect(lambda result: self.close_search())
+        self.mode_selector.currentIndexChanged.connect(self.change_location_mode)
+        self.change_search_kind()
+        self.update_search_enabled()
+        remember_translations(self)
+
+    def refresh_city_summary(self):
+        from city_ui33 import city_summary
+        snapshot=getattr(getattr(self.controller,'weather',None),'snapshot',{})
+        self.city_ref=snapshot.get('city_ref')
+        self.city_country=self.controller.settings.values.get('theme_country','KR')
+        self.city_summary.setText(city_summary(self.city_ref,self.city_country,regional_calendar_date().year))
+
+    def show_city_events(self):
+        from city_ui33 import CityEventsDialog
+        self.city_dialog=CityEventsDialog(self,self.city_ref,self.city_country,regional_calendar_date(),
+                                          getattr(self.controller,'city_updater',None))
+        self.city_dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
+        self.controller.orbit29.apply_text_size()
+        self.city_dialog.show()
+
+    def update_search_enabled(self):
+        manual = self.mode_selector.currentData() == 'manual'
+        for widget in (self.search_kind, self.query, self.search_button, self.cities):
+            widget.setEnabled(manual)
+        self.apply_button.setEnabled(manual and self.cities.currentRow() >= 0)
+
+    def change_location_mode(self):
+        if self.mode_selector.currentData() == 'automatic':
+            self.apply_city(None)
+        else:
+            # 수동 모드는 검색 준비 상태이며 실제 후보 적용 전에는 저장하지 않습니다.
+            self.update_search_enabled()
+
+    def retranslate(self):
+        retranslate_widgets(self)
+        self.mode_selector.setItemText(0,t('자동'))
+        self.chrome.retranslate()
+        self.mode_selector.setItemText(1,t('수동'))
+        if hasattr(self,'city_dialog') and isValid(self.city_dialog):self.city_dialog.retranslate()
+        for index,caption in enumerate(('도시·지역','주소·장소','국가')):
+            self.search_kind.setItemText(index,t(caption))
+        self.change_search_kind()
+
+    def close_search(self):
+        if self.client is not None:self.client.close()
+
+    def change_search_kind(self):
+        self.close_search()
+        self.client = None
+        self.cities.clear()
+        self.apply_button.setEnabled(False)
+        kind = self.search_kind.currentData()
+        self.query.setPlaceholderText(t('국가 이름 · 예: 대한민국, Japan') if kind=='country' else t('주소나 장소 이름') if kind=='place' else t('도시 이름 · 예: 수원, Paris'))
+        if kind == 'country':
+            self.status_label.setText(t('국가만 고르면 행사 기준만 바뀌고 날씨 지역은 유지됩니다.'))
+        else:
+            self.client = (PlaceSearchClient if kind=='place' else CitySearchClient)(self,language=provider_language())
+            client = self.client
+            client.results.connect(lambda rows: self.show_results(rows) if self.client is client else None)
+            client.failed.connect(lambda message: self.show_error(message) if self.client is client else None)
+            if kind == 'place':
+                if self.controller.settings.values.get('theme_country_mode')=='selected':
+                    client.set_country(self.controller.settings.values.get('theme_country'))
+                self.status_label.setText(t('검색할 때만 Photon / OpenStreetMap으로 장소 이름을 보냅니다.'))
+            else:self.status_label.setText(t('검색할 때만 Open-Meteo로 도시 이름을 보냅니다.'))
+
+    def search(self):
+        self.cities.clear()
+        self.apply_button.setEnabled(False)
+        if self.search_kind.currentData() == 'country':
+            for row in find_countries(self.query.text(),provider_language()):
+                item = QListWidgetItem(row['name']+' · '+row['code'])
+                item.setData(Qt.ItemDataRole.UserRole,dict(country_only=True,country_code=row['code']))
+                self.cities.addItem(item)
+            self.status_label.setText(t('나라를 고르면 그 나라의 행사 기준을 적용합니다. 날씨는 도시·장소를 따로 골라 주세요.'))
+        else:
+            self.status_label.setText(t('지역을 찾는 중입니다.'))
+            self.client.search(self.query.text())
+
+    def show_results(self, rows):
+        self.cities.clear()
+        for row in rows:
+            city = normalize_city(row)
+            if city is None:
+                continue
+            label = city.get('display_name') or ' · '.join(dict.fromkeys(x for x in (city['name'], city['admin1'], city['country']) if x))
+            item = QListWidgetItem(label)
+            item.setData(Qt.ItemDataRole.UserRole, city)
+            item.setToolTip(label)
+            self.cities.addItem(item)
+        self.status_label.setText(t('동명 지역이 있으니 도시·행정구역·나라를 확인한 뒤 골라 주세요.') if self.cities.count() else t('검색 결과가 없습니다. 영문 도시 이름이나 주소·장소 검색을 이용해 보세요.'))
+
+    def show_error(self, message):
+        self.status_label.setText(t(message))
+        self.status_label.setToolTip(t(message))
+
+    def apply_selection(self):
+        item = self.cities.currentItem()
+        if item is not None:
+            value = item.data(Qt.ItemDataRole.UserRole)
+            if value.get('country_only'):
+                try:self.controller.set_theme_country(value['country_code'])
+                except (ValueError,OSError):
+                    self.status_label.setText(t('지역을 저장하지 못했습니다. 다시 시도해 주세요.'));return
+                self.accept()
+            else:self.apply_city(value)
+
+    def apply_city(self, city):
+        try:
+            self.controller.set_weather_location(city)
+        except (ValueError, OSError) as error:
+            self.status_label.setText(t('지역을 저장하지 못했습니다. 다시 시도해 주세요.'))
+            return
+        self.accept()
+
+
+class DiagnosticLabel(QWidget):
+    """현재 상태를 짧게 안내하고 보존된 진단 원문은 필요할 때 펼칩니다."""
+    def __init__(self):
+        super().__init__()
+        layout = QVBoxLayout(self)
+        layout.setContentsMargins(0, 8, 0, 0)
+        layout.setSpacing(8)
+        self.summary = QLabel()
+        self.summary.setWordWrap(True)
+        self.summary.setTextFormat(Qt.TextFormat.PlainText)
+        self.summary.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
+        layout.addWidget(self.summary)
+        self.details_button = QPushButton()
+        self.details_button.setCheckable(True)
+        self.details_button.toggled.connect(self._toggle_details)
+        layout.addWidget(self.details_button, 0, Qt.AlignmentFlag.AlignLeft)
+        self.details = QPlainTextEdit()
+        self.details.setReadOnly(True)
+        self.details.setMaximumHeight(180)
+        self.details.hide()
+        layout.addWidget(self.details)
+        self.original_text = ''
+        self.hide()
+    def _toggle_details(self, expanded):
+        self.details.setVisible(expanded)
+        self.details_button.setText(t('진단 접기' if expanded else '진단 자세히 보기'))
+    def setPlainText(self, text):
+        self.original_text = str(text)
+        historical = False
+        earlier_read = False
+        try:
+            value = json.loads(text)
+            failed = any(value.get(key) for key in ('error','diagnostic_error','notice_presentation_error',
+                'operation_log_error','diagnostic_write_failures','recent_errors','read_problems'))
+            failed = failed or any(word in value.get('state','') for word in ('오류','실패','중단','지연'))
+            historical = bool(value.get('diagnostics'))
+            earlier_read = historical and all(isinstance(row, dict) and
+                row.get('context') == '부모 공개 이유 제한 조회' for row in value['diagnostics'])
+        except (ValueError, TypeError, AttributeError):
+            failed = bool(text)
+        message = ('확인이 필요한 문제가 있습니다. 자세한 진단을 확인해 주세요.' if failed else
+                   '이전 기록을 읽지 못한 내역이 있습니다. 현재 변경 감시는 계속됩니다.' if earlier_read else
+                   '이전 진단 기록이 있습니다. 자세히 보기를 눌러 확인할 수 있습니다.')
+        self.summary.setText(t(message))
+        if self.details.toPlainText() != self.original_text:
+            self.details.setPlainText(self.original_text)
+        self._toggle_details(self.details_button.isChecked())
+        self.setVisible(bool(failed or historical))
+    def toPlainText(self):
+        return self.original_text
+
+
+class Details(QDialog):
+    def __init__(self, controller, parent=None):
+        owner = parent if parent is not None else getattr(controller, 'gui_owner', None)
+        super().__init__(owner if owner is not None else _application_gui_root())
+        self.setWindowFlag(Qt.WindowType.FramelessWindowHint,True)
+        self.controller = controller
+        self.setWindowTitle(t('Codex Orbit · 로컬 모델 변경 기록'))
+        self.setObjectName('orbitMainWindow')
+        self.resize(1120, 780)
+        self.setMinimumSize(740, 540)
+        layout = QVBoxLayout(self)
+        layout.setContentsMargins(24, 16, 24, 20)
+        layout.setSpacing(10)
+        from window_chrome48 import WindowHeader,ResizeBoundary
+        self.chrome=WindowHeader(self)
+        self.header_layout=header=self.chrome.content_layout
+        self.resize_boundary=ResizeBoundary(self)
+        from motion_widgets48 import MotionLogo
+        self.brand_mark = MotionLogo(40)
+        header.addWidget(self.brand_mark)
+        self.setWindowIcon(QIcon(QPixmap.fromImage(brand_image(32))))
+        heading = QLabel('Codex Orbit')
+        set_ui_style(heading,'font-size:19px;')
+        header.addWidget(heading, 1)
+        self.language_combo = QComboBox()
+        for code,name in available_languages():self.language_combo.addItem(name,code)
+        self.language_combo.setCurrentIndex(self.language_combo.findData(get_language()))
+        self.language_combo.setAccessibleName(t('언어'))
+        self.language_combo.currentIndexChanged.connect(
+            lambda index: self.controller.set_language(self.language_combo.itemData(index)))
+        header.addWidget(self.language_combo)
+        self.usage_compact = QLabel(t('사용 한도 미확인'))
+        set_ui_style(self.usage_compact,'font-size:12px;')
+        header.addWidget(with_symbol(self.usage_compact, 'quota'))
+        layout.addWidget(self.chrome)
+        motion_controls = QHBoxLayout()
+        self.motion_speed_label = QLabel(t('회전 속도'))
+        motion_controls.addWidget(self.motion_speed_label)
+        self.motion_speed_slider = QSlider(Qt.Orientation.Horizontal)
+        self.motion_speed_slider.setRange(25, 300)
+        self.motion_speed_slider.setSingleStep(5)
+        self.motion_speed_slider.setPageStep(25)
+        self.motion_speed_slider.setEnabled(controller is not None)
+        self.motion_speed_slider.setAccessibleName(t('회전 속도'))
+        self.motion_speed_slider.setToolTip(t('회전 속도만 변경합니다. 날짜와 시각은 그대로입니다.'))
+        motion_controls.addWidget(self.motion_speed_slider, 1)
+        self.motion_speed_value = QLabel()
+        self.motion_speed_value.setMinimumWidth(58)
+        motion_controls.addWidget(self.motion_speed_value)
+        self.motion_speed_reset = QPushButton(t('기본 1배 복원'))
+        self.motion_speed_reset.setEnabled(controller is not None)
+        self.motion_speed_reset.clicked.connect(lambda: self.controller.change_motion_speed(1.0))
+        motion_controls.addWidget(self.motion_speed_reset)
+        self.update_motion_speed()
+        self.motion_speed_slider.valueChanged.connect(lambda value: self.controller.change_motion_speed(value / 100))
+        layout.addLayout(motion_controls)
+        self.motion_speed_error_text = ''
+        self.motion_speed_error = QLabel()
+        self.motion_speed_error.setTextFormat(Qt.TextFormat.PlainText)
+        self.motion_speed_error.setWordWrap(True)
+        self.motion_speed_error.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
+        set_ui_style(self.motion_speed_error,'color:#355c50;font-size:12px;')
+        self.motion_speed_error.hide()
+        layout.addWidget(self.motion_speed_error)
+        self.tabs = QTabWidget()
+        self.tabs.setIconSize(QSize(20, 20))
+        layout.addWidget(self.tabs, 1)
+        self.build_history()
+        usage_page = QWidget()
+        usage_layout = QVBoxLayout(usage_page)
+        usage_layout.setContentsMargins(12, 16, 12, 12)
+        self.build_usage(usage_layout)
+        usage_outer=QScrollArea();usage_outer.setWidgetResizable(True);usage_outer.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff);usage_outer.setWidget(usage_page)
+        self.tabs.insertTab(1, usage_outer, symbol_icon('quota'), t('사용 한도'))
+        self.setStyleSheet('')
+        remember_translations(self)
+
+    def resizeEvent(self,event):
+        super().resizeEvent(event)
+        if hasattr(self,'history_layout_timer'):self.history_layout_timer.start(0)
+
+    def update_history_layout(self):
+        if not hasattr(self,'history_splitter'):return
+        split=self.history_splitter;grid=self.history_comparison_grid
+        scale=self.controller.settings.values.get('text_scale',100)/100 if self.controller is not None else 1.0
+        for label in self.comparison_labels:
+            label.setMinimumWidth(round(60*scale));label.setMaximumWidth(round(66*scale))
+        fit_comparison_captions(self)
+        # 현재 글꼴의 실제 헤더·값 권장 폭과 기존 여백으로 두 열에 필요한 폭을 구합니다.
+        column=max([label.sizeHint().width()+27 for label in self.history_comparison_headers]+
+                   [label.minimumSizeHint().width() for label in (self.model_previous,self.model_current,self.effort_previous,self.effort_current)])
+        arrow=max(label.sizeHint().width() for label in self.history_comparison_arrows)
+        card_margin=self.card.layout().contentsMargins();panel_margin=self.history_detail_scroll.widget().layout().contentsMargins()
+        caption=max(label.minimumWidth() for label in self.comparison_labels)
+        detail_width=caption+2*column+arrow+3*grid.horizontalSpacing()+card_margin.left()+card_margin.right()+panel_margin.left()+panel_margin.right()
+        # 수리 전 영문100% 상세의 실측 최소461px를 공통 읽기 폭 하한으로 유지합니다.
+        detail_width=max(detail_width,round(461*scale))
+        required=self.history.minimumWidth()+split.handleWidth()+self.history_detail_scroll.verticalScrollBar().sizeHint().width()+detail_width
+        orientation=Qt.Orientation.Vertical if split.width()<required else Qt.Orientation.Horizontal
+        if orientation==Qt.Orientation.Vertical:
+            # A one-record list must not consume half the reading area at 150%.
+            row_height=max(round(48*scale),self.history.sizeHintForRow(0))
+            self.history.setMaximumHeight(min(round(160*scale),row_height*max(1,min(3,self.history.count()))+24))
+        else:self.history.setMaximumHeight(16777215)
+        if split.orientation()==orientation:return
+        if orientation==Qt.Orientation.Vertical:
+            self.history_horizontal_sizes=split.sizes();split.setOrientation(orientation);split.setSizes([1,3])
+        else:
+            split.setOrientation(orientation);split.setSizes(getattr(self,'history_horizontal_sizes',[310,700]))
+
+    def update_motion_speed(self):
+        value = self.controller.settings.values['motion_speed'] if self.controller is not None else 1.0
+        self.motion_speed_slider.blockSignals(True)
+        self.motion_speed_slider.setValue(round(value * 100))
+        self.motion_speed_slider.blockSignals(False)
+        self.motion_speed_value.setText(t('{speed:g}배', speed=value))
+
+    def show_motion_speed_error(self, message):
+        self.motion_speed_error_text = message
+        # 오류 원문은 일반 텍스트로 보여 주고 긴 진단은 표시 길이를 제한합니다.
+        detail = message[:500] + ('…' if len(message) > 500 else '')
+        self.motion_speed_error.setText(t('회전 속도 변경 실패: {error}', error=detail) if message else '')
+        self.motion_speed_error.setVisible(bool(message))
+
+    def retranslate(self):
+        retranslate_widgets(self)
+        self.chrome.retranslate()
+        self.resize_boundary.grip.setAccessibleName(t('창 크기 조절'))
+        self.update_motion_speed()
+        self.show_motion_speed_error(self.motion_speed_error_text)
+        self.language_combo.blockSignals(True)
+        self.language_combo.setCurrentIndex(self.language_combo.findData(get_language()))
+        self.language_combo.blockSignals(False)
+        self.tabs.setTabText(0, t('변경 기록'))
+        self.tabs.setTabText(1, t('사용 한도'))
+        for index in range(self.history.count()):
+            item = self.history.item(index)
+            item.setText(history_label(item.data(Qt.ItemDataRole.UserRole)))
+        # 비어 있는 앱 기본 안내만 갱신하고 원문이나 별도 내용을 바꾸지 않습니다.
+        if self.history.count() == 0 and self.detail.toPlainText() == self.empty_history_text:
+            self.empty_history_text = t(EMPTY_HISTORY_GUIDANCE)
+            self.detail.setPlainText(self.empty_history_text)
+        self.select_event(self.history.currentItem(), None)
+        self.toggle_evidence(self.evidence_toggle.isChecked())
+
+    def build_usage(self, layout):
+        panel = QFrame()
+        panel.setObjectName('usagePanel')
+        self.usage_panel = panel
+        self.usage_page_layout = layout
+        box = QVBoxLayout(panel)
+        box.setContentsMargins(22, 20, 22, 20)
+        box.setSpacing(12)
+        heading = QHBoxLayout()
+        title = QLabel(t('계정 사용 한도'))
+        set_ui_style(title,'color:#355c50;font-size:21px;font-weight:700;')
+        title.setWordWrap(True);title.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        usage_title=with_symbol(title,'quota');usage_title.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred);heading.addWidget(usage_title,1)
+        self.usage_refresh = QPushButton(t('새로고침'))
+        self.usage_refresh.setIcon(symbol_icon('refresh'))
+        self.usage_refresh.setIconSize(QSize(20, 20))
+        self.usage_refresh.setMinimumHeight(44)
+        self.usage_refresh.setAccessibleName(t('계정 사용 한도 새로고침'))
+        self.usage_refresh.clicked.connect(lambda: self.controller.usage.manual_refresh())
+        heading.addWidget(self.usage_refresh)
+        box.addLayout(heading)
+        self.usage_status = QLabel(t('잔량 조회 준비 · 30초마다 자동 갱신'))
+        self.usage_status.setWordWrap(True)
+        self.usage_status.setTextFormat(Qt.TextFormat.PlainText)
+        set_ui_style(self.usage_status,'color:#355c50;font-size:13px;')
+        box.addWidget(self.usage_status)
+        from usage_widgets import CalendarHero
+        self.usage_hero=CalendarHero(panel)
+        self.usage_hero.setFixedHeight(170)
+        box.addWidget(self.usage_hero,0,Qt.AlignmentFlag.AlignHCenter)
+        self.usage_scroll = QScrollArea()
+        self.usage_scroll.setWidgetResizable(True)
+        self.usage_scroll.setMinimumHeight(120)
+        self.usage_rows = QWidget()
+        self.usage_rows.setObjectName('usageRows')
+        set_ui_style(self.usage_rows,'QWidget#usageRows {background:transparent;}')
+        set_ui_style(self.usage_scroll,'QScrollArea {background:transparent;border:0;} QScrollArea > QWidget {background:transparent;}')
+        self.usage_rows_layout = QVBoxLayout(self.usage_rows)
+        # Keep the large amount and fill away from either-side scrollbars (LTR/RTL).
+        self.usage_rows_layout.setContentsMargins(12, 0, 12, 0)
+        self.usage_rows_layout.setSpacing(10)
+        self.usage_values = QLabel(t('계정 한도 미확인'))
+        self.usage_values.setWordWrap(True)
+        self.usage_values.setTextFormat(Qt.TextFormat.PlainText)
+        self.usage_rows_layout.addWidget(self.usage_values)
+        self.usage_scroll.setWidget(self.usage_rows)
+        box.addWidget(self.usage_scroll, 1)
+        layout.addWidget(panel, 0)
+        layout.addStretch(1)
+        panel.setMaximumHeight(600)
+
+    def display_usage(self, value):
+        stale, busy = value.get('stale', True), value.get('busy', False)
+        checked = value.get('checked_at')
+        updated = t(reset_label(checked)) if checked else t('아직 조회하지 않음')
+        self.usage_status.setText((t('조회 지연 · 이전 조회 값 · ') if stale and checked else '') + t(value.get('status', '미확인')) +
+                                  t('  ·  최종 조회: ') + updated + t('  ·  30초 자동 갱신'))
+        self.usage_refresh.setEnabled(not busy)
+        rows = value.get('rows', [])
+        self.usage_scroll.setMinimumHeight(180 if rows else 100)
+        self.usage_panel.setMaximumHeight(430 if len(rows) <= 1 else 16777215)
+        self.usage_page_layout.setStretch(1, 1 if len(rows) <= 1 else 0)
+        while self.usage_rows_layout.count() > 1:
+            item = self.usage_rows_layout.takeAt(1)
+            if item.widget():
+                # 지연 삭제 전에도 이전 언어의 행이 새 행과 겹쳐 보이지 않게 합니다.
+                item.widget().hide()
+                item.widget().deleteLater()
+        texts = []
+        for row in rows:
+            remaining = row['remaining']
+            label = remaining_text(remaining)
+            text = str(row['bucket']) + " · " + t(row['period']) + "  " + label + "  ·  " + t("초기화: ") + t(reset_label(row['resets_at']))
+            if stale:
+                text += t('  ·  이전 조회 값')
+            texts.append(text)
+            from usage_limit48 import UsageLimitRow
+            self.usage_rows_layout.addWidget(UsageLimitRow(row['bucket'],t(row['period']),
+                remaining,t(reset_label(row['resets_at'])),stale=stale))
+        self.usage_rows_layout.addStretch()
+        self.usage_compact.setText((t('이전 조회 · ') if stale and checked else '') + (remaining_text(rows[0]['remaining']) if rows and rows[0].get('remaining') is not None else t('사용 한도 미확인')))
+        self.usage_compact.setToolTip(percentage_tooltip(rows[0]['remaining']) if rows else t('미확인'))
+        self.usage_values.setText('\n'.join(texts) if texts else t('계정 한도 미확인 · 남은 토큰 개수가 아닌 사용 한도 비율입니다.'))
+        self.usage_values.setVisible(not rows)
+
+    def build_history(self):
+        page = QWidget()
+        layout = QVBoxLayout(page)
+        layout.setContentsMargins(0, 12, 0, 0)
+        layout.setSpacing(8)
+        self.summary = QLabel(t('감시 준비 중'))

```
