from theme import set_ui_style, themed_stylesheet
"""29차 관측소의 화면 조작과 실제 관측값 연결입니다."""
from copy import deepcopy
from pathlib import Path
import time
from shiboken6 import isValid
from PySide6.QtCore import Qt,QTimer,QSize,QRect,QSignalBlocker
from PySide6.QtGui import QPainter,QColor
from PySide6.QtWidgets import (QWidget,QFrame,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,
    QListWidget,QListWidgetItem,QSlider,QComboBox,QFileDialog,QMessageBox,QApplication,QStackedWidget,QScrollArea,QSizePolicy,QCheckBox,QLayout,QStyle,QStyleOptionButton,QDialog,
    QFormLayout,QTabWidget)
from emoji_widgets47 import EmojiLabel as QLabel
from i18n import translate as t,get_language,provider_language
from panel_locales50 import panel_text as tr
from typography import app_font
from ui_layout import OrbitComboBox as QComboBox,ResponsiveRow,PageStack as QStackedWidget


def present_event(event,private=False):
    """저장 원문은 유지하고 표시 사본만 정리합니다."""
    if private:
        keys=('id','target','time','before','after','kind','role','activity_type','activity_action','speed_before','speed_after')
        value={key:deepcopy(event[key]) for key in keys if key in event}
        value.update(chat_name=tr('비공개 채팅','Private chat'),task_summary='',reason=tr('프라이버시 모드에서 설명을 가렸습니다.','Details hidden in privacy mode.'))
        return value
    return deepcopy(event)


def pause_notice(notice):
    notice._hover_remaining=notice.timer.remainingTime() if notice.timer.isActive() else getattr(notice,'_hover_remaining',-1)
    notice.timer.stop()


def resume_notice(notice):
    remaining=getattr(notice,'_hover_remaining',-1)
    if remaining>0 and not getattr(notice,'pinned',False):notice.timer.start(remaining)


def mask_details(window):
    """목록·선택 카드·원문·툴팁을 함께 갱신해 기존 열린 정보도 가립니다."""
    from app import history_label
    private=window.controller.settings.values.get('broadcast_mode',False)
    for i in range(window.history.count()):
        item=window.history.item(i);event=item.data(Qt.ItemDataRole.UserRole)
        item.setText(history_label(present_event(event,private)))
        item.setToolTip('')
    window.select_event(window.history.currentItem(),None)
    if private:
        window.diagnostics.hide()
        for child in window.findChildren(QWidget):child.setToolTip('')
    elif window.diagnostics.original_text:window.diagnostics.setPlainText(window.diagnostics.original_text)


def style_notice(notice):
    set_ui_style(notice,'#notice{background:#fbfffe;border:1px solid #bdd8d0;border-radius:18px;} QLabel{background:transparent;color:#193a37;font-weight:700;}')
    notice.title_marker.hide()
    for label in notice.findChildren(QLabel):
        css=label.property('orbit_style_source') or label.styleSheet()
        import re
        css=css.replace('background:#385064','background:#d4f3e7')
        set_ui_style(label,css.replace('font-weight:600','font-weight:700').replace('font-weight:500','font-weight:700'))


class SceneCanvas(QWidget):
    """기존 GPU 작업자의 실제 투명 프레임을 공유합니다."""
    def __init__(self,controller):
        super().__init__();self.controller=controller;self.setMinimumSize(200,180)
        self.setMouseTracking(True);self.setAccessibleName(tr('실시간 입체 관측소','Live 3D observatory'))
    def showEvent(self,event):
        from calendar_motion import set_calendar_motion_visible,set_calendar_motion_size
        set_calendar_motion_visible(self,True);set_calendar_motion_size(self,max(32,min(2160,round(min(self.width(),self.height())*self.devicePixelRatioF()))))
        super().showEvent(event)
    def hideEvent(self,event):
        from calendar_motion import set_calendar_motion_visible
        set_calendar_motion_visible(self,False);super().hideEvent(event)
    def resizeEvent(self,event):
        super().resizeEvent(event)
        if self.isVisible():
            from calendar_motion import set_calendar_motion_size
            set_calendar_motion_size(self,max(32,min(2160,round(min(self.width(),self.height())*self.devicePixelRatioF()))))
    def calendar_frame_ready(self):
        if self.isVisible():self.update()
    def paintEvent(self,event):
        from calendar_motion import get_calendar_frame
        image=get_calendar_frame();p=QPainter(self)
        try:
            if image is not None and not image.isNull():
                side=min(self.width(),self.height());x=(self.width()-side)//2;y=(self.height()-side)//2
                p.drawImage(x,y,image.scaled(side,side,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
        finally:
            # 그리기 구간을 벗어나기 전에 모의 호출이 보관한 참조도 비활성화합니다.
            p.end()
    def mouseMoveEvent(self,event):
        self.controller.orbit29.pointer=[event.position().x()/max(1,self.width())*2-1,event.position().y()/max(1,self.height())*2-1]
        self.controller.orbit29.feed_scene()
    def mouseReleaseEvent(self,event):
        if event.button()==Qt.MouseButton.LeftButton:
            side=min(self.width(),self.height());x=(event.position().x()-(self.width()-side)/2)/side;y=(event.position().y()-(self.height()-side)/2)/side
            self.controller.orbit29.hit(x,y)


class WrappedAgents(QListWidget):
    """긴 이름은 가로 스크롤 없이 전체 행 높이에 맞춰 표시합니다."""
    def resizeEvent(self,event):
        super().resizeEvent(event);self.fit_rows()
    def fit_rows(self):
        width=max(80,self.viewport().width()-28)
        for index in range(self.count()):
            item=self.item(index)
            height=self.fontMetrics().boundingRect(QRect(0,0,width,3000),Qt.TextFlag.TextWordWrap,item.text()).height()
            item.setSizeHint(QSize(0,max(48,height+24)))


class ObservatoryPanel(QFrame):
    def __init__(self,controller):
        super().__init__();self.controller=controller;self.setObjectName('observatoryHero')
        outer=QHBoxLayout(self);outer.setContentsMargins(20,20,20,20);outer.setSpacing(24)
        self.canvas=SceneCanvas(controller);outer.addWidget(self.canvas,2)
        right=QFrame();right.setObjectName('activitySurface');right.setMinimumWidth(0);right.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Expanding);outer.addWidget(right,3)
        # 현재 작업은 한 면에서 읽고 하위 배치용 위젯은 배경을 칠하지 않습니다.
        set_ui_style(right,'''QFrame#activitySurface {background:#ffffff;border:1px solid #d0e5db;border-radius:16px;}
            QFrame#activitySurface QLabel {background:transparent;border:0;font-size:13px;}
            QFrame#activitySurface QWidget#activityContent,
            QFrame#activitySurface QWidget#activityViewport,
            QFrame#activitySurface QWidget#activityActions,
            QFrame#activitySurface QFrame#activityObservations,
            QFrame#activitySurface QFrame#activityReplay,
            QFrame#activitySurface QScrollArea,
            QFrame#activitySurface QListWidget {background:transparent;border:0;border-radius:0;}
            QFrame#activitySurface QListWidget {padding:0;}
            QFrame#activitySurface QSlider {background:transparent;}''')
        body=QVBoxLayout(right);body.setContentsMargins(18,18,18,16);body.setSpacing(14)
        self.content_scroll=QScrollArea();self.content_scroll.setWidgetResizable(True);self.content_scroll.setFrameShape(QFrame.Shape.NoFrame);self.content_scroll.viewport().setObjectName('activityViewport');self.content_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff);body.addWidget(self.content_scroll,1)
        content=QWidget();content.setObjectName('activityContent');content.setMinimumWidth(0);self.content_scroll.setWidget(content);section=QVBoxLayout(content);section.setContentsMargins(0,0,8,0);section.setSpacing(10)
        self.caption=QLabel(tr('현재 작업','Current activity'));self.caption.setObjectName('sectionCaption');section.addWidget(self.caption)
        self.heading=QLabel();self.heading.setObjectName('currentTask');self.heading.setWordWrap(True);self.heading.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred);set_ui_style(self.heading,'font-size:22px;');section.addWidget(self.heading)
        self.state=QLabel();self.state.setWordWrap(True);self.state.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred);section.addWidget(self.state)
        card=QFrame();card.setObjectName('activityObservations');info=QVBoxLayout(card);info.setContentsMargins(0,8,0,8)
        self.observations=QLabel();self.observations.setWordWrap(True);self.observations.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred);info.addWidget(self.observations);section.addWidget(card)
        self.away=QLabel();self.away.setWordWrap(True);self.away.setObjectName('sectionCaption');section.addWidget(self.away)
        self.agents=WrappedAgents();self.agents.setWordWrap(True);self.agents.setTextElideMode(Qt.TextElideMode.ElideRight);self.agents.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff);self.agents.setMinimumHeight(100);self.agents.setMaximumHeight(210);section.addWidget(self.agents,1)
        self.agents.itemClicked.connect(self.select_agent)
        row_buttons=[]
        self.pin=QPushButton();self.pin.clicked.connect(self.pin_agent);row_buttons.append(self.pin)
        self.bookmark=QPushButton();self.bookmark.clicked.connect(self.bookmark_event);row_buttons.append(self.bookmark)
        self.copy=QPushButton();self.copy.clicked.connect(self.copy_id);row_buttons.append(self.copy);actions=ResponsiveRow(row_buttons);actions.setObjectName('activityActions');section.addWidget(actions)
        replay=QFrame();replay.setObjectName('activityReplay');controls=QVBoxLayout(replay);controls.setContentsMargins(0,0,0,0);controls.setSpacing(8);body.addWidget(replay)
        self.timeline=QSlider(Qt.Orientation.Horizontal);self.timeline.setAccessibleName(tr('저장 기록 재생','Replay saved history'));self.timeline.valueChanged.connect(self.seek);controls.addWidget(self.timeline)
        replay_row=QHBoxLayout();controls.addLayout(replay_row)
        self.replay_label=QLabel();self.replay_label.setWordWrap(True);self.replay_label.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred);replay_row.addWidget(self.replay_label,1)
        self.live=QPushButton(tr('실시간 복귀','Return to live'));self.live.clicked.connect(lambda:self.seek(len(self.controller.features.snapshot().get('events',[]))));replay_row.addWidget(self.live)
        self.selected_target=None;self.replaying=False;self.refresh()
    def refresh(self):
        self.caption.setText(tr('현재 작업','Current activity'))
        features=self.controller.features; private=self.controller.settings.values.get('broadcast_mode',False)
        live_snapshot=features.snapshot()
        # 재생 자료는 고정하되 개인정보 가림과 번역은 현재 표시 설정을 적용합니다.
        snapshot=self.replay_snapshot if self.replaying else live_snapshot
        if not self.replaying and hasattr(self.controller,'orbit29'):self.controller.orbit29.snapshot_cache=snapshot
        agents=snapshot.get('agents',[])
        self.agents.clear()
        labels={'active':('진행 중','Active'),'running':('진행 중','Active'),'assigned':('배정','Assigned'),'resumed':('재개','Resumed'),'complete':('완료','Complete'),'completed':('완료','Complete'),'waiting':('응답 대기','Waiting'),'error':('오류','Error'),'retrying':('재시도','Retrying'),'unknown':('상태 미확인','State unknown'),'aborted':('■ 중단','■ Aborted')}
        for agent in sorted(agents,key=lambda a:not a.get('pinned')):
            title=tr('비공개 채팅','Private chat') if private else str(agent.get('title') or agent.get('chat_name') or tr('제목 미확인','Title unavailable'))
            status=tr(*labels.get(agent.get('status'),labels['unknown']))
            item=QListWidgetItem(('★ ' if agent.get('pinned') else '')+title+' · '+status)
            item.setToolTip('' if private else title+' · '+status);item.setData(Qt.ItemDataRole.UserRole,agent.get('target'));self.agents.addItem(item)
        events=snapshot.get('events',[]);last=events[-1] if events else {}
        shown=present_event(last,private)
        self.heading.setText(shown.get('chat_name') or shown.get('title') or tr('새 변경을 기다립니다','Waiting for changes'))
        from orbit_features import task_hint
        self.state.setText((tr('기록된 작업 · ','Recorded task · ')+task_hint(shown,get_language())) if last and task_hint(shown,get_language()) else tr('기록된 작업을 기다립니다.','Waiting for recorded activity.'))
        target=last.get('target')
        selected=snapshot.get('selected',{}).get(target,{})
        executed=snapshot.get('executed',{}).get(target,{})
        from notice_format import display_model,friendly_effort
        def setting(value):return display_model(value.get('model'))+' / '+friendly_effort(value.get('effort'))
        self.observations.setText(tr('선택한 설정','Selected settings')+'\n'+(setting(selected) if selected else tr('선택 기록이 아직 없습니다.','No selection has been recorded yet.'))+'\n\n'+tr('최근 실행에서 확인','Observed in the latest run')+'\n'+(setting(executed) if executed else tr('실행 기록이 아직 없습니다.','No execution has been recorded yet.')))
        self.agents.fit_rows()
        summary=features.away_summary()
        count=summary.get('count',summary.get('total',0)) if isinstance(summary,dict) else len(summary) if isinstance(summary,list) else 0
        self.away.setText(tr('자리비움 이후','Since last visit')+f' · {count} '+tr('건 · 실제 기록 기준','events · recorded activity'))
        self.pin.setText(tr('★ 관심 채팅','★ Pin chat'));self.bookmark.setText(tr('☆ 기록 보관','☆ Bookmark'));self.copy.setText(tr('채팅 ID 복사','Copy chat ID'))
        self.copy.setToolTip(tr('직접 이동은 지원 확인 전 제공하지 않습니다.','Direct navigation is unavailable until verified.'))
        self.live.setText(tr('실시간 복귀','Return to live'))
        self.timeline.setAccessibleName(tr('저장 기록 재생','Replay saved history'))
        self.timeline.blockSignals(True);self.timeline.setRange(0,len(live_snapshot.get('events',[])))
        if not self.replaying:self.timeline.setValue(len(events))
        self.timeline.blockSignals(False)
        if self.replaying:
            self.replay_label.setText(tr('기록 재생 · 실제 설정은 바뀌지 않습니다','History replay · actual settings stay unchanged')+' · '+str(last.get('time','')))
        else:
            self.replay_label.setText(tr('실시간','Live'));self.replay_label.setToolTip(tr('슬라이더를 움직이면 저장한 기록만 다시 봅니다. 실제 설정은 바뀌지 않습니다.','Move the slider to replay saved history. Actual settings stay unchanged.'))
    def select_agent(self,item):
        self.selected_target=item.data(Qt.ItemDataRole.UserRole);self.controller.orbit29.open_target(self.selected_target)
    def pin_agent(self):
        target=self.selected_target or (self.controller.features.snapshot().get('events') or [{}])[-1].get('target')
        if target:
            self.controller.features.set_pin(target,target not in self.controller.features.pins);self.refresh();self.controller.orbit29.feed_scene()
    def bookmark_event(self):
        item=self.controller.window.history.currentItem()
        if item:
            key=item.data(Qt.ItemDataRole.UserRole).get('id')
            if key:self.controller.features.set_bookmark(key,key not in self.controller.features.bookmarks);self.controller.orbit29.show_bookmarks()
    def copy_id(self):
        item=self.controller.window.history.currentItem()
        target=self.selected_target or (item.data(Qt.ItemDataRole.UserRole).get('target') if item else '')
        if target:QApplication.clipboard().setText(str(target))
    def seek(self,index):
        events=self.controller.features.snapshot().get('events',[])
        if index>=len(events):self.replaying=False;self.refresh();self.controller.orbit29.feed_scene();return
        event=events[index];snapshot=self.controller.features.snapshot(through=event['id']);self.replay_snapshot=snapshot;self.replay_id=event['id'];self.replaying=True
        self.replay_label.setText(tr('기록 재생 · 실제 설정은 바뀌지 않습니다','History replay · actual settings stay unchanged')+' · '+str(event.get('time','')))
        self.controller.orbit29.feed_scene(snapshot=snapshot);self.controller.show(event.get('id'))


class OrbitExperience:
    def __init__(self,controller):
        self.controller=controller;self.pointer=[0,0];self.transition=1.;self.transition_started=time.monotonic();self.last_health=None
        self.snapshot_cache=controller.features.snapshot()
        self.click_started=None
        self.scene={};self.docked=False;self.expanded_size=None;self._notifying_health=False
        self.timer=QTimer(controller.gui_owner);self.timer.setInterval(40);self.timer.timeout.connect(self.animate)
        self.panel=ObservatoryPanel(controller)
        self.install_navigation();self.install_controls();self.apply_text_size();self.feed_scene()
    def install_navigation(self):
        window=self.controller.window;layout=window.layout();tabs=window.tabs
        page_index=layout.indexOf(tabs);layout.removeWidget(tabs);wrapper=QWidget();row=QHBoxLayout(wrapper);row.setContentsMargins(0,0,0,0)
        navigation=QFrame();navigation.setObjectName('navigationSurface')
        nav=QVBoxLayout(navigation);nav.setContentsMargins(8,12,8,12);nav.setSpacing(8)
        # 작은 창에서도 항목을 압축하지 않고 원래 탐색 프레임을 스크롤합니다.
        nav.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        self.navigation_scroll=QScrollArea();self.navigation_scroll.setObjectName('navigationScroll')
        self.navigation_scroll.setWidgetResizable(True);self.navigation_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.navigation_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.navigation_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.navigation_scroll.setMinimumWidth(172);self.navigation_scroll.setMaximumWidth(204)
        self.navigation_scroll.setWidget(navigation);row.addWidget(self.navigation_scroll)
        self.stack=QStackedWidget();self.stack.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Ignored);self.stack.addWidget(self.panel);self.stack.addWidget(tabs);self.stack.setCurrentIndex(1);row.addWidget(self.stack,1);tabs.tabBar().hide()
        # Keep the private snapshot backend for bookmarks/replay; remove its old scene page from navigation.
        self.observatory_button=QPushButton(tr('작업 현황','Overview'),navigation);self.observatory_button.setCheckable(True);self.observatory_button.setEnabled(False);self.observatory_button.hide()
        self.home_button = QPushButton(t('대시보드'))
        self.home_button.setCheckable(True)
        self.home_button.clicked.connect(lambda: self.open_page(window.home_index50))
        nav.insertWidget(0, self.home_button)
        self.nav_buttons=[]
        for index,ko,en in ((0,'변경 기록','Activity'),(1,'사용 한도','Usage')):
            button=QPushButton(tr(ko,en));button.setMinimumWidth(130);button.setCheckable(True);button.clicked.connect(lambda checked=False,i=index:self.open_page(i));nav.addWidget(button);self.nav_buttons.append(button)
        self.history_scope = 'activity'
        self.bookmarks = QPushButton(tr('★ 보관한 기록', '★ Bookmarks'))
        self.bookmarks.setCheckable(True)
        self.bookmarks.clicked.connect(self.show_bookmarks)
        nav.addWidget(self.bookmarks)
        self.all_records = QPushButton(tr('전체 기록', 'All activity'))
        self.all_records.setCheckable(True)
        self.all_records.clicked.connect(self.show_all)
        nav.addWidget(self.all_records)
        nav.addStretch()
        window.history.model().rowsInserted.connect(self._history_inserted)
        tabs.currentChanged.connect(self.update_navigation)
        self.stack.currentChanged.connect(self.update_navigation)
        tabs.currentChanged.connect(self.stack.reveal)
        self.update_navigation()
        layout.insertWidget(page_index, wrapper, 1)

    def update_navigation(self, *_):
        tabs = self.controller.window.tabs
        in_main = self.stack.currentWidget() is tabs
        index = tabs.currentIndex()
        in_history = in_main and index == 0
        self.home_button.setChecked(in_main and index == self.controller.window.home_index50)
        self.nav_buttons[0].setChecked(in_history and self.history_scope == 'activity')
        self.nav_buttons[1].setChecked(in_main and index == 1)
        self.bookmarks.setChecked(in_history and self.history_scope == 'bookmarks')
        self.all_records.setChecked(in_history and self.history_scope == 'all')

    def open_page(self, index):
        if index == 0:
            self._set_history_scope('activity')
        self._select_page(index)

    def _select_page(self, index):
        self.stack.setCurrentIndex(1)
        self.controller.window.tabs.setCurrentIndex(index)
        self.update_navigation()

    def _set_history_scope(self, scope):
        if scope == self.history_scope and scope != 'bookmarks':
            return
        self.history_scope = scope
        self._filter_history_records()

    def _filter_history_records(self):
        c = self.controller
        history = c.window.history
        first_visible = None
        only_bookmarks = self.history_scope == 'bookmarks'
        for index in range(history.count()):
            item = history.item(index)
            bookmarked = item.data(Qt.ItemDataRole.UserRole).get('id') in c.features.bookmarks
            visible = not only_bookmarks or bookmarked
            item.setHidden(not visible)
            if visible and first_visible is None:
                first_visible = item
        current = history.currentItem()
        if current is None or current.isHidden():
            history.setCurrentItem(first_visible)

    def _history_inserted(self, *_):
        if self.history_scope == 'bookmarks':
            QTimer.singleShot(0, self.controller.window, self._filter_history_records)

    def install_controls(self):
        c = self.controller
        window = c.window
        self.ui_labels = []
        self.preference_combos = {}
        self.preference_checks = {}
        self.preference_pages = []

        self.controls_dialog = QDialog(window)
        self.controls_dialog.setObjectName('orbitPreferences')
        self.controls_dialog.setMinimumSize(420, 350)
        self.controls_dialog.setWindowModality(Qt.WindowModality.WindowModal)
        layout = QVBoxLayout(self.controls_dialog)
        layout.setContentsMargins(20, 10, 20, 20)
        layout.setSpacing(12)
        from window_chrome48 import install_dialog_chrome
        install_dialog_chrome(self.controls_dialog, layout)
        self.controls = QTabWidget()
        self.controls.setObjectName('settingsTabs')
        self.controls.setDocumentMode(True)
        self.controls.tabBar().setExpanding(False)
        self.controls.tabBar().setDrawBase(False)
        self.controls.tabBar().setUsesScrollButtons(True)
        self.controls.tabBar().setElideMode(Qt.TextElideMode.ElideNone)
        layout.addWidget(self.controls, 1)

        display = self._preference_page('화면 설정', 'Display settings')
        form = self._preference_form(display)
        window.header_layout.removeWidget(window.language_combo)
        self._preference_row(form, '언어', 'Language', window.language_combo)
        self.theme_combo = self._preference_combo(form, 'ui_theme', '화면 테마', 'Appearance', (
            ('system', '자동', 'Automatic'), ('light', '라이트', 'Light'), ('dark', '다크', 'Dark')))
        self.text_size = QComboBox()
        for value in (90, 100, 115, 130, 150):
            self.text_size.addItem(f'{value}%', value)
        self.text_size.setCurrentIndex(max(0, self.text_size.findData(c.settings.values.get('text_scale', 100))))
        self.text_size.currentIndexChanged.connect(lambda _: self.option('text_scale', self.text_size.currentData()))
        self._preference_row(form, '글자 크기', 'Text size', self.text_size)
        self.appearance_button = self._preference_button('색상 꾸미기', 'Customize colors', self.show_appearance)
        self._preference_row(form, '색상과 조명 설정', 'Colors and ambient light', self.appearance_button)
        self._preference_divider(display)
        self.location_label = QLabel(tr('네트워크 추정 · 위치 정보 없음', 'Network estimate · Location unavailable'))
        self.location_label.setObjectName('settingsHint')
        self.location_label.setWordWrap(True)
        self.location_label.setTextFormat(Qt.TextFormat.PlainText)
        self.location_button = self._preference_button(
            '지역 변경', 'Change location', lambda: self._open_separate_dialog(c.show_weather_location))
        location_form = self._preference_form(display)
        location_form.addRow(self.location_label, self.location_button)
        display.addStretch(1)

        motion = self._preference_page('움직임과 알림', 'Motion and alerts')
        self.view = QComboBox(self.controls)
        self.view.addItem(tr('날짜별 조형', 'Daily sculpture'), 'calendar')
        self.view.hide()
        self.play = QPushButton()
        self.play.setCheckable(True)
        self.play.setMinimumHeight(44)
        self.play.setChecked(c.settings.values.get('motion_paused', False))
        self.play.toggled.connect(lambda value: self.option('motion_paused', value))
        self.privacy = QPushButton()
        self.privacy.setCheckable(True)
        self.privacy.setMinimumHeight(44)
        self.privacy.setChecked(c.settings.values.get('broadcast_mode', False))
        self.privacy.toggled.connect(lambda value: self.option('broadcast_mode', value))
        motion.addWidget(ResponsiveRow([self.play, self.privacy], maximum_columns=2))

        motion_row = QHBoxLayout()
        motion_row.setContentsMargins(0, 0, 0, 0)
        motion_row.setSpacing(12)
        motion_row.addWidget(window.motion_speed_slider, 1)
        motion_row.addWidget(window.motion_speed_value)
        window.motion_speed_slider.setMinimumHeight(44)
        window.motion_speed_reset.setMinimumHeight(44)
        motion_row.addWidget(window.motion_speed_reset)
        old_motion = next(
            (item.layout() for index in range(window.layout().count())
             if (item := window.layout().itemAt(index)).layout() is not None
             and item.layout().indexOf(window.motion_speed_label) >= 0),
            None)
        if old_motion is not None:
            old_motion.removeWidget(window.motion_speed_label)
            window.layout().removeItem(old_motion)
            old_motion.deleteLater()
        window.motion_speed_label.hide()
        motion_widget = QWidget()
        motion_widget.setLayout(motion_row)
        motion_form = self._preference_form(motion)
        self._preference_row(motion_form, '회전 속도', 'Rotation speed', motion_widget,
                             buddy=window.motion_speed_slider)
        window.layout().removeWidget(window.motion_speed_error)
        self.quality_combo = self._preference_combo(
            motion_form, 'render_quality', '그래픽 옵션', 'Graphics options', (
                ('eco', '낮음 · 30 FPS', 'Low · 30 FPS'),
                ('balanced', '기본 · 60 FPS', 'Default · 60 FPS'),
                ('high', '고성능 · 120 FPS', 'High performance · 120 FPS')), default='balanced')
        self.quality_descriptions = (
            ('초당 30프레임을 목표로 자원 사용을 줄입니다.', 'Target 30 frames per second with lower resource use.'),
            ('초당 60프레임을 목표로 재생합니다.', 'Target 60 frames per second.'),
            ('초당 120프레임을 목표로 재생합니다. 실제 속도는 기기 성능과 원본 모션에 따라 달라집니다.',
             'Target 120 frames per second. Actual motion depends on hardware and the source artwork.'))
        self.quality_hint = QLabel()
        self.quality_hint.setObjectName('settingsHint')
        self.quality_hint.setWordWrap(True)
        motion_form.addRow(self.quality_hint)
        motion.addWidget(window.motion_speed_error)
        self._preference_divider(motion)
        for key, ko, en, description_ko, description_en in (
            ('reduced_motion', '움직임 줄이기', 'Reduce motion',
             '입체 조형의 움직임을 최소화합니다.', 'Minimize animation of the sculpture.'),
            ('edge_docking', '화면 가장자리에 붙이기', 'Dock at screen edge',
             '가장자리에서는 작게 접고 마우스를 올리면 펼칩니다.', 'Fold near the edge; hover to expand.'),
            ('notification_sound', '알림 소리', 'Notification sound',
             '변경 알림이 올 때 짧은 소리를 냅니다.', 'Play a short sound for new notifications.')):
            self._preference_check(motion, key, ko, en, description_ko, description_en)
        self.notice_position_combo = self._preference_combo(
            self._preference_form(motion), 'notice_position', '알림 위치', 'Notification position', (
                ('bottom_right', '오른쪽 아래', 'Bottom right'), ('top_left', '왼쪽 위', 'Top left'),
                ('bottom_left', '왼쪽 아래', 'Bottom left'), ('top_right', '오른쪽 위', 'Top right')))
        motion.addStretch(1)

        help_page = self._preference_page('도움말과 업데이트', 'Help and updates')
        for ko, en, dk, de, callback in (
            ('문제 확인용 파일 저장', 'Save diagnostic file', '개인 원문 없이 진단 ZIP을 저장합니다.',
             'Save a diagnostic ZIP without private source records.', self.diagnostics),
            ('새 버전 확인', 'Check for update', '공식 저장소에서 새 버전을 확인합니다.',
             'Check the official repository for a newer version.',
             lambda: self._open_separate_dialog(self.check_update))):
            button = self._preference_button(ko, en, callback)
            hint = QLabel()
            hint.setObjectName('settingsHint')
            hint.setWordWrap(True)
            self.ui_labels.append((hint, dk, de))
            self._preference_form(help_page).addRow(hint, button)
        help_page.addStretch(1)

        self.controls_toggle = QPushButton()
        self.controls_toggle.setObjectName('windowSettings')
        self.controls_toggle.setCheckable(True)
        self.controls_toggle.toggled.connect(self.show_controls)
        self.controls_dialog.finished.connect(lambda _: self.controls_toggle.setChecked(False))
        window.header_layout.insertWidget(2, self.controls_toggle)
        self.retranslate_preferences()

    def _preference_page(self, ko, en):
        canvas = QWidget()
        canvas.setObjectName('settingsCanvas')
        rows = QVBoxLayout(canvas)
        rows.setContentsMargins(4, 14, 10, 12)
        rows.setSpacing(12)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setWidget(canvas)
        self.controls.addTab(scroll, tr(ko, en))
        self.preference_pages.append((ko, en))
        return rows

    @staticmethod
    def _preference_form(parent):
        form = QFormLayout()
        form.setLabelAlignment(Qt.AlignmentFlag.AlignLeading | Qt.AlignmentFlag.AlignVCenter)
        form.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapLongRows)
        form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        form.setHorizontalSpacing(24)
        form.setVerticalSpacing(8)
        parent.addLayout(form)
        return form

    def _preference_row(self, form, ko, en, widget, buddy=None):
        label = QLabel()
        label.setObjectName('settingsSection')
        label.setWordWrap(True)
        label.setBuddy(buddy or widget)
        self.ui_labels.append((label, ko, en))
        widget.setMinimumHeight(44)
        form.addRow(label, widget)

    def _preference_combo(self, form, key, ko, en, choices, default=None):
        combo = QComboBox()
        for value, source, english in choices:
            combo.addItem(tr(source, english), value)
        self.preference_combos[key] = (combo, choices, default or choices[0][0])
        self._sync_preference_value(key)
        combo.currentIndexChanged.connect(lambda _: self.option(key, combo.currentData()))
        self._preference_row(form, ko, en, combo)
        return combo

    def _preference_check(self, rows, key, ko, en, description_ko, description_en):
        check = QCheckBox()
        check.setMinimumHeight(44)
        check.setChecked(self.controller.settings.values.get(key, False))
        check.toggled.connect(lambda value: self.option(key, value))
        self.preference_checks[key] = (check, description_ko, description_en)
        self.ui_labels.append((check, ko, en))
        rows.addWidget(check)

    def _preference_button(self, ko, en, callback):
        button = QPushButton()
        button.setMinimumHeight(44)
        button.clicked.connect(callback)
        self.ui_labels.append((button, ko, en))
        return button

    @staticmethod
    def _preference_divider(rows):
        divider = QFrame()
        divider.setObjectName('settingsDivider')
        divider.setFixedHeight(1)
        rows.addWidget(divider)

    def _sync_preference_value(self, key):
        settings = self.controller.settings.values
        if key in self.preference_combos:
            combo, _, default = self.preference_combos[key]
            with QSignalBlocker(combo):
                combo.setCurrentIndex(max(0, combo.findData(settings.get(key, default))))
        if key in self.preference_checks:
            check, _, _ = self.preference_checks[key]
            with QSignalBlocker(check):
                check.setChecked(bool(settings.get(key, False)))
        elif key == 'text_scale':
            with QSignalBlocker(self.text_size):
                self.text_size.setCurrentIndex(max(0, self.text_size.findData(settings.get(key, 100))))
        elif key == 'scene_mode':
            with QSignalBlocker(self.view):
                self.view.setCurrentIndex(max(0, self.view.findData(settings.get(key, 'calendar'))))
        elif key in ('broadcast_mode', 'motion_paused'):
            button = self.privacy if key == 'broadcast_mode' else self.play
            with QSignalBlocker(button):
                button.setChecked(bool(settings.get(key, False)))

    def _preference_parent(self):
        return self.controls_dialog if self.controls_dialog.isVisible() else self.controller.window

    def _open_separate_dialog(self, callback):
        self.controls_dialog.accept()
        callback()

    def show_controls(self, visible):
        if visible:
            self.apply_text_size()
            available = self.controller.window.screen().availableGeometry()
            self.controls_dialog.resize(min(760, available.width()-40), min(660, available.height()-40))
            self.controls_dialog.show()
            self.controls_dialog.raise_()
            if self.controls.currentIndex() == 0:
                self.controller.window.language_combo.setFocus()
            else:
                self.controls.tabBar().setFocus()
        else:
            self.controls_dialog.hide()

    def retranslate_preferences(self):
        title = tr('화면·위젯 설정', 'Display and widget')
        self.controls_dialog.setWindowTitle(title)
        self.controls_toggle.setText(title)
        self.controls_toggle.setAccessibleName(title)
        self.controls_toggle.setToolTip(tr('테마·언어·글자 크기·움직임·지역을 설정합니다.',
                                           'Set theme, language, text size, motion and location.'))
        for index, (ko, en) in enumerate(self.preference_pages):
            self.controls.setTabText(index, tr(ko, en))
        for widget, ko, en in self.ui_labels:
            widget.setText(tr(ko, en))
            if isinstance(widget, QLabel) and widget.buddy() is not None:
                widget.buddy().setAccessibleName(tr(ko, en))
        for combo, choices, _ in self.preference_combos.values():
            with QSignalBlocker(combo):
                for index, (_, ko, en) in enumerate(choices):
                    combo.setItemText(index, tr(ko, en))
        for check, ko, en in self.preference_checks.values():
            description = tr(ko, en)
            check.setToolTip(description)
            check.setAccessibleDescription(description)
        for index, (ko, en) in enumerate(self.quality_descriptions):
            self.quality_combo.setItemData(index, tr(ko, en), Qt.ItemDataRole.ToolTipRole)
        self.update_labels()

    def update_labels(self):
        c=self.controller
        self.quality_hint.setText(self.quality_combo.itemData(
            self.quality_combo.currentIndex(), Qt.ItemDataRole.ToolTipRole) or '')
        self.stack.set_reduced_motion(bool(c.settings.values.get('reduced_motion',False)))
        c.window.brand_mark.set_reduced_motion(bool(c.settings.values.get('reduced_motion',False)))
        self.stack.set_quality(c.settings.values.get('render_quality','balanced'))
        c.window.brand_mark.set_quality(c.settings.values.get('render_quality','balanced'))
        self.play.setText(tr('▶ 재생','▶ Play') if c.settings.values.get('motion_paused') else tr('Ⅱ 일시정지','Ⅱ Pause'))
        self.privacy.setToolTip(tr('화면에서 채팅 제목과 작업 설명을 가립니다. 저장된 기록은 그대로 유지됩니다.','Hide chat titles and task descriptions on screen. Stored records stay unchanged.'))
        self.privacy.setText(tr('프라이버시 모드 켜짐','Privacy on') if c.settings.values.get('broadcast_mode') else tr('프라이버시 모드','Privacy mode'))
    def retranslate(self):
        self.retranslate_preferences()
        self.home_button.setText(t('대시보드'))
        for button, ko, en in (
            (self.nav_buttons[0], '변경 기록', 'Activity'), (self.nav_buttons[1], '사용 한도', 'Usage'),
            (self.bookmarks, '★ 보관한 기록', '★ Bookmarks'), (self.all_records, '전체 기록', 'All activity'),
            (self.observatory_button, '작업 현황', 'Overview')):
            button.setText(tr(ko, en).lstrip('★ ') if button is self.bookmarks else tr(ko, en))
        self.view.setItemText(0, tr('날짜별 조형', 'Daily sculpture'))
        self.panel.live.setText(tr('실시간 복귀', 'Return to live'))
        self.panel.refresh()
        QTimer.singleShot(0, self.fit_navigation)

    def show_appearance(self):
        from appearance35 import AppearanceDialog
        c = self.controller
        dialog = AppearanceDialog(
            c.settings.values.get('appearance35'), self.apply_appearance, self._preference_parent(),
            language=get_language(), palette_library=c.settings.values.get('palettes50', []),
            on_save_palettes=c.save_palettes50)
        self.apply_text_size()
        try:dialog.exec()
        finally:dialog.deleteLater()

    def apply_appearance(self,candidate):
        """화면과 저장값을 함께 복원하고 저장 실패를 숨기지 않습니다."""
        from appearance35 import normalize_config
        from theme import configure_appearance
        c=self.controller
        value=normalize_config(candidate)
        existed='appearance35' in c.settings.values
        previous=c.settings.values.get('appearance35')
        old=normalize_config(previous)
        try:
            configure_appearance(value)
            c.settings.values['appearance35']=value
            c.settings.save()
        except Exception:
            if existed:c.settings.values['appearance35']=previous
            else:c.settings.values.pop('appearance35',None)
            configure_appearance(old)
            c.orbit.update()
            raise
        self.apply_text_size()
        c.orbit.update()
        for notice in c.notices.values():notice.update()

    def option(self,key,value):
        if key=='scene_mode' and value!='calendar':raise ValueError('날짜별 그림만 지원합니다.')
        if key=='ui_theme':
            from theme import normalize_theme_mode
            value=normalize_theme_mode(value)
        c=self.controller;previous=c.settings.values.get(key);had_value=key in c.settings.values
        c.settings.values[key]=value
        try:c.settings.save()
        except Exception as error:
            if had_value:
                c.settings.values[key]=previous
            else:
                c.settings.values.pop(key,None)
            self._sync_preference_value(key)
            QMessageBox.warning(self._preference_parent(),tr('저장 실패','Save failed'),str(error));return
        if key=='broadcast_mode':
            for notice in c.notices.values():notice.broadcast_mode=bool(value);notice.update_event(notice.notice_event)
            mask_details(c.window);self.panel.refresh()
        self._sync_preference_value(key)
        if key=='notice_position':
            c.layout_notices()
        if key=='ui_theme':
            from theme import apply_theme
            apply_theme(value);self.apply_text_size()
        if key=='text_scale':self.apply_text_size();c.orbit._request_motion_size()
        if key=='edge_docking' and not value:self.expand()
        self.update_labels();self.feed_scene()
        if hasattr(c, 'workspace_panel'):
            from operations37 import refresh_workspace
            refresh_workspace(c, translate=True)
    def apply_text_size(self):
        c=self.controller;scale=c.settings.values.get('text_scale',100)/100
        from theme import unscaled_font_size
        c.window.setStyleSheet('');c.window.setProperty('orbit_text_scale31',scale)
        children=c.window.findChildren(QWidget)
        # 부모 글꼴을 바꾸기 전에 모든 자식의 비배율 크기를 먼저 확정합니다.
        bases=[unscaled_font_size(child) for child in children]
        for child,base in zip(children,bases):
            child.setFont(app_font(round(base*scale)))
            child.setProperty('orbit_text_scale31',scale)
            source=child.property('orbit_style_source')
            if source is None:source=child.styleSheet()
            set_ui_style(child,source)
        for notice in c.notices.values():notice.apply_text_scale(scale)
        if c.notices:c.layout_notices()
        self.panel.agents.fit_rows();c.window.history_layout_timer.start(0)
        self.fit_navigation()
        QTimer.singleShot(0,self.fit_navigation)

    def fit_navigation(self):
        """현재 언어와 글꼴의 실제 항목 폭을 확보해 숨은 가로 이동을 없앱니다."""
        if not hasattr(self,'navigation_scroll') or not isValid(self.navigation_scroll):return
        navigation=self.navigation_scroll.widget()
        if navigation is None or not isValid(navigation) or navigation.layout() is None:return
        # A layout hint can retain its old, shorter language width after a style
        # or font change. Measure the actual styled text contents before layout.
        for button in navigation.findChildren(QPushButton):
            from motion_widgets48 import navigation_icon
            from theme import colors
            scale=self.controller.settings.values.get('text_scale',100)/100
            kind=('bookmark' if button is self.bookmarks else 'all' if button is self.all_records
                else 'usage' if button is self.nav_buttons[1] else 'home' if button is self.home_button else 'center' if button is getattr(self.controller,'workspace_button37',None) else 'activity')
            button.setText(button.text().lstrip('★ '))
            set_ui_style(button,'font-size:15px;text-align:'+('right' if get_language()=='ar' else 'left')+';')
            button.setProperty('orbit_navigation_kind48',kind)
            button.setIcon(navigation_icon(kind,colors()['accent']));button.setIconSize(QSize(round(22*scale),round(22*scale)))
            button.ensurePolished()
            option=QStyleOptionButton();button.initStyleOption(option)
            option.rect=QRect(0,0,1000,max(44,button.sizeHint().height()))
            contents=button.style().subElementRect(QStyle.SubElement.SE_PushButtonContents,option,button)
            insets=max(0,option.rect.width()-contents.width())
            icon_width=button.iconSize().width()+8 if not button.icon().isNull() else 0
            button.setMinimumWidth(max(130,button.fontMetrics().horizontalAdvance(button.text())+insets+icon_width+8))
        navigation.layout().invalidate()
        navigation.layout().activate()
        needed=(navigation.minimumSizeHint().width()
                +self.navigation_scroll.verticalScrollBar().sizeHint().width()
                +2*self.navigation_scroll.frameWidth())
        self.navigation_scroll.setFixedWidth(max(172,needed))
    def ingest(self,event):
        c=self.controller
        if not isinstance(event.get('target'),str) or not event['target'].strip():return
        c.features.ingest(event);self.snapshot_cache=c.features.snapshot();self.panel.refresh();self.transition=0.;self.transition_started=time.monotonic();self.timer.start();self.feed_scene()
        if c.settings.values.get('notification_sound',False) and c.workspace_policy.allows(event, count=False):
            # 자산이 없는 환경에서도 운영체제의 짧은 신호음을 사용합니다.
            import winsound
            flags={'settings':winsound.MB_OK,'activity':winsound.MB_ICONASTERISK,'lifecycle':winsound.MB_ICONEXCLAMATION}
            winsound.MessageBeep(flags.get(event.get('kind'),winsound.MB_OK))
    def animate(self):
        self.transition=min(1,(time.monotonic()-self.transition_started)/.9);self.feed_scene()
        if self.transition>=1 and (self.click_started is None or time.monotonic()-self.click_started>=.35):self.click_started=None;self.timer.stop()
    def feed_scene(self,snapshot=None):
        c=self.controller
        if not hasattr(c,'orbit'):return
        from calendar_motion import set_calendar_observatory_scene,set_calendar_motion_options
        set_calendar_motion_options(paused=bool(c.settings.values.get("motion_paused",False)),reduced_motion=bool(c.settings.values.get("reduced_motion",False)),quality=c.settings.values.get("render_quality","balanced"))
        if c.settings.values.get('scene_mode','calendar')=='calendar':set_calendar_observatory_scene(None);return
        snapshot=snapshot or (self.panel.replay_snapshot if self.panel.replaying else self.snapshot_cache);agents=sorted(snapshot.get('agents',[]),key=lambda a:not a.get('pinned'))
        events=snapshot.get('events',[]);last=events[-1] if events else {};target=last.get('target');current=last.get('after') or snapshot.get('executed',{}).get(target) or snapshot.get('selected',{}).get(target) or {}
        self.scene={'model':current.get('model'),'effort':current.get('effort'),'agents':[{'target':a['target'],'status':a.get('status','unknown'),'pinned':a.get('pinned',False)} for a in agents[:24]],
          'usage_fraction':c.orbit.usage_fraction if c.orbit.usage_state=='fresh' else None,'paused':bool(c.settings.values.get('motion_paused',False) or self.panel.replaying),'reduced_motion':bool(c.settings.values.get('reduced_motion',False)),
          'quality':c.settings.values.get('render_quality','balanced'),'pointer':self.pointer,'transition':self.transition,'press':max(0.,1.-(time.monotonic()-self.click_started)/.35) if self.click_started else 0.}
        set_calendar_observatory_scene(self.scene);self.panel.canvas.update();c.orbit.update()
    def open_target(self,target):
        events=self.controller.features.snapshot().get('events',[])
        event=next((e for e in reversed(events) if e.get('target')==target and e.get('kind')!='lifecycle'),None)
        self.controller.show(event.get('id') if event else None)
    def hit(self,x,y):
        from observatory_scene import observatory_positions
        from calendar_motion import calendar_motion_status
        positions=observatory_positions(self.scene,calendar_motion_status().get('scene_elapsed',0.))
        nearest=min(positions,key=lambda p:(p['x']-x)**2+(p['y']-y)**2,default=None)
        if nearest and (nearest['x']-x)**2+(nearest['y']-y)**2<.035**2:self.open_target(nearest['target'])
        else:self.click_started=time.monotonic();self.timer.start();self.feed_scene();self.controller.show()
    def show_bookmarks(self):
        self._set_history_scope('bookmarks')
        self._select_page(0)

    def show_all(self):
        self._set_history_scope('all')
        self._select_page(0)

    def diagnostics(self):
        from calendar_motion import calendar_motion_status
        path,_=QFileDialog.getSaveFileName(self._preference_parent(),tr('진단 ZIP 저장','Save diagnostics ZIP'),'CodexOrbit-diagnostics.zip','ZIP (*.zip)')
        if path:
            try:self.controller.features.write_diagnostics(path,self.controller.last_monitor_status or {},calendar_motion_status())
            except Exception as error:QMessageBox.warning(self._preference_parent(),tr('저장 실패','Save failed'),str(error))
    def check_update(self):
        from update_widgets import show_update
        show_update(self.controller)
    def health(self,value):
        state=value.get('state','');healthy=state=='감시 중';problem=any(x in state for x in ('오류','중단','지연','실패'))
        if self.last_health is None:
            if healthy:self.last_health=True
            elif problem:self.last_health=False
            return
        if (healthy or problem) and healthy!=self.last_health:
            self.last_health=healthy
            c=self.controller;event={'id':'health-'+str(time.time_ns()),'kind':'health','chat_name':tr('Codex 감시 상태','Codex monitor status'),'time':value.get('time'),'reason':tr('감시 연결이 복구되어 새 변경을 계속 알려드립니다.','Monitoring recovered; new changes will be reported.') if healthy else tr('변경을 확인하지 못하고 있습니다. 연결을 다시 확인하는 중입니다.','Changes cannot be observed. Retrying the connection.'),'before':None,'after':None}
            c.enqueue_notice(event)
    def dock(self):
        c=self.controller;orbit=c.orbit
        if not c.settings.values.get('edge_docking') or self.docked:return
        screen=QApplication.screenAt(orbit.pos()) or QApplication.primaryScreen()
        if not screen:return
        rect=screen.availableGeometry()
        if abs(orbit.x()-rect.left())>32 and abs(rect.right()+1-orbit.x()-orbit.width())>32:return
        self.expanded_size=orbit.size();self.expanded_position=orbit.pos();self.docked=True
        orbit.setMinimumSize(32,80);orbit.resize(40,120)
        orbit.move(rect.left() if orbit.x()-rect.left()<32 else rect.right()-39,max(rect.top(),min(orbit.y(),rect.bottom()-119)))
    def expand(self):
        if self.docked:
            orbit=self.controller.orbit;self.docked=False;orbit.resize(self.expanded_size);orbit.move(self.expanded_position);orbit.setMinimumSize(180,250);orbit.restore_position()
