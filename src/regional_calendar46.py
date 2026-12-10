"""Prepared, date-specific regional artwork; unsupported events never reuse a generic picture."""
from functools import lru_cache
from pathlib import Path
from datetime import date
import json,sys

MODES=('monthly','country','city','auto')
_mode='monthly'

def normalize_mode(value):
    if value not in MODES:raise ValueError('특집 표시 방식이 올바르지 않습니다.')
    return value

def set_mode(value):
    global _mode
    _mode=normalize_mode(value)

def get_mode():return _mode

def same_city(left,right):
    """Match a city by stable identity, independently of how it was selected."""
    if not left or not right:return False
    from calendar_city import normalize_calendar_city
    left=normalize_calendar_city(left);right=normalize_calendar_city(right)
    if left['country_code']!=right['country_code']:return False
    # Conflicting known identifiers must not be rescued by another match.
    shared=[key for key in ('geonames_id','wikidata_qid') if key in left and key in right]
    return bool(shared) and all(left[key]==right[key] for key in shared)

def city_event(day,country,city_ref):
    if city_ref is None:return None
    from city_festivals import city_events_for_date
    rows=[r for r in city_events_for_date(day,city_ref,country)
          if r.get('date_evidence') in ('official_api_consistent','official_page_crosschecked')
          and (not r.get('time_conflict') or r.get('date_evidence')=='official_page_crosschecked')]
    if not rows:return None
    row=rows[0]
    return {'kind':row['kind'],'title':row['title'],'event_id':row['id']}

@lru_cache(maxsize=1)
def records():
    folder=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'
    path=folder/'regional-specials.json'
    if not path.exists():return folder,{}
    if path.stat().st_size>8*1024*1024:raise ValueError('지역 특집 자료 크기 초과')
    value=json.loads(path.read_bytes())
    if value.get('schema_version')!=1 or value.get('policy')!='separate_from_monthly_theme':raise ValueError('지역 특집 형식 오류')
    return folder,value['dates']

def resolve(day,country='KR',city_ref=None,mode=None):
    from daily_subjects import FIRST,LAST,SubjectCatalog
    from holiday_calendar import normalize_country,event_for_date
    mode=normalize_mode(get_mode() if mode is None else mode)
    if type(day) is not date or not FIRST<=day<=LAST:raise ValueError('지원 날짜 범위 오류')
    cc=normalize_country(country)
    if mode=='monthly':return None
    folder,rows=records();row=rows.get(day.isoformat())
    if not row or cc not in row.get('eligible_countries',[]):return None
    if row.get('city_ref') and (mode=='country' or not same_city(row['city_ref'],city_ref)):return None
    if mode=='city':
        # Only an exact, explicitly authored city match qualifies as a city event.
        if not same_city(row.get('city_ref'),city_ref):return None
    event=event_for_date(day,cc)
    if mode in ('city','auto') and city_ref and event is None:event=city_event(day,cc,city_ref)
    if row.get('calendar_date_rule')==day.strftime('%m-%d'):event={'kind':row['event_kind'],'title':'연말'}
    if not event or event['kind']!=row['event_kind']:return None
    catalog=SubjectCatalog(folder,[row['subject']])
    return catalog.subjects[row['subject']['key']],event['title'],row


def selection(day,country='KR',city_ref=None,mode=None):
    """Known holidays never silently fall through to an unrelated monthly picture.

    Storage of the ordinary calendar stays separate. A missing dated holiday
    illustration is an explicit preparation state, not a recycled holiday mesh.
    """
    from daily_subjects import FIRST,LAST
    from holiday_calendar import normalize_country,event_for_date
    mode=normalize_mode(get_mode() if mode is None else mode)
    if type(day) is not date or not FIRST<=day<=LAST:raise ValueError('지원 날짜 범위 오류')
    cc=normalize_country(country)
    if mode=='monthly':return {'status':'monthly'}
    prepared=resolve(day,cc,city_ref,mode)
    if prepared is not None:
        subject,title,row=prepared
        return {'status':'prepared','title':title,'kind':row['event_kind'],'subject':subject,'record':row}
    event=event_for_date(day,cc)
    # National holidays remain first even in city mode. A missing city drawing
    # does not make the national holiday disappear.
    if event is not None:return {'status':'pending','title':event['title'],'kind':event['kind']}
    if mode in ('city','auto'):
        event=city_event(day,cc,city_ref)
        if event:return {'status':'pending',**event}
    return {'status':'monthly'}
