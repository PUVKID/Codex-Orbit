"""Public Drive artwork packages. Network failures retain the last verified pack."""
from pathlib import Path,PurePosixPath
from datetime import date
from functools import lru_cache
from bisect import bisect_right
import hashlib,io,json,re,sys,threading,time,urllib.request,urllib.parse,zipfile,os
from PySide6.QtCore import QObject,Signal
from PySide6.QtGui import QImage

MAX_PACK=64*1024*1024
_active=None

def valid_month(month):
    return isinstance(month,str) and bool(re.fullmatch(r'20[2-9][0-9]-(0[1-9]|1[0-2])',month)) and '2026-12'<=month<='2099-12'

def drive_url(identity):
    if not isinstance(identity,str) or not re.fullmatch(r'[A-Za-z0-9_-]{10,140}',identity):raise ValueError('배포 파일 ID 오류')
    return 'https://drive.google.com/uc?export=download&id='+identity

class _GoogleRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        p=urllib.parse.urlsplit(newurl)
        if p.scheme!='https' or p.hostname not in ('drive.google.com','drive.usercontent.google.com','usercontent.google.com') or p.username or p.password:raise ValueError('허용되지 않은 디자인 다운로드 이동')
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def fetch(identity,limit):
    from app_version import VERSION
    request=urllib.request.Request(drive_url(identity),headers={
        'User-Agent':'CodexOrbit-DesignSync/'+VERSION,
        'Cache-Control':'no-cache, no-store','Pragma':'no-cache'})
    with urllib.request.build_opener(_GoogleRedirect()).open(request,timeout=15) as response:
        chunks=[];size=0
        while True:
            block=response.read(min(65536,limit-size+1))
            if not block:break
            size+=len(block)
            if size>limit:raise ValueError('디자인 다운로드 크기 초과')
            chunks.append(block)
    return b''.join(chunks)

def verify_package(raw,month):
    from PIL import Image
    if not valid_month(month):raise ValueError('디자인 연월 오류')
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        names=archive.namelist()
        if (len(names)>200 or len(set(names))!=len(names) or sum(x.file_size for x in archive.infolist())>128*1024*1024
                or any(x.compress_type not in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED) or x.flag_bits&1 for x in archive.infolist())):
            raise ValueError('디자인 압축 크기·항목 오류')
        for name in names:
            p=PurePosixPath(name)
            if p.is_absolute() or len(p.parts)!=1 or '\\' in name or '..' in p.parts or not (name=='calendar.json' or re.fullmatch(r'[A-Za-z0-9_-]+\.(gif|npz)',name)):raise ValueError('디자인 파일 경로 오류')
        metadata=json.loads(archive.read('calendar.json'))
        if metadata.get('schema_version')!=1 or metadata.get('month')!=month:raise ValueError('디자인 달력 형식 오류')
        rows=list(metadata['dates'].values())+list(metadata.get('specials',{}).values())
        files=set()
        for key,row in [*metadata['dates'].items(),*metadata.get('specials',{}).items()]:
            day=date.fromisoformat(key)
            if day.isoformat()[:7]!=month:raise ValueError('다른 달의 디자인 포함')
            for field in ('name','theme','render_key'):
                value=row.get(field)
                if not isinstance(value,str) or not 1<=len(value)<=200 or any(ord(c)<32 for c in value):raise ValueError('디자인 이름 형식 오류')
            if 'name_localizations' in row:
                from design_names48 import validate_localizations
                validate_localizations(row['name_localizations'])
            gif=row['gif']
            if gif not in names or not gif.endswith('.gif'):raise ValueError('디자인 모션 누락')
            files.add(gif)
            if 'model' in row:
                from remote_assets48 import validate_model_descriptor,validate_model_bytes
                model=validate_model_descriptor(row['model'])
                if model['file'] not in names:raise ValueError('디자인 원격 모형 누락')
                entry=archive.getinfo(model['file'])
                if entry.file_size!=model['bytes']:raise ValueError('디자인 원격 모형 크기 오류')
                validate_model_bytes(archive.read(model['file']),model,row['render_key'])
                files.add(model['file'])
            with Image.open(io.BytesIO(archive.read(gif))) as image:
                if image.n_frames!=24 or not 32<=image.width<=1024 or not 32<=image.height<=1024:raise ValueError('디자인 회전 프레임 오류')
                for n in range(24):image.seek(n);image.load()
        if set(names)!={'calendar.json',*files}:raise ValueError('사용하지 않는 배포 파일 포함')
        return metadata

def validate_manifest(value):
    if value.get('schema_version')!=1 or type(value.get('revision')) is not int or value['revision']<1:raise ValueError('디자인 배포 목록 형식 오류')
    packs=value.get('months')
    if not isinstance(packs,dict) or len(packs)>877:raise ValueError('디자인 배포 월 수 오류')
    for month,row in packs.items():
        drive_url(row['file_id'])
        if not valid_month(month) or not re.fullmatch('[a-f0-9]{64}',row['sha256']) or type(row['bytes']) is not int or not 1<=row['bytes']<=MAX_PACK:raise ValueError('디자인 배포 항목 오류')
    for country,identity in value.get('countries',{}).items():
        if not re.fullmatch('[A-Z]{2}',country):raise ValueError('국가별 배포 목록 오류')
        drive_url(identity)
    for city,identity in value.get('cities',{}).items():
        if not re.fullmatch(r'(?:g[1-9][0-9]*|Q[1-9][0-9]*)',city):raise ValueError('도시별 배포 목록 오류')
        drive_url(identity)
    return value

def region_city(city):
    if not city:return None
    from calendar_city import normalize_calendar_city
    city=normalize_calendar_city(city)
    return 'g'+str(city['geonames_id']) if city.get('geonames_id') else city.get('wikidata_qid')

class DesignSync(QObject):
    changed=Signal()
    status=Signal(dict)
    def __init__(self,directory,config,download=fetch,parent=None):
        super().__init__(parent)
        self.root=Path(directory)/'design-sync47';self.root.mkdir(parents=True,exist_ok=True)
        self.config=config;self.download=download;self.stop_event=threading.Event();self.wake_event=threading.Event();self.lock=threading.RLock();self.packages={};self.thread=None
        self.wanted_month=None;self.wanted_country='KR';self.wanted_city=None;self.last_app_check=0
        for marker in self.root.glob('*.active.json'):
            try:
                record=json.loads(marker.read_bytes());self._load(record)
            except (OSError,ValueError,KeyError,zipfile.BadZipFile):continue

    def _load(self,row):
        month=row['month'];digest=row['sha256']
        if not re.fullmatch('[a-f0-9]{64}',digest):raise ValueError('캐시 해시 오류')
        path=self.root/(digest+'.zip');raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=digest:raise ValueError('캐시 손상')
        meta=verify_package(raw,month)
        scope=row.get('scope','');key=month+scope
        if scope and not re.fullmatch(r'@[A-Z]{2}(?:@(?:g[1-9][0-9]*|Q[1-9][0-9]*))?',scope):raise ValueError('지역 캐시 형식 오류')
        with self.lock:self.packages[key]=(meta,path,digest)

    def refresh(self,month):
        with self.lock:country=self.wanted_country;city=self.wanted_city
        identity=self.config.get('manifest_file_id')
        if not identity:return {'state':'not_published','message':'디자인 배포 연결 준비 중'}
        manifest=validate_manifest(json.loads(self.download(identity,2*1024*1024)))
        results=[self._refresh_pack(manifest,month,'')]
        country_id=manifest.get('countries',{}).get(country)
        if country_id:
            local=validate_manifest(json.loads(self.download(country_id,8*1024*1024)))
            if local.get('country_code')!=country:raise ValueError('다른 국가의 배포 목록')
            results.append(self._refresh_pack(local,month,'@'+country))
            city_id=local.get('cities',{}).get(city)
            if city_id:
                urban=validate_manifest(json.loads(self.download(city_id,2*1024*1024)))
                if urban.get('country_code')!=country or urban.get('city_id')!=city:raise ValueError('다른 도시의 배포 목록')
                results.append(self._refresh_pack(urban,month,'@'+country+'@'+city))
        return next((r for r in results if r['state']=='updated'),next((r for r in reversed(results) if r['state']=='current'),results[0]))

    def _refresh_pack(self,manifest,month,scope):
        row=manifest['months'].get(month)
        if row is None:return {'state':'not_prepared','month':month}
        with self.lock:current=self.packages.get(month+scope)
        if current and current[2]==row['sha256']:return {'state':'current','month':month}
        raw=self.download(row['file_id'],MAX_PACK)
        if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:raise ValueError('디자인 크기·해시 불일치')
        verify_package(raw,month)
        target=self.root/(row['sha256']+'.zip');temporary=target.with_suffix('.tmp')
        temporary.write_bytes(raw);os.replace(temporary,target)
        record={'month':month,'scope':scope,'sha256':row['sha256'],'revision':manifest['revision']}
        marker=self.root/(month+scope+'.active.json');temp=marker.with_suffix('.tmp');temp.write_text(json.dumps(record),encoding='utf-8');os.replace(temp,marker)
        self._load(record)
        decoded_frames.cache_clear();self.changed.emit()
        return {'state':'updated','month':month,'revision':manifest['revision']}

    def start(self):
        if self.thread and self.thread.is_alive():return
        self.thread=threading.Thread(target=self._run,name='orbit-design-sync47',daemon=True);self.thread.start()

    def _run(self):
        while not self.stop_event.is_set():
            self.wake_event.clear()
            try:
                month=self.wanted_month or date.today().isoformat()[:7]
                result=self.refresh(month);self.status.emit(result)
            except Exception as error:
                if not self.stop_event.is_set():self.status.emit({'state':'offline','message':'마지막 정상 디자인을 사용합니다.','detail':type(error).__name__})
            if not self.stop_event.is_set() and time.monotonic()-self.last_app_check>=21600:
                self.last_app_check=time.monotonic()
                try:
                    from safe_update import SafeUpdater
                    from update_widgets import VERSION
                    result=SafeUpdater(self.root.parent).check(VERSION)
                    if not self.stop_event.is_set():self.status.emit({'state':'app_update','result':result})
                except Exception as error:
                    if not self.stop_event.is_set():self.status.emit({'state':'app_update_offline','detail':type(error).__name__})
            self.wake_event.wait(max(15,min(300,int(self.config.get('poll_seconds',15)))))

    def request_region(self,month,country,city):
        with self.lock:
            changed=(month,country,city)!=(self.wanted_month,self.wanted_country,self.wanted_city)
            self.wanted_month,self.wanted_country,self.wanted_city=month,country,city
        if changed:self.wake_event.set()

    def close(self):self.stop_event.set();self.wake_event.set()

def install(service):
    global _active
    _active=service

def enabled():return _active is not None

def remote_record(day,country,city_ref=None):
    if _active is None:return None
    from regional_calendar46 import get_mode,selection,same_city
    month=day.isoformat()[:7];city=region_city(city_ref) if get_mode() in ('city','auto') else None
    _active.request_region(month,country,city)
    with _active.lock:
        packages=[_active.packages[k] for k in [month+'@'+country+'@'+str(city),month+'@'+country,month] if k in _active.packages]
    if not packages:return None
    if get_mode()!='monthly':
        decision=selection(day,country,city_ref)
        for meta,path,digest in packages:
            special=meta.get('specials',{}).get(day.isoformat())
            city_matches=bool(special) and (not special.get('city_ref') or same_city(special['city_ref'],city_ref))
            if get_mode()=='country' and special and special.get('city_ref'):city_matches=False
            if get_mode()=='city':city_matches=bool(special and same_city(special.get('city_ref'),city_ref))
            if special and city_matches and country in special.get('eligible_countries',[]) and decision.get('kind')==special.get('event_kind'):return special,path,digest
        if decision['status']!='monthly':return None
    for meta,path,digest in packages:
        row=meta['dates'].get(day.isoformat())
        if row:return row,path,digest
    return None

def remote_design(day,country,city_ref=None):
    found=remote_record(day,country,city_ref)
    if not found:return None
    row,path,digest=found
    from calendar_art import Design,_seed_for_date
    from design_names48 import display_subject_name
    title=display_subject_name(row['render_key'],row['name'],row.get('name_localizations'))
    return Design(day,title,row['theme'],'drive:'+digest+':'+day.isoformat()+':'+_row_digest(row),'#91d8b4',_seed_for_date(day),day.day-1,0.,row['render_key'],'','','','배포된 날짜별 회전 모션','cloud3d' if row.get('model') else 'cloud')

def _row_digest(row):
    return hashlib.sha256(json.dumps(row,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def _selected_row(meta,day,selection_digest):
    return next(row for row in (meta['dates'].get(day),meta.get('specials',{}).get(day)) if row and _row_digest(row)==selection_digest)

@lru_cache(maxsize=8)
def _materialize_model(path,digest,day,identity,selection_digest):
    from remote_assets48 import validate_model_bytes
    with zipfile.ZipFile(path) as archive:
        meta=json.loads(archive.read('calendar.json'))
        row=_selected_row(meta,day,selection_digest)
        model=row['model'];raw=archive.read(model['file'])
    validate_model_bytes(raw,model,identity)
    target=Path(path).parent/(model['sha256']+'.npz')
    temporary=target.with_suffix('.tmp');temporary.write_bytes(raw);os.replace(temporary,target)
    return {'path':str(target.resolve()),'identity':identity,'model':model}

def remote_model_descriptor(design):
    if _active is None or design.artwork_state!='cloud3d':return None
    digest=design.key.split(':')[1];path=_active.root/(digest+'.zip')
    # Content-addressed model is materialized once, never read or hashed per frame.
    return _materialize_model(str(path),digest,design.date.isoformat(),design.object_id,design.key.split(':')[3])

@lru_cache(maxsize=2)
def decoded_frames(path,gif,digest):
    from PIL import Image
    result=[];ends=[];total=0
    with zipfile.ZipFile(path) as archive,Image.open(io.BytesIO(archive.read(gif))) as image:
        for n in range(24):
            image.seek(n);rgba=image.convert('RGBA');raw=rgba.tobytes()
            result.append(QImage(raw,rgba.width,rgba.height,rgba.width*4,QImage.Format.Format_RGBA8888).copy())
            # GIF timing belongs to the artwork, including unequal frame delays.
            total+=max(10,int(image.info.get('duration',100)))
            ends.append(total)
    return tuple(result),tuple(ends),total

def timed_frame(animation,elapsed):
    frames,ends,total=animation
    return QImage(frames[bisect_right(ends,(elapsed*1000)%total)])

@lru_cache(maxsize=4)
def package_metadata(path,digest):
    with zipfile.ZipFile(path) as archive:return json.loads(archive.read('calendar.json'))

def remote_frame(design,elapsed,country):
    digest=design.key.split(':')[1];path=_active.root/(digest+'.zip')
    # A painter that began just before a refresh finishes with the same pack.
    meta=package_metadata(str(path),digest)
    row=_selected_row(meta,design.date.isoformat(),design.key.split(':')[3])
    return timed_frame(decoded_frames(str(path),row['gif'],digest),elapsed)
