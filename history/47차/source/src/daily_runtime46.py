"""전체 사전 그림을 매번 읽지 않고, 해당 날짜 자원 하나만 확인하는 실행 경로입니다."""
from pathlib import Path
from functools import lru_cache
import json,sys
from datetime import date
from daily_subjects import FIRST,LAST,SubjectNotPrepared,SubjectCatalogError

def root():
    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'

@lru_cache(maxsize=1)
def index():
    path=root()/'runtime-index.json'
    if not path.exists():raise SubjectNotPrepared('날짜별 새 소재 배정이 아직 준비되지 않았습니다.')
    # 27,028일의 개별 출처·주제·모션 기록까지 포함한 완성 사전의 크기를 허용합니다.
    if path.stat().st_size>128*1024*1024:raise SubjectCatalogError('날짜 배정 사전 크기 초과')
    value=json.loads(path.read_bytes())
    if value.get('schema_version')!=1 or value.get('policy')!='material_once':raise SubjectCatalogError('날짜 배정 정책 불일치')
    rows=value.get('dates')
    if not isinstance(rows,dict):raise SubjectCatalogError('날짜 배정 형식 오류')
    if value.get('monthly_topics_required'):
        from month_topics46 import load_groups,validate_topic_assignments
        plan=json.loads((root()/'month-plan.json').read_bytes())
        validate_topic_assignments(load_groups(root()),plan,rows)
    return rows

@lru_cache(maxsize=4)
def subject_for_date(day,country='KR'):
    if type(day) is not date or not FIRST<=day<=LAST:raise SubjectCatalogError('지원 날짜 범위 오류')
    key=day.isoformat();row=index().get(key)
    if not row or row.get('status')!='prepared':raise SubjectNotPrepared('이 날짜의 새 소재 미준비: '+key)
    # 실행 시에는 해당 날짜의 자료 한 건만 검증합니다. 전체 기간 중복은 빌드 전 검사합니다.
    from daily_subjects import SubjectCatalog
    catalog=SubjectCatalog(root(),[row['subject']])
    subject=catalog.subjects[row['subject']['key']]
    countries=row.get('countries',[])
    if countries and country not in countries:raise SubjectNotPrepared('이 지역에 맞는 새 소재 미준비: '+key)
    return subject,row.get('theme',subject.name)

def clear():
    index.cache_clear();subject_for_date.cache_clear()
