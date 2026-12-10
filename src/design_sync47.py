"""Public Drive artwork is verified and retained only in the running session."""
from pathlib import Path,PurePosixPath
from datetime import date
from collections import OrderedDict
from dataclasses import dataclass, field
from functools import lru_cache
from bisect import bisect_right
import hashlib,io,json,re,threading,time,urllib.request,urllib.parse,zipfile
from PySide6.QtCore import QObject,Signal
from PySide6.QtGui import QImage
from calendar_art import Design, _seed_for_date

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

@dataclass(eq=False, frozen=True)
class ArtworkPack:
    metadata: dict
    raw: bytes
    digest: str


@dataclass(frozen=True)
class CloudDesign(Design):
    pack: ArtworkPack = field(kw_only=True, repr=False, compare=False)
    row: dict = field(kw_only=True, repr=False, compare=False)


class DesignSync(QObject):
    changed = Signal()
    status = Signal(dict)

    def __init__(self, directory, config, download=fetch, parent=None):
        super().__init__(parent)
        self.directory = Path(directory)
        self.config = config
        self.download = download
        self.lock = threading.RLock()
        self.wake = threading.Condition(self.lock)
        self.refresh_lock = threading.Lock()
        self.packages = OrderedDict()
        self.manifests = OrderedDict()
        self.thread = None
        self.stopping = False
        self.wanted = (None, "KR", None, True)
        self.last_app_check = 0
        self.poll_seconds = max(5, min(300, int(config.get("poll_seconds", 15))))

    def _manifest(self, identity, size_limit, staged):
        manifest = validate_manifest(json.loads(self.download(identity, size_limit)))
        fingerprint = hashlib.sha256(json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()).digest()
        revision = manifest["revision"]
        previous = self.manifests.get(identity)
        if previous and (revision < previous[0] or (revision == previous[0] and fingerprint != previous[1])):
            raise ValueError("이전 디자인 배포 목록이 다시 도착했습니다.")
        staged[identity] = (revision, fingerprint)
        return manifest

    def _selected_manifests(self, country, city, regional, staged):
        root = self._manifest(self.config["manifest_file_id"], 2 * 1024 * 1024, staged)
        selected = {"": root}
        if not regional:
            return selected
        country_scope = "@" + country
        selected[country_scope] = None
        if city:
            selected[country_scope + "@" + city] = None
        country_id = root.get("countries", {}).get(country)
        if not country_id:
            return selected
        country_manifest = self._manifest(country_id, 8 * 1024 * 1024, staged)
        if country_manifest.get("country_code") != country:
            raise ValueError("다른 국가의 배포 목록")
        selected[country_scope] = country_manifest
        city_id = country_manifest.get("cities", {}).get(city)
        if city_id:
            city_manifest = self._manifest(city_id, 2 * 1024 * 1024, staged)
            if city_manifest.get("country_code") != country or city_manifest.get("city_id") != city:
                raise ValueError("다른 도시의 배포 목록")
            selected[country_scope + "@" + city] = city_manifest
        return selected

    def refresh(self, month):
        """Synchronously refresh one month, also used by the finite diagnostic."""
        with self.lock:
            _, country, city, regional = self.wanted
        return self._refresh(month, country, city, regional)

    def _request_is_current(self, expected):
        with self.lock:
            return not self.stopping and (expected is None or expected == self.wanted)

    def _refresh(self, month, country, city, regional, expected=None):
        if not valid_month(month):
            raise ValueError("디자인 연월 오류")
        if not self.config.get("manifest_file_id"):
            return {"state": "not_published", "message": "디자인 배포 연결 준비 중"}
        superseded = {"state": "superseded", "month": month}
        with self.refresh_lock:
            if not self._request_is_current(expected):
                return superseded
            manifests = {}
            scopes = self._selected_manifests(country, city, regional, manifests)
            staged = {}
            for scope, manifest in scopes.items():
                if not self._request_is_current(expected):
                    return superseded
                row = manifest["months"].get(month) if manifest else None
                key = (month, scope)
                staged[key] = self._validated_pack(key, row)
            with self.lock:
                if not self._request_is_current(expected):
                    return superseded
                changed = self._apply(staged)
                for identity, record in manifests.items():
                    self.manifests[identity] = record
                    self.manifests.move_to_end(identity)
                while len(self.manifests) > 16:
                    self.manifests.popitem(last=False)
            if changed:
                decoded_frames.cache_clear()
                _model_bytes.cache_clear()
                self.changed.emit()
        return {"state": ("updated" if changed else "current") if any(staged.values()) else "not_prepared",
                "month": month, "revision": scopes[""]["revision"]}

    def _validated_pack(self, key, row):
        if row is None:
            return None
        current = self.packages.get(key)
        if current and current.digest == row["sha256"] and len(current.raw) == row["bytes"]:
            return current
        raw = self.download(row["file_id"], row["bytes"])
        if len(raw) != row["bytes"] or hashlib.sha256(raw).hexdigest() != row["sha256"]:
            raise ValueError("디자인 크기·해시 불일치")
        return ArtworkPack(verify_package(raw, key[0]), raw, row["sha256"])

    def _apply(self, staged):
        changed = False
        for key, pack in staged.items():
            changed |= self.packages.get(key) is not pack
            if pack is None:
                self.packages.pop(key, None)
            else:
                self.packages[key] = pack
                self.packages.move_to_end(key)
        while len(self.packages) > 6 or sum(len(pack.raw) for pack in self.packages.values()) > MAX_PACK * 3:
            self.packages.popitem(last=False)
            changed = True
        return changed

    def start(self):
        with self.lock:
            if self.stopping or self.thread is not None:
                return
            self.thread = threading.Thread(target=self._run, name="orbit-design-sync47", daemon=True)
            self.thread.start()

    def _run(self):
        last = None
        retry_seconds = self.poll_seconds
        while True:
            with self.wake:
                if last is not None:
                    self.wake.wait_for(lambda: self.stopping or self.wanted != last, retry_seconds)
                wanted = self.wanted
                while not self.stopping and wanted != last:
                    # A brief pause coalesces rapid month or region navigation.
                    if not self.wake.wait_for(lambda: self.stopping or self.wanted != wanted, .15):
                        break
                    wanted = self.wanted
                if self.stopping:
                    return
            last = wanted
            month, country, city, regional = wanted
            try:
                result = self._refresh(month or date.today().isoformat()[:7], country, city, regional, expected=wanted)
                if result["state"] != "superseded" and self._request_is_current(wanted):
                    self.status.emit(result)
                retry_seconds = self.poll_seconds
            except Exception as error:
                if self._request_is_current(wanted):
                    self.status.emit({"state": "offline", "message": "마지막 정상 디자인을 사용합니다.",
                                      "detail": type(error).__name__})
                retry_seconds = min(max(self.poll_seconds, 120), retry_seconds * 2)
            if self._request_is_current(wanted):
                self._check_app_update()

    def _check_app_update(self):
        if time.monotonic() - self.last_app_check < 21600:
            return
        self.last_app_check = time.monotonic()
        try:
            from safe_update import SafeUpdater
            from update_widgets import VERSION
            result = SafeUpdater(self.directory).check(VERSION)
            if not self.stopping:
                self.status.emit({"state": "app_update", "result": result})
        except Exception as error:
            if not self.stopping:
                self.status.emit({"state": "app_update_offline", "detail": type(error).__name__})

    def request_region(self, month, country, city, regional=True):
        wanted = (month, country, city, regional)
        with self.wake:
            if wanted != self.wanted:
                self.wanted = wanted
                self.wake.notify()

    def close(self):
        with self.wake:
            self.stopping = True
            self.packages.clear()
            self.manifests.clear()
            self.wake.notify()
        decoded_frames.cache_clear()
        _model_bytes.cache_clear()


def install(service):
    global _active
    _active = service


def enabled():
    return _active is not None


def remote_record(day, country, city_ref=None):
    service = _active
    if service is None:
        return None
    from regional_calendar46 import get_mode, selection, same_city
    mode = get_mode()
    iso_day = day.isoformat()
    month = iso_day[:7]
    city = region_city(city_ref) if mode in ("city", "auto") else None
    service.request_region(month, country, city, regional=mode != "monthly")
    scopes = ["@" + country + "@" + city] if city else []
    if mode != "monthly":
        scopes.append("@" + country)
    with service.lock:
        packs = [service.packages[key] for scope in (*scopes, "") if (key := (month, scope)) in service.packages]
    if mode != "monthly":
        decision = selection(day, country, city_ref)
        for pack in packs:
            special = pack.metadata.get("specials", {}).get(iso_day)
            if not special or country not in special.get("eligible_countries", []) or decision.get("kind") != special.get("event_kind"):
                continue
            special_city = special.get("city_ref")
            if (special_city and (mode == "country" or not same_city(special_city, city_ref))) or (mode == "city" and not special_city):
                continue
            return special, pack
        if decision["status"] != "monthly":
            return None
    for pack in packs:
        row = pack.metadata["dates"].get(iso_day)
        if row:
            return row, pack
    return None


def remote_design(day, country, city_ref=None):
    found = remote_record(day, country, city_ref)
    if found is None:
        return None
    row, pack = found
    from design_names48 import display_subject_name
    title = display_subject_name(row["render_key"], row["name"], row.get("name_localizations"))
    selection_digest = hashlib.sha256(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    key = f"drive:{pack.digest}:{day.isoformat()}:{selection_digest}"
    return CloudDesign(day, title, row["theme"], key, "#91d8b4", _seed_for_date(day),
                       day.day - 1, 0., row["render_key"], "", "", "", "배포된 날짜별 회전 모션",
                       "cloud3d" if row.get("model") else "cloud", pack=pack, row=row)


@lru_cache(maxsize=1)
def _model_bytes(pack, member):
    with zipfile.ZipFile(io.BytesIO(pack.raw)) as archive:
        return archive.read(member)


def remote_model_descriptor(design):
    if not isinstance(design, CloudDesign) or design.artwork_state != "cloud3d":
        return None
    model = design.row["model"]
    return {"raw": _model_bytes(design.pack, model["file"]), "identity": design.object_id, "model": model}


@lru_cache(maxsize=2)
def decoded_frames(pack, gif):
    from PIL import Image
    frames = []
    ends = []
    total = 0
    with zipfile.ZipFile(io.BytesIO(pack.raw)) as archive, Image.open(io.BytesIO(archive.read(gif))) as image:
        for index in range(24):
            image.seek(index)
            rgba = image.convert("RGBA")
            frames.append(QImage(rgba.tobytes(), rgba.width, rgba.height,
                                 rgba.width * 4, QImage.Format.Format_RGBA8888).copy())
            total += max(10, int(image.info.get("duration", 100)))
            ends.append(total)
    return tuple(frames), tuple(ends), total


def timed_frame(animation, elapsed):
    frames, ends, total = animation
    return QImage(frames[bisect_right(ends, (elapsed * 1000) % total)])


def remote_frame(design, elapsed, country):
    return timed_frame(decoded_frames(design.pack, design.row["gif"]), elapsed)
