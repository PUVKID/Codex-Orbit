"""한 감독 스레드와 소유 GPU 프로세스에서 최신 날짜별 모션을 공유합니다."""
from __future__ import annotations
import atexit
import logging
import math
import threading
import time
import weakref
from PySide6.QtCore import QCoreApplication, QObject, QThread, Qt, QRectF, Signal, Slot
from PySide6.QtGui import QColor, QImage, QPainter, QPainterPath, QPen
from shiboken6 import isValid
from calendar_art import current_date, design_for_date
from frame_pacing import FrameWaiter, MotionClock, validate_motion_speed
from calendar_gpu_process import ProcessCalendarRenderer, GpuCancelled

FPS = 120
SIZE = 384
RENDER_SIZE = (3840, 2160)
_logger = logging.getLogger(__name__)
_UNCHANGED = object()


class _RenderInitializationCancelled(Exception):
    """실제 작업자 종료 요청이 생성 경계에서 확인됐음을 구분합니다."""


def pending_special_image(design,size=SIZE):
    """Show the actual holiday state, without borrowing another day's artwork."""
    from typography import app_font
    from i18n import get_language
    image=QImage(size,size,QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    painter=QPainter(image);painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(QColor('#91d8b4'));painter.setFont(app_font(max(12,round(size/24))))
    title=design.theme.removeprefix('특집 · ')
    rect=QRectF(size*.08,size*.28,size*.84,size*.3)
    painter.drawText(rect,Qt.AlignmentFlag.AlignCenter|Qt.TextFlag.TextWordWrap,title)
    painter.setPen(QColor('#b4c9bf'));painter.setFont(app_font(max(10,round(size/30))))
    label='Holiday artwork in preparation' if get_language()=='en' else '이 기념일의 새 그림을 제작 중입니다'
    painter.drawText(QRectF(size*.08,size*.60,size*.84,size*.2),Qt.AlignmentFlag.AlignCenter|Qt.TextFlag.TextWordWrap,label)
    painter.end();image.setText('calendar_fallback_state','special_pending')
    return image


def next_frame_deadline(previous, now):
    """정상 슬롯을 유지하고 늦은 프레임은 추가 대기나 누적 추격 없이 이어갑니다."""
    return max(previous+1/FPS,now)


def fallback_image(value,country='KR',city_ref=None):
    """GPU 준비·실패 때만 쓰는 월 주제의 정적 평면 표식입니다. 3D 성공으로 가장하지 않습니다."""
    design=design_for_date(value,country,city_ref); month=value.month
    image=QImage(SIZE,SIZE,QImage.Format.Format_ARGB32_Premultiplied); image.fill(Qt.GlobalColor.transparent)
    painter=QPainter(image); painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.translate(SIZE/2,SIZE/2); painter.scale(3,3)
    painter.setPen(QPen(QColor(design.accent),1.5)); painter.setBrush(QColor(design.accent))
    path=QPainterPath()
    if month in (1,3,6,12):
        count={1:6,3:4,6:5,12:6}[month]
        for index in range(count):
            painter.save(); painter.rotate(360*index/count)
            if month==12:
                painter.drawLine(0,0,0,-34); painter.drawLine(0,-22,-8,-29); painter.drawLine(0,-22,8,-29)
            else:painter.drawEllipse(QRectF(-7,-33,14,27))
            painter.restore()
        painter.drawEllipse(QRectF(-7,-7,14,14))
    elif month==2:
        path.moveTo(0,-35); path.lineTo(26,-8); path.lineTo(17,22); path.lineTo(0,35); path.lineTo(-24,4); path.closeSubpath(); painter.drawPath(path)
    elif month in (4,8):
        path.moveTo(0,-36); path.cubicTo(9,-15,29,-4,23,18); path.cubicTo(17,40,-26,33,-23,10); path.cubicTo(-22,-4,-5,-20,0,-36)
        painter.drawPath(path)
    elif month in (5,10):
        for index in range(3):painter.drawEllipse(QRectF(-22+index*7,-33+index*11,34,24))
        painter.drawLine(0,0,0,35)
    elif month==7:
        painter.drawEllipse(QRectF(-23,-23,46,46)); painter.setBrush(Qt.BrushStyle.NoBrush); painter.rotate(-22); painter.drawEllipse(QRectF(-38,-10,76,20))
    elif month==9:
        painter.drawEllipse(QRectF(-28,12,19,12)); painter.drawEllipse(QRectF(10,3,19,12)); painter.drawLine(-10,17,-10,-28); painter.drawLine(28,8,28,-34); painter.drawLine(-10,-28,28,-34)
    else:
        for index,height in enumerate((33,62,45)):painter.drawRoundedRect(QRectF(-29+index*21,30-height,16,height),3,3)
    painter.end(); return image


class _Worker(QThread):
    """Qt 객체나 UI를 조작하지 않고 복사된 최신 이미지 하나만 전달합니다."""
    frame_ready=Signal()

    def __init__(self,renderer_factory=None):
        self.renderer_factory=renderer_factory or ProcessCalendarRenderer
        self.renderer=None;self.stop_deadline=None;self.cleanup_complete=True;self.gpu_status={}
        super().__init__(); self.condition=threading.Condition(); self.stopping=False; self.visible=False
        self.requested_date=None; self.requested_elapsed=0.; self.requested_at=time.perf_counter()
        self.country='KR'; self.latest_country=None;self.utc_offset=None;self.latest_utc_offset=None
        self.city_ref=None;self.latest_city_ref=None;self.catalog_revision=None
        self.started_at=time.perf_counter()
        self.motion_clock=MotionClock(self.started_at)
        self.latest=None; self.latest_date=None; self.error=''; self.render_count=0; self.renderer_name=''
        self.latest_design_key=None
        self.output_size=SIZE; self.notification_pending=False; self.notification_count=0
        self.first_render_at=None; self.last_render_at=None; self.render_seconds=0.
        self.pacing_backend='준비 중'; self.pacing_warning=''
        self.scene=None; self.options=None; self.scene_version=0; self.rendered_scene_version=-1; self.scene_elapsed=0.
        self.scene_sample_at=self.started_at

    def _render_options(self):
        from observatory_scene import scene_fps
        paused=bool(self.options and self.options['paused']) or bool(self.scene and self.scene['paused'])
        reduced=bool(self.options and self.options['reduced_motion']) or bool(self.scene and self.scene['reduced_motion'])
        fps=scene_fps(self.scene) if self.scene is not None else FPS
        if self.options is not None:fps=min(fps,scene_fps(self.options))
        return paused,reduced,fps

    def configure(self,visible=None,value=None,elapsed=None,output_size=None,motion_speed=None,scene=_UNCHANGED,options=_UNCHANGED,country=None,utc_offset=_UNCHANGED,city_ref=_UNCHANGED,catalog_revision=_UNCHANGED):
        with self.condition:
            if catalog_revision is not _UNCHANGED and catalog_revision!=self.catalog_revision:
                self.catalog_revision=catalog_revision;self.scene_version+=1
            if city_ref is not _UNCHANGED:
                from calendar_city import normalize_calendar_city
                city_ref=normalize_calendar_city(city_ref)
                if city_ref!=self.city_ref:
                    self.city_ref=city_ref;self.scene_version+=1
            if utc_offset is not _UNCHANGED and utc_offset!=self.utc_offset:
                current_date(utc_offset)
                self.utc_offset=utc_offset;self.scene_version+=1
            if country is not None:
                from calendar_specials import normalize_country
                country=normalize_country(country)
                if country!=self.country:
                    self.country=country; self.scene_version+=1
                    if self.city_ref and self.city_ref.get('country_code')!=country:self.city_ref=None
            previous_flags=self._render_options()
            previous_controlled=self.scene is not None or self.options is not None
            if visible is not None:self.visible=visible
            if output_size is not None and output_size!=self.output_size:
                self.output_size=output_size
                if self.scene is not None or self.options is not None:self.scene_version+=1
            if motion_speed is not None:
                self.motion_clock.set_speed(motion_speed,time.perf_counter())
                if self.scene is not None:self.scene_version+=1
            if scene is not _UNCHANGED and scene!=self.scene:
                self.scene=scene; self.scene_version+=1
            if options is not _UNCHANGED and options!=self.options:
                self.options=options; self.scene_version+=1
            controlled=self.scene is not None or self.options is not None
            if controlled!=previous_controlled or self._render_options()[:2]!=previous_flags[:2]:
                now=time.perf_counter()
                if not previous_controlled:self.scene_elapsed=self.motion_clock.sample(now)
                self.scene_sample_at=now
            if elapsed is not None:
                self.requested_date=value; self.requested_elapsed=elapsed; self.requested_at=time.perf_counter()
            self.condition.notify_all()

    def stop(self,deadline=None):
        with self.condition:
            self.stopping=True
            if deadline is not None:
                self.stop_deadline=min(self.stop_deadline,deadline) if self.stop_deadline is not None else deadline
            renderer=self.renderer
            self.condition.notify_all()
        if renderer is not None and hasattr(renderer,'request_stop'):renderer.request_stop(self.stop_deadline)

    def reap(self,deadline):
        """감독 스레드 종료 뒤에도 미회수 자식과 OS 소유 핸들을 계속 보존합니다."""
        renderer=self.renderer
        if renderer is not None and isinstance(renderer,ProcessCalendarRenderer):
            self.cleanup_complete=renderer.close(deadline=deadline)
            self.gpu_status=renderer.status()
        return self.cleanup_complete

    def _check_initialization_cancelled(self):
        with self.condition:
            if self.stopping:raise _RenderInitializationCancelled()

    def run(self):
        renderer=None
        waiter=None
        next_frame_at=0.
        try:
            waiter=FrameWaiter(); self.pacing_backend=waiter.backend; self.pacing_warning=waiter.warning
            if waiter.warning:_logger.warning(waiter.warning)
            while True:
                with self.condition:
                    # 요청 수·재생 배율과 무관하게 240Hz 목표의 다음 시각까지 유휴 대기합니다.
                    while not self.stopping:
                        paused,reduced,_=self._render_options()
                        static_done=((paused or reduced) and self.rendered_scene_version==self.scene_version
                                     and self.latest_date==(self.requested_date or (current_date() if self.utc_offset is None else current_date(self.utc_offset)))
                                     and self.latest_country==self.country and self.latest_utc_offset==self.utc_offset
                                     and self.latest_city_ref==self.city_ref)
                        if self.visible and not static_done:break
                        # 정적 달력도 날짜가 바뀌면 한 프레임만 갱신하며 보이지 않으면 쉬어 둡니다.
                        self.condition.wait(1.0 if self.visible else None)
                    if self.stopping:break
                    remaining=next_frame_at-time.perf_counter()
                if remaining>0:
                    waiter.wait(remaining,self.condition)
                    continue
                with self.condition:
                    if self.stopping:break
                    if not self.visible:continue
                    value=self.requested_date or (current_date() if self.utc_offset is None else current_date(self.utc_offset))
                    country=self.country
                    city_ref=dict(self.city_ref) if self.city_ref else None
                    utc_offset=self.utc_offset
                    # 각 호출자의 서로 다른 타이머 원점 대신 서비스의 한 시계를 공유합니다.
                    elapsed=self.motion_clock.sample(time.perf_counter())
                    output_size=self.output_size
                    scene=self.scene; scene_version=self.scene_version
                    paused,reduced,fps=self._render_options()
                    sample_at=time.perf_counter()
                    if scene is not None or self.options is not None:
                        if reduced:elapsed=0.
                        elif paused:elapsed=self.scene_elapsed
                        else:elapsed=self.scene_elapsed+(sample_at-self.scene_sample_at)*self.motion_clock.speed
                start=time.perf_counter()
                from regional_calendar46 import get_mode
                from design_sync47 import enabled as external_designs_enabled
                design=design_for_date(value,country,city_ref) if scene is None and (get_mode()!='monthly' or external_designs_enabled()) else None
                if design is not None and design.artwork_state=='pending':
                    # Keep the supervisor alive so a date/region change recovers.
                    with self.condition:
                        self.latest=None;self.latest_date=None
                        self.condition.wait(1.0)
                    continue
                if design is not None and design.artwork_state=='cloud':
                    from design_sync47 import remote_frame
                    image=remote_frame(design,elapsed,country)
                    with self.condition:
                        self.render_count+=1;image.setText('calendar_frame_id',str(self.render_count))
                        self.latest=image;self.latest_date=value;self.latest_country=country;self.latest_utc_offset=utc_offset;self.latest_city_ref=city_ref
                        self.latest_design_key=design.key;self.rendered_scene_version=scene_version;self.scene_elapsed=elapsed;self.scene_sample_at=sample_at
                        notify=not self.notification_pending and self.visible
                        if notify:self.notification_pending=True
                        next_frame_at=time.perf_counter()+1/min(fps,24)
                    if notify:self.frame_ready.emit()
                    continue
                if renderer is None:
                    with self.condition:
                        if self.stopping:break
                    renderer=self.renderer_factory(RENDER_SIZE,check_cancelled=self._check_initialization_cancelled)
                    with self.condition:
                        self.renderer=renderer
                        stopped=self.stopping;stop_deadline=self.stop_deadline
                    if stopped:
                        if hasattr(renderer,'request_stop'):renderer.request_stop(stop_deadline)
                        break
                    self.renderer_name=renderer.ctx.info.get('GL_RENDERER','확인 불가')
                if hasattr(renderer,'set_output_size'):renderer.set_output_size(output_size)
                with self.condition:
                    if self.stopping:break
                if scene is None:
                    image=(renderer.render(value,elapsed,country=country,city_ref=city_ref) if city_ref is not None
                           else renderer.render(value,elapsed,country=country))
                else:image=renderer.render_observatory(scene,elapsed)
                finished=time.perf_counter()
                self.renderer_name=renderer.ctx.info.get('GL_RENDERER','확인 불가')
                if isinstance(renderer,ProcessCalendarRenderer):self.gpu_status=renderer.status()
                with self.condition:
                    self.render_count+=1; image.setText('calendar_frame_id',str(self.render_count))
                    self.latest=image; self.latest_date=value; self.latest_country=country;self.latest_utc_offset=utc_offset;self.latest_city_ref=city_ref
                    self.latest_design_key=design.key if design is not None else None
                    self.rendered_scene_version=scene_version; self.scene_elapsed=elapsed; self.scene_sample_at=sample_at
                    if self.first_render_at is None:self.first_render_at=finished
                    self.last_render_at=finished; self.render_seconds+=finished-start
                    next_frame_at=(next_frame_deadline(next_frame_at if next_frame_at else start,finished)
                                   if scene is None and fps==FPS else max((next_frame_at if next_frame_at else start)+1/fps,finished))
                    notify=not self.notification_pending and self.visible
                    if notify:self.notification_pending=True; self.notification_count+=1
                    self.condition.notify_all()
                if notify:self.frame_ready.emit()
        except Exception as error:
            # 정상 중단 표식만 실제 stop 상태와 함께 처리하며 GPU 오류는 그대로 보고합니다.
            with self.condition:cancelled=self.stopping and isinstance(error,(_RenderInitializationCancelled,GpuCancelled))
            if cancelled:return
            with self.condition:
                self.error=f'날짜별 3D 표시 실패: {type(error).__name__}: {error}'
                self.condition.notify_all()
            _logger.exception('날짜별 3D 렌더가 중단되어 정적 월 표식을 표시합니다.')
        finally:
            if renderer is not None:
                try:
                    if isinstance(renderer,ProcessCalendarRenderer):
                        self.cleanup_complete=renderer.close(deadline=self.stop_deadline)
                        self.gpu_status=renderer.status()
                    else:renderer.close()
                except Exception as error:
                    self.cleanup_complete=False
                    with self.condition:self.error=self.error or f'날짜별 GPU 자원 정리 실패: {type(error).__name__}: {error}'
                    _logger.exception('날짜별 GPU 자원 정리 실패')
            if waiter is not None:
                try:waiter.close()
                except Exception as error:
                    with self.condition:self.error=self.error or f'프레임 대기 핸들 정리 실패: {type(error).__name__}: {error}'
                    _logger.exception('프레임 대기 핸들 정리 실패')


class CalendarMotion(QObject):
    def __init__(self,renderer_factory=None):
        super().__init__(QCoreApplication.instance())
        self.worker=_Worker(renderer_factory=renderer_factory); self.owners={}; self.sizes={}; self.presented={}
        self.presentation_count=0; self.dispatch_count=0
        self.fallback=None; self.fallback_date=None; self.closed=False
        self.worker.frame_ready.connect(self._dispatch_frame,Qt.ConnectionType.QueuedConnection)
        self.worker.start()

    @Slot()
    def _dispatch_frame(self):
        if self.closed:return
        with self.worker.condition:self.worker.notification_pending=False
        self.dispatch_count+=1
        for reference in list(self.owners.values()):
            owner=reference()
            if owner is None or (isinstance(owner,QObject) and not isValid(owner)):continue
            callback=getattr(owner,'calendar_frame_ready',None)
            if callable(callback):callback()

    def _configure_size(self):
        self.worker.configure(output_size=max((self.sizes.get(key,SIZE) for key in self.owners),default=SIZE))

    def visible(self,owner,visible):
        if self.closed:raise RuntimeError('날짜별 모션 서비스가 닫혔습니다.')
        key=id(owner)
        if visible:
            def gone(_):
                self.owners.pop(key,None); self.sizes.pop(key,None); self.presented.pop(key,None)
                self.worker.configure(visible=bool(self.owners)); self._configure_size()
            self.owners[key]=weakref.ref(owner,gone)
        else:
            self.owners.pop(key,None); self.sizes.pop(key,None); self.presented.pop(key,None)
        self.worker.configure(visible=bool(self.owners))
        self._configure_size()

    def frame(self,elapsed=0.0,value=None):
        if self.closed:raise RuntimeError('날짜별 모션 서비스가 닫혔습니다.')
        if type(elapsed) not in (int,float):raise ValueError('재생 시각은 유한한 숫자여야 합니다.')
        try:valid=math.isfinite(elapsed)
        except OverflowError:valid=False
        if not valid:raise ValueError('재생 시각은 유한한 숫자여야 합니다.')
        with self.worker.condition:
            country=self.worker.country;utc_offset=self.worker.utc_offset
            city_ref=dict(self.worker.city_ref) if self.worker.city_ref else None
            catalog_revision=self.worker.catalog_revision
        actual=(current_date() if utc_offset is None else current_date(utc_offset)) if value is None else value
        design=design_for_date(actual,country,city_ref)
        self.worker.configure(value=value,elapsed=elapsed)
        if design.artwork_state=='pending':return pending_special_image(design)
        if design.artwork_state in ('cloud','cloud3d'):
            from design_sync47 import remote_frame
            with self.worker.condition:
                if self.worker.latest is not None and self.worker.latest_design_key==design.key:return QImage(self.worker.latest)
                paused,reduced,_=self.worker._render_options()
                cloud_elapsed=0. if reduced else self.worker.scene_elapsed if paused else self.worker.motion_clock.sample(time.perf_counter())
            return remote_frame(design,cloud_elapsed,country)
        with self.worker.condition:
            image=self.worker.latest if self.worker.latest_date==actual and self.worker.latest_country==country and self.worker.latest_utc_offset==utc_offset and self.worker.latest_city_ref==city_ref else None
            failed=bool(self.worker.error)
        if image is not None:return QImage(image)
        from calendar_city import city_key
        identity=(actual,country,city_key(city_ref),catalog_revision)
        if self.fallback_date!=identity:
            self.fallback=(fallback_image(actual,country,city_ref) if city_ref is not None else fallback_image(actual,country))
            self.fallback_date=identity
        image=QImage(self.fallback)
        # 정적 월 그림과 실제 준비·실패 상태를 구분하며 원래 그림은 유지합니다.
        from i18n import get_language
        from typography import app_font
        from PySide6.QtGui import QGuiApplication
        english=get_language()=='en'
        label=('3D unavailable' if english else '3D 표시 오류') if failed else ('Preparing 3D' if english else '3D 준비 중')
        painter=QPainter(image);painter.setFont(app_font(13))
        palette=QGuiApplication.palette()
        painter.setPen(Qt.PenStyle.NoPen);painter.setBrush(palette.window())
        rect=QRectF(10,SIZE-31,SIZE-20,23)
        painter.drawRoundedRect(rect,5,5);painter.setPen(palette.windowText().color())
        painter.drawText(rect,Qt.AlignmentFlag.AlignCenter,label);painter.end()
        image.setText('calendar_fallback_state','error' if failed else 'preparing')
        image.setText('calendar_fallback_label',label)
        return image

    def close(self,timeout_ms=2000):
        deadline=time.monotonic()+max(0,timeout_ms)/1000
        self.closed=True; self.owners.clear(); self.sizes.clear(); self.presented.clear(); self.worker.stop(deadline)
        finished=self.worker.wait(max(0,int((deadline-time.monotonic())*1000)))
        if finished:finished=self.worker.reap(deadline)
        if finished:
            with self.worker.condition:self.worker.latest=None
            self.fallback=None
            self.deleteLater()
        return finished


_service=None
_retiring=None
_quit_connected=False


def _main_thread():
    app=QCoreApplication.instance()
    if app is None or QThread.currentThread()!=app.thread():raise RuntimeError('날짜별 모션 API는 Qt 메인 스레드에서 호출해야 합니다.')


def _get_service():
    global _service,_retiring,_quit_connected
    _main_thread()
    if not _quit_connected:
        QCoreApplication.instance().aboutToQuit.connect(close_calendar_motion)
        _quit_connected=True
    if _retiring is not None:
        if _retiring.worker.isRunning():raise RuntimeError('이전 GPU 작업 스레드가 종료 중입니다.')
        if not _retiring.close(timeout_ms=0):raise RuntimeError('이전 GPU 작업 스레드의 종료 확인에 실패했습니다.')
        _retiring=None
    if _service is None:
        _service=CalendarMotion()
    return _service


def get_calendar_frame(elapsed=0.0,date=None):
    return _get_service().frame(elapsed,date)


def prepare_calendar_motion(timeout_seconds=5.0):
    """창 표시 전에 같은 작업자의 첫 실제 프레임을 최대 5초 준비합니다."""
    if type(timeout_seconds) not in (int,float) or not 0 < timeout_seconds <= 5:
        raise ValueError('3D 준비 제한은 0초 초과 5초 이하여야 합니다.')
    service=_get_service();worker=service.worker;value=get_calendar_date()
    deadline=time.monotonic()+timeout_seconds
    with worker.condition:
        previous_date=worker.requested_date
        worker.requested_date=value;worker.visible=True;worker.condition.notify_all()
        try:
            while worker.latest_date!=value and not worker.error and not worker.stopping:
                remaining=deadline-time.monotonic()
                if remaining<=0:break
                worker.condition.wait(remaining)
            ready=worker.latest_date==value and worker.latest is not None and not worker.error
            error=worker.error
            result={'ready':ready,'error':error,'renderer':worker.renderer_name,
                    'render_count':worker.render_count,'date':str(worker.latest_date),
                    'state':'error' if error else 'ready' if ready else 'preparing'}
        finally:
            worker.requested_date=previous_date
            worker.visible=bool(service.owners);worker.condition.notify_all()
    if not ready and not error:_logger.info('날짜별 3D를 백그라운드에서 준비 중입니다.')
    return result


def set_calendar_motion_visible(owner,visible):
    if type(visible) is not bool:raise TypeError('표시 상태는 bool이어야 합니다.')
    _get_service().visible(owner,visible)


def set_calendar_motion_speed(value: float):
    """현재 위상을 유지하고 이후 모션의 배율만 바꿉니다. 실제 시계와 날짜는 바꾸지 않습니다."""
    speed=validate_motion_speed(value)
    _get_service().worker.configure(motion_speed=speed)


def set_calendar_country(country='KR'):
    """같은 날짜의 국가 변경도 정지 여부와 관계없이 새 프레임으로 갱신합니다."""
    from calendar_specials import normalize_country
    country=normalize_country(country)
    _get_service().worker.configure(country=country)


def set_calendar_city_ref(city_ref=None,catalog_revision=_UNCHANGED):
    """검증된 도시 식별 문맥을 복사하고 정지 중에도 한 프레임을 갱신합니다."""
    from calendar_city import normalize_calendar_city
    _get_service().worker.configure(city_ref=normalize_calendar_city(city_ref),catalog_revision=catalog_revision)


def refresh_calendar_city_catalog(revision):
    """검증된 새 자료가 적용되면 같은 도시·날짜도 한 번 다시 렌더합니다."""
    worker=_get_service().worker
    with worker.condition:worker.latest=None
    worker.configure(catalog_revision=revision)


def get_calendar_city_ref():
    if _service is None:return None
    with _service.worker.condition:
        value=_service.worker.city_ref
        return dict(value) if value is not None else None


def set_calendar_utc_offset(offset_seconds=None):
    """검증된 도시 시차만 반영하며 None은 기존 한국 시간 기준으로 돌아갑니다."""
    current_date(offset_seconds)
    _get_service().worker.configure(utc_offset=offset_seconds)


def get_calendar_utc_offset():
    if _service is None:return None
    with _service.worker.condition:return _service.worker.utc_offset


def get_calendar_date():
    offset=get_calendar_utc_offset()
    return current_date() if offset is None else current_date(offset)


def set_calendar_observatory_scene(scene):
    """메인 스레드가 전달한 최신 독립 스냅샷 하나만 기존 GPU 작업자에 공유합니다."""
    from observatory_scene import normalize_scene
    _main_thread()
    snapshot=None if scene is None else normalize_scene(scene)
    _get_service().worker.configure(scene=snapshot)


def set_calendar_motion_options(paused=False,reduced_motion=False,quality='balanced'):
    """달력과 관측소에 공통 자원 옵션을 적용하며 paused=None은 기존 기본값을 복원합니다."""
    _main_thread()
    from PySide6.QtWidgets import QApplication
    application=QApplication.instance()
    if application:
        application.setProperty('orbit_motion_static491',bool(paused or reduced_motion))
    if paused is None:
        options=None
    else:
        from observatory_scene import normalize_scene
        value=normalize_scene({'paused':paused,'reduced_motion':reduced_motion,'quality':quality})
        options={key:value[key] for key in ('paused','reduced_motion','quality')}
    _get_service().worker.configure(options=options)


def set_calendar_motion_size(owner,size):
    """현재 보이는 각 소유자의 실제 픽셀 요구 중 최대 크기만 전달합니다."""
    if type(size) is not int or not 32<=size<=2160:raise ValueError('전달 크기는32~2160 정수여야 합니다.')
    service=_get_service()
    if id(owner) in service.owners:
        service.sizes[id(owner)]=size; service._configure_size()


def record_calendar_presentation(owner,image):
    """Qt 그리기 경로가 실제로 소비한 서로 다른 프레임만 셉니다."""
    _main_thread()
    if _service is None or id(owner) not in _service.owners:return
    serial=image.text('calendar_frame_id')
    if serial and _service.presented.get(id(owner))!=serial:
        _service.presented[id(owner)]=serial; _service.presentation_count+=1


def get_calendar_error():
    """제품은 이 문자열을 상태나 툴팁에 표시해 대체 표식과 실제 3D를 구분할 수 있습니다."""
    if _retiring is not None:return 'GPU 작업 스레드 종료를 기다리는 중입니다.'
    if _service is None:return ''
    with _service.worker.condition:return _service.worker.error


def calendar_motion_status():
    if _service is None:return {'running':False,'owners':0,'images':0,'motion_speed':1.0,'error':get_calendar_error()}
    with _service.worker.condition:
        scene=_service.worker.scene
        paused,reduced,fps=_service.worker._render_options()
        gpu_status=dict(_service.worker.gpu_status)
        if isinstance(_service.worker.renderer,ProcessCalendarRenderer):
            gpu_status.update(_service.worker.renderer.progress_status())
        return {'running':_service.worker.isRunning(),'owners':len(_service.owners),
                'state':'error' if _service.worker.error else 'ready' if _service.worker.latest is not None else 'preparing',
                'images':int(_service.worker.latest is not None)+int(_service.fallback is not None),
                'render_count':_service.worker.render_count,'date':str(_service.worker.latest_date),
                'country':_service.worker.country,'rendered_country':_service.worker.latest_country,
                'city_ref':dict(_service.worker.city_ref) if _service.worker.city_ref else None,
                'rendered_city_ref':dict(_service.worker.latest_city_ref) if _service.worker.latest_city_ref else None,
                'utc_offset_seconds':_service.worker.utc_offset,'rendered_utc_offset_seconds':_service.worker.latest_utc_offset,
                'motion_speed':_service.worker.motion_clock.speed,
                'target_fps':fps,'source_dimensions':list(RENDER_SIZE),
                'paused':paused,'reduced_motion':reduced,
                'mode':'calendar' if scene is None else 'observatory',
                'scene_elapsed':_service.worker.scene_elapsed,'scene_version':_service.worker.scene_version,
                'rendered_scene_version':_service.worker.rendered_scene_version,
                'delivery_dimensions':list(_service.worker.latest.size().toTuple()) if _service.worker.latest is not None else None,
                'requested_delivery_size':_service.worker.output_size,
                'notification_count':_service.worker.notification_count,'dispatch_count':_service.dispatch_count,
                'presentation_count':_service.presentation_count,
                'render_seconds':_service.worker.render_seconds,
                'pacing_clock':'perf_counter','pacing_backend':_service.worker.pacing_backend,
                'pacing_warning':_service.worker.pacing_warning,
                'first_render_at':_service.worker.first_render_at,'last_render_at':_service.worker.last_render_at,
                'renderer':_service.worker.renderer_name,'gpu_process':gpu_status,'error':_service.worker.error}


def close_calendar_motion():
    global _service,_retiring
    deadline=time.monotonic()+2.
    value=_service if _service is not None else _retiring
    if value is not None:
        _service=None
        # 미완료 작업자의 참조는 다음 종료 호출까지 보존합니다.
        _retiring=value
        remaining=max(0,int((deadline-time.monotonic())*1000))
        if value.close(timeout_ms=remaining):
            _retiring=None
        else:
            _logger.error('GPU 스레드가 2초 이내 종료되지 않아 참조를 보존합니다. 새 컨텍스트는 시작하지 않습니다.')


atexit.register(close_calendar_motion)
