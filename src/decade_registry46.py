"""독립 제작 묶음의 연결. 실제 모형이 없는 날짜를 만들어내지 않습니다."""
from dataclasses import replace
from subject_names46 import display_name
import importlib
import hashlib,json,re,sys
from pathlib import Path
from functools import lru_cache

MODULES=('decade_botanical46','decade_nature46','decade_objects46')

def batch_manifest():
    root=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))
    path=root/'assets/daily-subjects/production-batches.json'
    if not path.exists():return []
    data=json.loads(path.read_bytes())
    if data.get('schema_version')!=1:raise ValueError('제작 묶음 버전 오류')
    seen=set();result=[]
    for row in data.get('modules',[]):
        name=row['module']
        if not re.fullmatch(r'decade_(botanical|nature|objects)_b[0-9]{2,4}_46',name) or name in seen:raise ValueError('제작 묶음 이름 오류: '+name)
        if not row.get('ready_keys') or len(row['ready_keys'])!=len(set(row['ready_keys'])):raise ValueError('제작 준비 목록 오류: '+name)
        seen.add(name);result.append(row)
    return result

@lru_cache(maxsize=1)
def modules():
    result=[]
    additional=batch_manifest()
    for name in (*MODULES,*(row['module'] for row in additional)):
        try:module=importlib.import_module(name)
        except ModuleNotFoundError as error:
            if error.name==name:continue
            raise
        result.append(module)
        if name not in MODULES:
            row=next(row for row in additional if row['module']==name)
            if set(module.SUBJECTS)!=set(row['ready_keys']):raise ValueError('공개한 모형과 준비 목록 불일치: '+name)
            # 배포본은 소스 대신 번들 모듈을 사용하며 빌드 때 같은 목록을 수집합니다.
            if not getattr(sys,'frozen',False) and hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()!=row['source_sha256']:
                raise ValueError('준비 확인 뒤 제작 묶음이 변경됨: '+name)
    return tuple(result)

def subjects():
    result={}
    for module in modules():
        for key,spec in module.SUBJECTS.items():
            if key in result:raise ValueError('제작 묶음 사이의 소재 ID 중복: '+key)
            if key!=spec.key or not spec.recipe.startswith(module.__name__.removesuffix('46').rstrip('_')+'_'):
                raise ValueError('제작 묶음의 모형 식별 불일치: '+key)
            result[key]=replace(spec,name=display_name(key,spec.name))
    return result

def subject_for_id(key):
    for module in modules():
        if key in module.SUBJECTS:
            spec=module.SUBJECTS[key];return replace(spec,name=display_name(key,spec.name))
    raise KeyError(key)

def geometry(spec,color):
    for module in modules():
        if spec.key in module.SUBJECTS:return module.geometry(spec,color)
    raise KeyError(spec.key)

def metadata(key):
    for module in modules():
        if key in module.SUBJECTS:
            source_info=getattr(module,'SOURCE_INFO',{}).get(key,{})
            # Keep source attribution and declared display adaptations together.
            from art_direction46 import owner
            visual=owner(key)
            source_info=getattr(visual,'SOURCE_INFO',{}).get(key,source_info)
            return {'module':module.__name__,'event_kinds':getattr(module,'EVENT_KINDS',{}).get(key,[]),
                    'theme':getattr(module,'SUBJECT_THEMES',{}).get(key,''),
                    'source_info':source_info}
    raise KeyError(key)
