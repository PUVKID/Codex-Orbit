"""오프라인 배포 가능한 실제 입체 픽셀 메시 로더. 후보와 검토 완료를 구분합니다."""
from pathlib import Path
from functools import lru_cache
import sys,json,hashlib,re,zipfile
from calendar_catalog import ObjectSpec

def root():
    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'

@lru_cache(maxsize=1)
def models():
    path=root()/'external-models.json'
    if not path.exists():return {}
    if path.stat().st_size>24*1024*1024:raise ValueError('외부 소재 사전 크기 상한 초과')
    value=json.loads(path.read_bytes())
    if value.get('schema_version')!=1 or not isinstance(value.get('models'),dict):raise ValueError('외부 소재 사전 버전 오류')
    return value['models']

def record(key,require_reviewed=False):
    if not re.fullmatch(r'external46_[a-z][a-z0-9_]{0,100}',key):raise KeyError(key)
    row=models()[key]
    if require_reviewed and row.get('subject_reviewed') is not True:raise ValueError('소재·실제 그림 검토 미완료: '+key)
    if row.get('license') not in ('CC0-1.0','CC-BY-4.0'):raise ValueError('배포 조건이 지원되지 않는 소재')
    if not row.get('author') or not str(row.get('source_url','')).startswith('https://'):raise ValueError('원본 출처 누락')
    if not re.fullmatch(r'[a-z][a-z0-9_]{0,100}',row.get('material_key','')):raise ValueError('정규 소재 식별자 오류')
    return row

def subject_for_id(key):
    row=record(key)
    return ObjectSpec(key,row['name'],'외부 입체 픽셀','asset46_'+key,'#CCD7D1',1,1,24,30,row['name'])

@lru_cache(maxsize=2)
def load_geometry(key):
    import numpy as np
    row=record(key)
    base=root().resolve();raw=base/row['file'];path=raw.resolve()
    if not path.is_relative_to(base) or raw.is_symlink() or path.suffix!='.npz':raise ValueError('메시 경로 범위 오류')
    if path.stat().st_size>32*1024*1024:raise ValueError('메시 압축 파일 상한 초과')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('메시 해시 불일치')
    with zipfile.ZipFile(path) as archive:
        if sum(x.file_size for x in archive.infolist())>96*1024*1024:raise ValueError('메시 해제 크기 상한 초과')
    parts=[];total=0
    with np.load(path,allow_pickle=False) as values:
        if values['format_version'].tolist()!=[1]:raise ValueError('메시 파일 버전 오류')
        count=values['part_count'].tolist()[0]
        if not 1<=count<=64:raise ValueError('메시 부품 수 상한 오류')
        for index in range(count):
            v=values[f'v{index}'];ix=values[f'i{index}'];color=values[f'c{index}']
            if v.dtype!=np.dtype('f4') or v.ndim!=2 or v.shape[1]!=6 or not len(v) or not np.isfinite(v).all():raise ValueError('메시 정점 오류')
            if ix.dtype!=np.dtype('u4') or ix.ndim!=1 or not len(ix) or len(ix)%3 or int(ix.max())>=len(v):raise ValueError('삼각형 인덱스 오류')
            if color.shape!=(3,) or not np.isfinite(color).all() or (color<0).any() or (color>1).any():raise ValueError('표면 색 오류')
            if (np.linalg.norm(v[:,3:],axis=1)<.5).any():raise ValueError('표면 법선 오류')
            total+=len(v)
            if total>1500000:raise ValueError('정점 수 상한 초과')
            v.setflags(write=False);ix.setflags(write=False)
            parts.append(((v,ix),tuple(float(x) for x in color),0.,.7))
    return tuple(parts)
