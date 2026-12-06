import sys,json,hashlib,tempfile,zipfile,io
from pathlib import Path
from datetime import date
import unittest
import time
from contextlib import contextmanager
@contextmanager
def raises(kind):
    try:yield
    except kind:return
    raise AssertionError('Expected '+kind.__name__)
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from design_sync47 import DesignSync,verify_package,install,remote_design,remote_frame
from regional_calendar46 import set_mode

def package():
    """Small synthetic channel pack; no private production work directory required."""
    from PIL import Image
    frames=[Image.new('RGB',(32,32),(n*10,30,80)) for n in range(24)]
    motion=io.BytesIO()
    frames[0].save(motion,format='GIF',save_all=True,append_images=frames[1:],duration=100,loop=0)
    def row(key,name):
        return {'name':name,'theme':'동기화 예제','render_key':key,'gif':'example.gif'}
    metadata={'schema_version':1,'month':'2026-12',
              'dates':{'2026-12-02':row('example_subject','예제 그림')},
              'specials':{'2026-12-25':row('special_christmas','크리스마스 - 예제'),
                          '2026-12-31':row('special_year_end','연말 - 예제')}}
    for day,kind in [('2026-12-25','christmas'),('2026-12-31','year_end')]:
        metadata['specials'][day].update(event_kind=kind,eligible_countries=['KR','US'])
    output=io.BytesIO()
    with zipfile.ZipFile(output,'w') as archive:
        archive.writestr('calendar.json',json.dumps(metadata,ensure_ascii=False))
        archive.writestr('example.gif',motion.getvalue())
    return output.getvalue()

def test_atomic_package_update_offline_and_restart():
    raw=package();digest=hashlib.sha256(raw).hexdigest()
    manifest={'schema_version':1,'revision':47,'months':{'2026-12':{'file_id':'pack_abcdefghijk','sha256':digest,'bytes':len(raw)}}}
    responses={'manifest_abcdefghijk':json.dumps(manifest).encode(),'pack_abcdefghijk':raw}
    with tempfile.TemporaryDirectory(prefix='orbit47-sync-') as directory:
        service=DesignSync(directory,{'manifest_file_id':'manifest_abcdefghijk'},download=lambda key,limit:responses[key])
        assert service.refresh('2026-12')['state']=='updated'
        assert service.refresh('2026-12')['state']=='current'
        install(service);set_mode('auto')
        try:
            ordinary=remote_design(date(2026,12,2),'KR');assert ordinary.artwork_state=='cloud'
            assert not remote_frame(ordinary,1,'KR').isNull()
            assert remote_design(date(2034,1,1),'KR') is None
            assert remote_design(date(2026,12,25),'KR').object_id=='special_christmas'
            assert remote_design(date(2026,12,31),'KR').object_id=='special_year_end'
            # A corrupted replacement cannot displace the verified cache.
            manifest['months']['2026-12']['sha256']='0'*64
            responses['manifest_abcdefghijk']=json.dumps(manifest).encode()
            with raises(ValueError):service.refresh('2026-12')
            assert service.packages['2026-12'][2]==digest
            responses.clear()
            with raises(KeyError):service.refresh('2026-12')
            restored=DesignSync(directory,{});assert restored.packages['2026-12'][2]==digest
            assert not remote_frame(ordinary,2,'KR').isNull()
        finally:install(None);set_mode('monthly');service.close()

def test_zip_traversal_is_rejected():
    buffer=io.BytesIO()
    with zipfile.ZipFile(buffer,'w') as archive:archive.writestr('../outside.gif',b'not a picture')
    with raises(ValueError):verify_package(buffer.getvalue(),'2026-12')

def test_downloaded_animation_preserves_authored_frame_delays():
    from PIL import Image
    from design_sync47 import decoded_frames,timed_frame
    pictures=[Image.new('RGB',(32,32),(n*10,30,80)) for n in range(24)]
    delays=[100,300]+[100]*22
    gif=io.BytesIO()
    pictures[0].save(gif,format='GIF',save_all=True,append_images=pictures[1:],duration=delays,loop=0)
    with tempfile.TemporaryDirectory(prefix='orbit47-timing-') as directory:
        path=Path(directory)/'timing.zip'
        with zipfile.ZipFile(path,'w') as archive:archive.writestr('motion.gif',gif.getvalue())
        animation=decoded_frames(str(path),'motion.gif','timing-test')
        assert animation[2]==2600
        for elapsed,expected in [(0,0),(.099,0),(.1,1),(.399,1),(.4,2),(2.599,23),(2.6,0),(2.7,1)]:
            assert timed_frame(animation,elapsed).pixelColor(0,0).red()==expected*10,(elapsed,expected)
    decoded_frames.cache_clear()

def test_downloaded_motion_replays_without_a_gpu_and_pauses():
    from PySide6.QtWidgets import QApplication
    from PySide6.QtCore import QObject
    from calendar_motion import CalendarMotion
    app=QApplication.instance() or QApplication([])
    raw=package();digest=hashlib.sha256(raw).hexdigest()
    manifest={'schema_version':1,'revision':47,'months':{'2026-12':{'file_id':'pack_abcdefghijk','sha256':digest,'bytes':len(raw)}}}
    with tempfile.TemporaryDirectory(prefix='orbit47-motion-') as directory:
        service=DesignSync(directory,{'manifest_file_id':'manifest_abcdefghijk'},download=lambda key,limit:json.dumps(manifest).encode() if key.startswith('manifest') else raw)
        service.refresh('2026-12');install(service);set_mode('auto')
        def no_gpu(*args,**kwargs):raise AssertionError('Downloaded GIF must not initialize another GPU')
        motion=CalendarMotion(renderer_factory=no_gpu);owner=QObject()
        try:
            motion.frame(value=date(2026,12,2));motion.visible(owner,True)
            deadline=time.monotonic()+1
            while time.monotonic()<deadline:app.processEvents();time.sleep(.01)
            assert motion.worker.render_count>=5,motion.worker.error
            assert not motion.worker.error and motion.worker.renderer is None
            motion.worker.configure(options={'paused':True,'reduced_motion':False,'quality':'balanced'})
            deadline=time.monotonic()+.15
            while time.monotonic()<deadline:app.processEvents();time.sleep(.01)
            count=motion.worker.render_count;time.sleep(.1);app.processEvents()
            assert motion.worker.render_count==count
        finally:
            assert motion.close(5000);install(None);set_mode('monthly');service.close()

def test_country_and_city_channels_do_not_leak_to_another_country():
    def variant(label):
        out=io.BytesIO()
        with zipfile.ZipFile(io.BytesIO(package())) as source,zipfile.ZipFile(out,'w') as target:
            meta=json.loads(source.read('calendar.json'));meta['dates']['2026-12-02']['name']=label
            for name in source.namelist():target.writestr(name,json.dumps(meta,ensure_ascii=False).encode() if name=='calendar.json' else source.read(name))
        return out.getvalue()
    base=package();local=variant('국가 경로 검사');urban=variant('도시 경로 검사')
    def entry(key,raw):return {'file_id':key,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
    master={'schema_version':1,'revision':47,'countries':{'KR':'country_abcdefghijk'},'months':{'2026-12':entry('base_abcdefghijk',base)}}
    country={'schema_version':1,'revision':47,'country_code':'KR','cities':{'g1835553':'city_abcdefghijk'},'months':{'2026-12':entry('local_abcdefghijk',local)}}
    city={'schema_version':1,'revision':47,'country_code':'KR','city_id':'g1835553','months':{'2026-12':entry('urban_abcdefghijk',urban)}}
    responses={'manifest_abcdefghijk':json.dumps(master).encode(),'country_abcdefghijk':json.dumps(country).encode(),'city_abcdefghijk':json.dumps(city).encode(),'base_abcdefghijk':base,'local_abcdefghijk':local,'urban_abcdefghijk':urban}
    ref={'country_code':'KR','confidence':'selected','geonames_id':1835553,'provenance':'synthetic test'}
    with tempfile.TemporaryDirectory(prefix='orbit47-region-') as directory:
        service=DesignSync(directory,{'manifest_file_id':'manifest_abcdefghijk'},download=lambda key,limit:responses[key]);service.wanted_city='g1835553'
        service.refresh('2026-12');install(service);set_mode('auto')
        try:
            assert remote_design(date(2026,12,2),'KR',ref).title=='도시 경로 검사'
            assert remote_design(date(2026,12,2),'KR').title=='국가 경로 검사'
            assert remote_design(date(2026,12,2),'US').title not in ('국가 경로 검사','도시 경로 검사')
        finally:install(None);set_mode('monthly');service.close()

def test_city_identity_and_active_date_scope():
    from regional_calendar46 import same_city
    from design_sync47 import valid_month
    selected={'country_code':'KR','confidence':'selected','geonames_id':1835553,'provenance':'manual'}
    estimated={**selected,'confidence':'estimated','provenance':'network'}
    assert same_city(selected,estimated)
    assert not same_city(selected,{**estimated,'geonames_id':1835848})
    assert not same_city(selected,{**estimated,'country_code':'US'})
    assert not same_city(None,selected)
    assert valid_month('2026-12') and valid_month('2099-12')
    assert not valid_month('2026-11') and not valid_month('2100-01')
    assert not valid_month('2026-2') and not valid_month(None)
    with tempfile.TemporaryDirectory(prefix='orbit47-wake-') as directory:
        service=DesignSync(directory,{})
        service.request_region('2034-08','KR','g1835553')
        assert service.wake_event.is_set()
        service.wake_event.clear()
        service.request_region('2034-08','KR','g1835553')
        assert not service.wake_event.is_set()
        service.request_region('2034-08','US',None)
        assert service.wake_event.is_set()
        service.wake_event.clear();service.close()
        assert service.wake_event.is_set() and service.stop_event.is_set()

if __name__=='__main__':
    suite=unittest.TestSuite(unittest.FunctionTestCase(f) for f in [test_atomic_package_update_offline_and_restart,test_zip_traversal_is_rejected,test_downloaded_animation_preserves_authored_frame_delays,test_downloaded_motion_replays_without_a_gpu_and_pauses,test_country_and_city_channels_do_not_leak_to_another_country,test_city_identity_and_active_date_scope])
    result=unittest.TextTestRunner(verbosity=2).run(suite);sys.exit(not result.wasSuccessful())
