"""Plan immutable artwork uploads, then switch the manifest after verified downloads.

This module never acquires credentials or marks a planned upload as completed.
The caller supplies actual Drive upload and anonymous-download receipts.
"""
from pathlib import Path
from copy import deepcopy
import hashlib,json,re

from design_sync47 import valid_month,validate_manifest,verify_package,drive_url,fetch,MAX_PACK

def sha(raw):return hashlib.sha256(raw).hexdigest()
def encoded(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')

def _protected_ids(manifest):
    return {row['file_id'] for row in manifest['months'].values()}.union(
        manifest.get('countries',{}).values(),manifest.get('cities',{}).values())

def _package_path(root,relative):
    root=Path(root).resolve()
    path=(root/relative).resolve()
    if not path.is_relative_to(root) or path.suffix.lower()!='.zip' or not path.is_file():
        raise ValueError('월별 그림 묶음 경로를 확인해 주세요.')
    return path

def prepare(root,catalog,previous,inventory,hold_dates=()):
    """Produce private upload instructions; existing country/city channels survive."""
    if not isinstance(catalog.get('monthly_packages'),dict) or not catalog['monthly_packages']:
        raise ValueError('배포할 월별 그림 묶음이 아직 없습니다.')
    if previous is not None:validate_manifest(previous)
    base=deepcopy(previous) if previous is not None else {'schema_version':1,'revision':1,'months':{},'countries':{},'cities':{}}
    protected=sorted(_protected_ids(base))
    by_name={}
    for row in inventory:
        name=row.get('name')
        if not name or row.get('trashed'):continue
        by_name.setdefault(name,[]).append(row)
    actions=[]
    for month,entry in sorted(catalog['monthly_packages'].items()):
        if not valid_month(month):raise ValueError('지원 범위 밖의 연월입니다.')
        path=_package_path(root,entry['path']);raw=path.read_bytes()
        if sha(raw)!=entry['sha256'] or len(raw)!=entry['bytes']:
            raise ValueError('그림 묶음과 제작 기록이 다릅니다: '+month)
        metadata=verify_package(raw,month)
        held=set(metadata['dates']).union(metadata.get('specials',{})).intersection(hold_dates)
        if held:raise ValueError('공개 검토가 남은 날짜가 있습니다: '+', '.join(sorted(held)))
        if len(metadata['dates'])!=entry['ordinary_dates'] or len(metadata.get('specials',{}))!=entry['special_dates']:
            raise ValueError('그림 날짜 수량과 제작 기록이 다릅니다: '+month)
        # Every content change gets a distinct file; the known-good previous file remains.
        name=month+'.'+entry['sha256']+'.zip'
        old=base['months'].get(month)
        if old and old['sha256']==entry['sha256'] and old['bytes']==entry['bytes']:
            action='retain';identity=old['file_id']
        elif name in by_name:
            matches={row['id']:row for row in by_name[name]}
            if len(matches)!=1:raise ValueError('같은 그림 묶음 이름의 Drive 파일이 여러 개입니다: '+name)
            identity=next(iter(matches));drive_url(identity);action='verify_existing'
            if identity in protected:raise ValueError('기존 배포 파일을 덮어쓸 수 없습니다. 새 파일로 올려 주세요.')
        else:identity=None;action='upload'
        actions.append({'month':month,'action':action,'file_name':name,'file_id':identity,
                        'local_path':str(path),'sha256':entry['sha256'],'bytes':entry['bytes'],
                        'protected_file_ids':protected})
    plan={'schema_version':1,'base':base,'base_sha256':sha(encoded(base)),
          'actions':actions,'new_remote_manifest_written':False}
    plan['plan_sha256']=sha(encoded(plan))
    return plan

def finalize(plan,receipts,current_manifest):
    """Keep the old public manifest unless every changed pack is publicly readable."""
    unsealed={k:v for k,v in plan.items() if k!='plan_sha256'}
    if sha(encoded(unsealed))!=plan['plan_sha256']:raise ValueError('게시 계획이 바뀌었습니다. 다시 준비해 주세요.')
    if sha(encoded(plan['base']))!=plan['base_sha256']:raise ValueError('게시 기준 기록이 바뀌었습니다.')
    current=current_manifest if current_manifest is not None else {'schema_version':1,'revision':1,'months':{},'countries':{},'cities':{}}
    if sha(encoded(current))!=plan['base_sha256']:
        raise ValueError('다른 게시자가 배포 목록을 갱신했습니다. 새 목록으로 다시 준비해 주세요.')
    verified={}
    for row in receipts:
        if row['month'] in verified:raise ValueError('다운로드 확인 기록이 중복됐습니다.')
        verified[row['month']]=row
    expected={row['month'] for row in plan['actions'] if row['action']!='retain'}
    if set(verified)!=expected:raise ValueError('아직 다운로드 확인이 끝나지 않은 묶음이 있습니다.')
    result=deepcopy(plan['base'])
    for action in plan['actions']:
        path=Path(action['local_path'])
        if not path.is_file() or path.stat().st_size!=action['bytes'] or sha(path.read_bytes())!=action['sha256']:
            raise ValueError('준비 이후 원본 그림 묶음이 바뀌었습니다: '+action['month'])
        if action['action']=='retain':continue
        row=verified[action['month']];drive_url(row['file_id'])
        if row['file_id'] in _protected_ids(plan['base']):
            raise ValueError('기존 배포 파일을 덮어쓸 수 없습니다. 새 파일로 올려 주세요.')
        if (row.get('public_download_verified') is not True or row['sha256']!=action['sha256']
                or row['bytes']!=action['bytes'] or row.get('file_name')!=action['file_name']
                or action['file_id'] is not None and action['file_id']!=row['file_id']):
            raise ValueError('실제 공개 다운로드 결과가 그림 묶음과 다릅니다: '+action['month'])
        result['months'][action['month']]={k:row[k] for k in ('file_id','sha256','bytes')}
    if result['months']!=plan['base']['months']:result['revision']+=1
    return validate_manifest(result)

def verify_uploaded(action,remote,download=fetch):
    """Issue a receipt only after a real anonymous download matches the local pack."""
    identity=remote['id'];drive_url(identity)
    if action['action']!='retain' and identity in action.get('protected_file_ids',[]):
        raise ValueError('기존 배포 파일을 덮어쓸 수 없습니다. 새 파일로 올려 주세요.')
    if remote.get('name')!=action['file_name']:raise ValueError('업로드한 파일 이름이 계획과 다릅니다.')
    if action['file_id'] is not None and identity!=action['file_id']:
        raise ValueError('기존 파일 ID가 달라졌습니다.')
    raw=download(identity,MAX_PACK)
    if len(raw)!=action['bytes'] or sha(raw)!=action['sha256']:
        raise ValueError('로그인 없는 다운로드 결과가 원본과 다릅니다.')
    verify_package(raw,action['month'])
    return {'month':action['month'],'file_id':identity,'file_name':remote['name'],
            'bytes':len(raw),'sha256':sha(raw),'public_download_verified':True}

def verify_manifest(identity,expected,download=fetch):
    drive_url(identity)
    raw=download(identity,1024*1024);observed=validate_manifest(json.loads(raw))
    if encoded(observed)!=encoded(expected):raise ValueError('공개 배포 목록이 게시 결과와 다릅니다.')
    return {'manifest_file_id':identity,'public_download_verified':True,
            'revision':observed['revision'],'downloaded_sha256':sha(raw)}

def write_atomic(path,manifest):
    validate_manifest(manifest)
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_suffix(path.suffix+'.tmp')
    temporary.write_bytes(encoded(manifest));temporary.replace(path)
