"""월마다 하나의 통일된 주제. 정해지지 않은 주제를 다른 소재로 대체하지 않습니다."""
from pathlib import Path
import json,re,sys,hashlib
from daily_subjects import identity,MATERIAL_GROUPS,SubjectCatalogError

def root():
    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'

def editorial_fingerprint(group):
    """Bind human editorial review to the actual names, features and membership."""
    from calendar_specials import subject_for_id
    payload={'title':group['title'],'description':group['description'],'subjects':[]}
    for key in group['subjects']:
        spec=subject_for_id(key);payload['subjects'].append({'key':key,'name':spec.name,'feature':spec.feature})
    return hashlib.sha256(json.dumps(payload,ensure_ascii=False,sort_keys=True).encode('utf-8')).hexdigest()

def classic_groups(folder=None):
    from calendar_catalog import POOLS
    from calendar_month46 import MONTH_SUBJECTS
    folder=Path(folder or root())
    baseline=folder.parents[1]/'work/10년단위제작_시작백업46/assignments.json'
    # 보존된 최초 날짜 배정에서 1월의 일반 꽃을 그대로 가져옵니다.
    jan=[]
    if baseline.exists():
        for row in json.loads(baseline.read_bytes())['assignments']:
            if row['date'].startswith('2026-01') and not row.get('event_kind'):jan.append(row['subject'].removeprefix('builtin:'))
    if not jan:jan=[spec.key for spec in POOLS['꽃'] if spec.key!='rose']
    feb=[key for key in MONTH_SUBJECTS if key not in ('bokjumeoni','yut_sticks','bokjori')]
    return [
        {'id':'classic_garden_flowers','title':'꽃의 정원','theme_family':'flowers','description':'서로 다른 꽃의 형태와 꽃차례','subjects':jan+feb,'preferred_month':'2026-01'},
        {'id':'classic_orchard_fruits','title':'과수원의 열매','theme_family':'fruits','description':'과일의 형태와 단면','subjects':[s.key for s in POOLS['열매'] if s.key!='muscat'],'preferred_month':'2026-04'},
        {'id':'classic_forest_leaves','title':'숲의 잎','description':'서로 다른 식물의 잎 형태','subjects':[s.key for s in POOLS['잎']],'preferred_month':'2026-06'},
        {'id':'classic_musical_instruments','title':'악기의 소리','description':'현악기·관악기·타악기의 구조','subjects':[s.key for s in POOLS['악기']],'preferred_month':'2026-07'},
    ]

def load_groups(folder=None):
    folder=Path(folder or root());groups=classic_groups(folder)
    for path in sorted((folder/'topic-groups').glob('*.json')):
        data=json.loads(path.read_bytes())
        if data.get('schema_version')!=1:raise SubjectCatalogError('주제 파일 버전 오류: '+path.name)
        groups.extend(data['groups'])
    # 같은 꽃/과일 분야를 제목만 바꾸어 여러 달의 새 주제로 세지 않습니다.
    families={group['theme_family']:group for group in groups if group['id'].startswith('classic_') and group.get('theme_family')}
    merged=[]
    for group in groups:
        owner=families.get(group.get('theme_family'))
        if owner is not None and owner is not group:
            owner['subjects'].extend(group['subjects'])
        else:merged.append(group)
    groups=merged
    scope_path=folder/'scope.json'
    if scope_path.exists():
        scope=json.loads(scope_path.read_bytes())
        for group in groups:
            moved=scope.get('relocated_topics',{}).get(group['id'])
            if moved:group['preferred_month']=moved['to']
    ids=set();titles=set();members={};result={}
    from calendar_specials import subject_for_id
    for source in groups:
        group=dict(source);key=group['id'];title=identity(group['title'])
        if not re.fullmatch('[a-z][a-z0-9_]+',key) or key in ids or title in titles:raise SubjectCatalogError('월별 주제 이름·ID 중복: '+key)
        if not group.get('description'):raise SubjectCatalogError('주제 설명 없음: '+key)
        ids.add(key);titles.add(title);valid=[];excluded=[]
        for render_key in group['subjects']:
            canonical=MATERIAL_GROUPS.get(render_key,render_key)
            if canonical!=render_key:excluded.append(render_key);continue
            subject_for_id(render_key)
            if render_key in members:raise SubjectCatalogError('주제 사이의 소재 중복: '+render_key+' / '+members[render_key]+' / '+key)
            members[render_key]=key;valid.append(render_key)
        if len(valid)!=len(set(valid)):raise SubjectCatalogError('주제 안의 같은 소재 반복: '+key)
        group['subjects']=valid;group['excluded_duplicates']=excluded;result[key]=group
    return result

def validate_topic_assignments(groups,plan,index):
    """정의된 주제의 소속을 검사합니다. 정의 자체의 의미 검토를 대신하지 않습니다."""
    owners={};titles={};ordinary=0;festive=0
    scope_file=root()/'scope.json'
    separate=scope_file.exists() and json.loads(scope_file.read_bytes()).get('special_layout')=='separate'
    review_file=root()/'monthly-editorial-reviews.json'
    reviews=json.loads(review_file.read_bytes()).get('groups',{}) if review_file.exists() else {}
    for month,row in plan['months'].items():
        group_id=row.get('group_id')
        if not group_id:continue
        if group_id not in groups:raise SubjectCatalogError('등록되지 않은 월별 주제: '+group_id)
        reviewed=reviews.get(group_id)
        if reviewed and reviewed.get('status')=='reviewed' and reviewed.get('fingerprint')!=editorial_fingerprint(groups[group_id]):
            raise SubjectCatalogError('검토 후 월별 소재 이름·설명·구성이 변경됨: '+group_id)
        if group_id in owners:raise SubjectCatalogError('다른 달에 같은 주제 반복: '+month+' / '+owners[group_id])
        title=identity(groups[group_id]['title'])
        if title in titles:raise SubjectCatalogError('다른 달에 같은 주제 제목 반복')
        owners[group_id]=month;titles[title]=month
    # Check planned dates too, before any new artwork is rendered or saved.
    # A festival must never silently replace a monthly subject in separate mode.
    for day,intent in plan['days'].items():
        group_id=plan['months'][day[:7]].get('group_id')
        if intent.get('topic_id')!=group_id:raise SubjectCatalogError('계획 날짜의 월별 주제 불일치: '+day)
        if separate and (intent.get('event_kind') or intent.get('festival_exception')):
            raise SubjectCatalogError('지역 특집을 일반 월별 달력에 배정할 수 없습니다: '+day)
        key=intent.get('render_key')
        if key and not intent.get('event_kind') and (not group_id or key not in groups[group_id]['subjects']):
            raise SubjectCatalogError('계획에 그 달 주제와 다른 소재가 포함됨: '+day+' / '+key)
    for day,row in index.items():
        if row.get('status')!='prepared':continue
        if separate and (row.get('event_kind') or row.get('festival_exception')):
            raise SubjectCatalogError('일반 월별 달력에 지역 특집이 섞임: '+day)
        month=day[:7];assigned=plan['months'][month];group_id=assigned.get('group_id')
        if not group_id:raise SubjectCatalogError('주제 없이 준비 완료로 표시된 날짜: '+day)
        if row.get('topic_id')!=group_id:raise SubjectCatalogError('날짜와 월의 주제 불일치: '+day)
        render_key=row['subject']['render_key']
        intent=plan['days'][day]
        if render_key!=intent.get('render_key') or row.get('event_kind')!=intent.get('event_kind'):
            raise SubjectCatalogError('계획된 날짜의 소재와 불일치: '+day)
        if row.get('event_kind'):
            if row['event_kind'] not in row['subject'].get('event_kinds',[]):raise SubjectCatalogError('검토되지 않은 행사 예외: '+day)
            festive+=1
        else:
            if render_key not in groups[group_id]['subjects']:raise SubjectCatalogError('그 달 주제와 다른 소재: '+day+' / '+render_key)
            ordinary+=1
    return {'ordinary_days':ordinary,'festival_exception_days':festive,'planned_months':len(owners),'total_months':len(plan['months'])}
