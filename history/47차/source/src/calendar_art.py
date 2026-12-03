"""2026~2099년의 날짜별 조형 규칙입니다. 외부 데이터와 계정 정보를 사용하지 않습니다."""
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
import hashlib
import colorsys
import calendar
from functools import lru_cache
from calendar_catalog import OBJECTS, collection_for_month, all_collections
from calendar_specials import special_for_date, normalize_country

FIRST_DATE = date(2026,12,1)
LAST_DATE = date(2099,12,31)
KST = timezone(timedelta(hours=9))
THEMES = tuple(row.title for row in all_collections())


@dataclass(frozen=True)
class Design:
    date: date
    title: str
    theme: str
    key: str
    accent: str
    seed: int
    variant: int
    year_variant: float
    object_id: str
    shape_recipe: str
    anchor_id: str
    companion_id: str
    composition: str
    artwork_state: str = 'prepared'


def current_date(utc_offset=None):
    """기본은 한국 날짜이며 검증된 도시 시차가 있으면 그 도시 날짜를 사용합니다."""
    if utc_offset is not None and (type(utc_offset) is not int or not -43200<=utc_offset<=50400):
        raise ValueError('도시 시차는 UTC-12시간부터 UTC+14시간 사이의 정수 초여야 합니다.')
    zone=KST if utc_offset is None else timezone(timedelta(seconds=utc_offset))
    return datetime.now(zone).date()


def _seed_for_date(value):
    return int.from_bytes(hashlib.sha256(('calendar-art-v1:'+value.isoformat()).encode('ascii')).digest()[:8],'big')


def _raw_accent(value, subject, seed):
    rgb=tuple(int(subject.color[i:i+2],16)/255 for i in (1,3,5))
    h,s,v=colorsys.rgb_to_hsv(*rgb)
    color=colorsys.hsv_to_rgb((h+(seed%29-14)/1000)%1,min(.72,s+.025*(value.day%3)),min(.96,v+.004*(value.day%7)))
    return tuple(round(channel*255) for channel in color)


@lru_cache(maxsize=888)
def _month_palette(year, month):
    """반올림 충돌만 가장 가까운 미사용 RGB로 옮기고 월별 결과를 불변 보관합니다."""
    collection=collection_for_month(year,month)
    used=set();colors=[]
    for day in range(1,calendar.monthrange(year,month)[1]+1):
        value=date(year,month,day)
        rgb=_raw_accent(value,OBJECTS[collection.subjects[day-1]],_seed_for_date(value))
        if rgb in used:
            # 월 최대31색보다 후보가 많으며 8비트 경계의 모서리에서도 64개가 남습니다.
            offsets=sorted(((r,g,b) for r in range(-3,4) for g in range(-3,4) for b in range(-3,4)),
                           key=lambda x:(sum(v*v for v in x),abs(x[0])+abs(x[1]),x))
            for delta in offsets:
                candidate=tuple(a+b for a,b in zip(rgb,delta))
                if all(0<=channel<=255 for channel in candidate) and candidate not in used:
                    rgb=candidate
                    break
            else:raise RuntimeError('날짜별 미사용 색 후보를 찾지 못했습니다.')
        used.add(rgb);colors.append('#'+''.join(f'{channel:02X}' for channel in rgb))
    return tuple(colors)


# 46차 실행 경로는 반복 소재용 월 색상 888개를 시작할 때 미리 계산하지 않습니다.
# 보존한 이전 달력 비교 도구가 필요할 때만 캐시를 지연 생성합니다.


@lru_cache(maxsize=4)
def _design_for_date(value, country, city_identity, catalog_revision):
    """유효한 날짜만 허용하며 지원 범위 밖을 다른 날짜로 몰래 대체하지 않습니다."""
    if type(value) is not date:
        raise TypeError('조형 날짜는 datetime.date여야 합니다.')
    if not FIRST_DATE <= value <= LAST_DATE:
        raise ValueError('날짜별 조형 지원 범위는 2026-12-01부터 2099-12-31까지입니다.')
    country=normalize_country(country)
    key=value.isoformat()
    seed=_seed_for_date(value)
    collection=collection_for_month(value.year,value.month)
    subject=OBJECTS[collection.subjects[value.day-1]]
    # 기본색에 가까운 범위에서 날짜별 색을 정하며 형상 차이의 대용으로 쓰지 않습니다.
    accent=_month_palette(value.year,value.month)[value.day-1]
    import json
    city_ref=json.loads(city_identity) if city_identity else None
    special=special_for_date(value,country,city_ref)
    if special is not None:
        return Design(value,special.name,special.name if '특집' in special.name else special.name+' 특집',key,special.color,seed,
                      value.day-1,((value.year-2026)+(seed%1000003)/1000003)/74,
                      special.key,special.recipe,'','','특집 대상 하나')
    return Design(value,subject.name,collection.title,key,accent,seed,
                  value.day-1,((value.year-2026)+(seed%1000003)/1000003)/74,
                  subject.key,subject.recipe,collection.anchor_id,collection.companion_id,collection.composition)


def design_for_date(value, country='KR', city_ref=None):
    """46차는 미준비 날짜를 이전 반복 모형으로 대체하지 않습니다."""
    from daily_runtime46 import subject_for_date
    from calendar_specials import subject_for_id
    from regional_calendar46 import selection
    if type(value) is not date or not FIRST_DATE<=value<=LAST_DATE:raise ValueError('지원 날짜 범위 오류')
    from design_sync47 import remote_design
    remote=remote_design(value,normalize_country(country),city_ref)
    if remote is not None:return remote
    regional=selection(value,country,city_ref)
    if regional['status']=='pending':
        return Design(value,regional['title']+' · 특집 제작 중','특집 · '+regional['title'],value.isoformat(),
                      '#91d8b4',_seed_for_date(value),value.day-1,0.,'','', '', '', '기념일 그림 미준비','pending')
    if regional['status']=='prepared':subject=regional['subject'];theme='특집 · '+regional['title']
    else:subject,theme=subject_for_date(value,normalize_country(country))
    spec=subject_for_id(subject.render_key)
    return Design(value,subject.name,theme,value.isoformat(),spec.color,_seed_for_date(value),
                  value.day-1,0.,spec.key,spec.recipe,'','','날짜별 새 소재 하나')


from daily_runtime46 import clear as _clear_unique_calendar,subject_for_date as _unique_subject
design_for_date.cache_clear=_clear_unique_calendar
design_for_date.cache_info=_unique_subject.cache_info


def all_designs():
    """현재 모델만 렌더하며 이 반복자는 작은 카탈로그를 작성할 때만 사용합니다."""
    value=FIRST_DATE
    while value<=LAST_DATE:
        yield design_for_date(value)
        value+=timedelta(days=1)
