"""소재를 다시 쓰지 않는 날짜 배정. 미준비 날짜를 반복 모형으로 채우지 않습니다."""
from dataclasses import dataclass
from datetime import date
import hashlib,json,re,unicodedata
from pathlib import Path

FIRST=date(2026,12,1)
LAST=date(2099,12,31)
DAY_COUNT=(LAST-FIRST).days+1
# 같은 물건의 색·행사 이름 차이를 별도 소재로 세지 않습니다.
MATERIAL_GROUPS={'muscat':'grape','special_public_holiday':'gift_box','special_christmas_eve':'gift_box',
                 'jeon':'korean_pancake_scallion','krapfen':'sufganiyah','paczki':'sufganiyah',
                 'pumpkin':'special_halloween','butternut_squash':'special_halloween',
                 'stephania_erecta':'stephania_pierrei','jatropha_berlandieri':'jatropha_cathartica',
                 'pectinaria_koreni':'lagis_koreni'}

class SubjectCatalogError(ValueError):
    pass

class SubjectNotPrepared(SubjectCatalogError):
    pass

def identity(value):
    if not isinstance(value,str) or not value.strip():
        raise SubjectCatalogError('소재 식별자가 비었습니다.')
    key=re.sub(r'[\W_]+','',unicodedata.normalize('NFKC',value).casefold())
    if not key:raise SubjectCatalogError('유효한 소재 이름이 비었습니다.')
    return key

@dataclass(frozen=True)
class Subject:
    key:str
    name:str
    aliases:tuple
    preview:str
    preview_sha256:str
    renderer:str
    render_key:str
    event_kinds:tuple=()
    material_key:str=''

class SubjectCatalog:
    """정규 소재 ID와 동의어 검수에 근거합니다. ID만으로 의미 차이를 증명하지 않습니다."""
    def __init__(self,root,rows):
        self.root=Path(root).resolve()
        self.subjects={};self.aliases={};self.images={};self.materials={};self.meshes={}
        for row in rows:
            value=Subject(row['key'],row['name'],tuple(row.get('aliases',[])),row['preview'],
                          row['preview_sha256'],row['renderer'],row['render_key'],tuple(row.get('event_kinds',[])),row.get('material_key',''))
            if value.key in self.subjects:raise SubjectCatalogError('중복 소재 ID: '+value.key)
            raw_path=self.root/value.preview
            path=raw_path.resolve()
            if not path.is_relative_to(self.root) or raw_path.is_symlink():raise SubjectCatalogError('그림 경로 범위 오류')
            if not path.is_file():raise SubjectNotPrepared('그림 파일 미준비: '+value.name)
            actual=hashlib.sha256(path.read_bytes()).hexdigest()
            if actual!=value.preview_sha256:raise SubjectCatalogError('그림 파일 해시 불일치: '+value.name)
            if actual in self.images:raise SubjectCatalogError('같은 그림 재사용: '+value.name)
            if value.renderer not in ('builtin_object','mesh_npz') or not value.render_key:
                raise SubjectNotPrepared('모션 렌더 자원 미준비: '+value.name)
            from calendar_specials import subject_for_id
            try:spec=subject_for_id(value.render_key)
            except KeyError:raise SubjectNotPrepared('등록되지 않은 실제 모형: '+value.render_key)
            if value.renderer=='builtin_object':
                if value.key!='builtin:'+spec.key:raise SubjectCatalogError('동일 모형의 다른 소재 ID 사용 금지')
                material=MATERIAL_GROUPS.get(spec.key,spec.key)
            else:
                from external_subjects46 import record,load_geometry
                try:external=record(value.render_key,require_reviewed=True);load_geometry(value.render_key)
                except (ValueError,KeyError,OSError) as error:raise SubjectNotPrepared(str(error)) from error
                material=external['material_key']
                if value.key!='material:'+material:raise SubjectCatalogError('외부 모형의 정규 소재 ID 불일치')
                digest=external['sha256']
                if digest in self.meshes:raise SubjectCatalogError('같은 실제 메시 재사용')
                self.meshes[digest]=value.key
            if value.material_key and identity(value.material_key)!=identity(material):raise SubjectCatalogError('원본과 다른 소재 식별자 사용 금지')
            material=identity(material)
            if material in self.materials:raise SubjectCatalogError('같은 소재의 품종·색·행사 이름 중복: '+value.name)
            aliases={identity(x) for x in (value.name,*value.aliases,spec.name,spec.key,material)}
            for alias in aliases:
                if alias in self.aliases:raise SubjectCatalogError('소재 이름·동의어 중복: '+value.name)
            for alias in aliases:self.aliases[alias]=value.key
            self.materials[material]=value.key;self.images[actual]=value.key;self.subjects[value.key]=value

    @classmethod
    def load(cls,folder):
        root=Path(folder)
        data=json.loads((root/'subjects.json').read_bytes())
        if data.get('schema_version')!=1:raise SubjectCatalogError('소재 사전 버전 오류')
        return cls(root,data['subjects'])

class DailyAssignments:
    @classmethod
    def load(cls,folder):
        root=Path(folder)
        data=json.loads((root/'assignments.json').read_bytes())
        if data.get('schema_version')!=1:raise SubjectCatalogError('날짜 배정 버전 오류')
        result=cls(SubjectCatalog.load(root),data['assignments'])
        result.release_folder=root
        result.monthly_topics_required=data.get('policy')=='monthly_topic_material_once'
        if data.get('policy')=='monthly_topic_material_once':
            from month_topics46 import load_groups,validate_topic_assignments
            plan=json.loads((root/'month-plan.json').read_bytes())
            index=json.loads((root/'runtime-index.json').read_bytes())['dates']
            validate_topic_assignments(load_groups(root),plan,index)
            mapped={day:row['subject']['key'] for day,row in index.items() if row.get('status')=='prepared'}
            if mapped!={day.isoformat():subject for day,subject in result.dates.items()}:
                raise SubjectCatalogError('실행 사전과 날짜별 주제 배정 불일치')
        return result

    def __init__(self,catalog,rows):
        self.catalog=catalog;self.dates={};self.used={};self.countries={}
        for row in rows:
            day=date.fromisoformat(row['date']);subject=row['subject']
            if not FIRST<=day<=LAST:raise SubjectCatalogError('날짜 범위 오류')
            if day in self.dates:raise SubjectCatalogError('같은 날짜의 이중 배정')
            if subject not in catalog.subjects:raise SubjectNotPrepared('실제 소재가 없는 배정: '+subject)
            if subject in self.used:raise SubjectCatalogError('소재 재사용: '+subject)
            event=row.get('event_kind')
            if event and event not in catalog.subjects[subject].event_kinds:
                raise SubjectCatalogError('해당 행사로 검토되지 않은 소재: '+subject)
            self.dates[day]=subject;self.used[subject]=day
            countries=row.get('countries',[])
            if not isinstance(countries,list) or any(not isinstance(x,str) or not re.fullmatch('[A-Z]{2}',x) for x in countries):
                raise SubjectCatalogError('소재 지원 국가 형식 오류')
            self.countries[day]=tuple(sorted(set(countries)))

    def for_date(self,day):
        if type(day) is not date or not FIRST<=day<=LAST:raise SubjectCatalogError('지원 날짜 범위 오류')
        if day not in self.dates:raise SubjectNotPrepared('이 날짜의 새 소재가 아직 준비되지 않았습니다: '+day.isoformat())
        return self.catalog.subjects[self.dates[day]]

    def readiness(self):
        limited=sum(bool(x) for x in self.countries.values())
        return {'complete':len(self.dates)==DAY_COUNT and not limited,'required_days':DAY_COUNT,'assigned_days':len(self.dates),
                'prepared_subjects':len(self.catalog.subjects),'unprepared_days':DAY_COUNT-len(self.dates),
                'region_limited_days':limited,
                'additional_subjects_needed':max(0,DAY_COUNT-len(self.catalog.subjects)),
                'policy':'정규 소재 ID·동의어·그림 파일 중복 거부. 미준비 날짜 대체 없음'}

    def require_release_ready(self):
        report=self.readiness()
        if not report['complete']:
            raise SubjectNotPrepared(f"배포 보류: {report['unprepared_days']:,}일의 새 소재 미준비, {report['region_limited_days']:,}일의 전 지역 소재 미준비입니다.")
        if getattr(self,'monthly_topics_required',False):
            from calendar_release46 import verify_motions
            verify_motions(self.release_folder)
        return report

    def require_app_release_ready(self):
        """등록 모형과 검증된 PNG의 기능 배포. GIF 배포 검사는 별도입니다."""
        report=self.readiness()
        if not self.dates:raise SubjectNotPrepared('배포 보류: 사용할 수 있는 날짜 소재가 없습니다.')
        if not getattr(self,'monthly_topics_required',False):
            raise SubjectCatalogError('기능 배포에 필요한 월별 주제 검사가 없습니다.')
        return {**report,'app_assets_ready':True,'all_artwork_complete':report['complete'],
                'runtime_animation':'registered GPU models',
                'gif_distribution_verified':False}
