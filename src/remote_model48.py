"""Bounded, data-only GPU meshes. No pickle, executable code or filesystem extraction."""
import io,re,zipfile,math
import numpy as np

MAX_BYTES=32*1024*1024
MAX_RAW=128*1024*1024
MAX_PARTS=4096
MAX_VERTICES=4_000_000
MAX_INDICES=12_000_000
FIELDS={'version','identity','vertices','indices','ranges','materials'}

def _identity(value):
    if not isinstance(value,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,200}',value):
        raise ValueError('원격 모형 식별자 오류')
    return value

def encode(identity,parts):
    _identity(identity)
    if not 1<=len(parts)<=MAX_PARTS:raise ValueError('원격 모형 부품 수 오류')
    vertices=[];indices=[];ranges=[];materials=[];vstart=istart=0
    for (v,ix),tint,metal,rough in parts:
        v=np.asarray(v,dtype='f4');ix=np.asarray(ix)
        if ix.dtype.kind not in 'ui' or np.any(ix<0):raise ValueError('원격 모형 인덱스 형식 오류')
        if ix.size and int(ix.max())>0xffffffff:raise ValueError('원격 모형 인덱스 초과')
        vertices.append(v);indices.append(ix.astype('u4'))
        ranges.append((vstart,len(v),istart,len(ix)));materials.append((*tint,metal,rough))
        vstart+=len(v);istart+=len(ix)
    out=io.BytesIO()
    np.savez_compressed(out,version=np.array([1],dtype='u4'),
        identity=np.frombuffer(identity.encode('ascii'),dtype='u1'),
        vertices=np.concatenate(vertices),indices=np.concatenate(indices),
        ranges=np.array(ranges,dtype='u4'),materials=np.array(materials,dtype='f4'))
    raw=out.getvalue();decode(raw,identity)
    return raw

def decode(raw,expected_identity):
    _identity(expected_identity)
    if not isinstance(raw,bytes) or not 1<=len(raw)<=MAX_BYTES:raise ValueError('원격 모형 크기 오류')
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            info=archive.infolist()
            if (len(info)!=len(FIELDS) or {r.filename for r in info}!={f+'.npy' for f in FIELDS}
                    or sum(r.file_size for r in info)>MAX_RAW or any(r.flag_bits&1 for r in info)
                    or any(r.compress_type not in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED) for r in info)):
                raise ValueError('원격 모형 압축 구조 오류')
            limits={'version':1,'identity':200,'vertices':MAX_VERTICES*6,'indices':MAX_INDICES,
                    'ranges':MAX_PARTS*4,'materials':MAX_PARTS*5}
            for entry in info:
                key=entry.filename[:-4]
                with archive.open(entry) as member:
                    version=np.lib.format.read_magic(member)
                    reader={(1,0):np.lib.format.read_array_header_1_0,(2,0):np.lib.format.read_array_header_2_0}.get(version)
                    if reader is None:raise ValueError('지원하지 않는 모형 배열 버전')
                    shape,fortran,dtype=reader(member,max_header_size=10000)
                    expected='float32' if key in ('vertices','materials') else 'uint8' if key=='identity' else 'uint32'
                    if (dtype!=np.dtype(expected) or fortran or not 1<=len(shape)<=2
                            or any(type(n) is not int or n<1 for n in shape)
                            or math.prod(shape)>limits[key]
                            or member.tell()+math.prod(shape)*dtype.itemsize!=entry.file_size):
                        raise ValueError('원격 모형 배열 헤더·크기 오류')
        with np.load(io.BytesIO(raw),allow_pickle=False) as data:
            arrays={k:data[k] for k in FIELDS}
    except (OSError,zipfile.BadZipFile,KeyError,EOFError) as error:
        raise ValueError('원격 모형 자료를 읽을 수 없습니다.') from error
    version=arrays['version'];identity=arrays['identity']
    if version.dtype!=np.dtype('uint32') or version.shape!=(1,) or version[0]!=1:raise ValueError('원격 모형 버전 오류')
    if identity.dtype!=np.dtype('uint8') or identity.ndim!=1 or not 1<=len(identity)<=200:raise ValueError('원격 모형 이름 오류')
    if identity.tobytes()!=expected_identity.encode('ascii'):raise ValueError('다른 소재의 원격 모형')
    v=arrays['vertices'];ix=arrays['indices'];ranges=arrays['ranges'];materials=arrays['materials']
    if v.dtype!=np.dtype('float32') or v.ndim!=2 or v.shape[1]!=6 or not 3<=len(v)<=MAX_VERTICES:
        raise ValueError('원격 모형 정점 오류')
    if ix.dtype!=np.dtype('uint32') or ix.ndim!=1 or not 3<=len(ix)<=MAX_INDICES:raise ValueError('원격 모형 인덱스 오류')
    if ranges.dtype!=np.dtype('uint32') or ranges.ndim!=2 or ranges.shape[1]!=4 or not 1<=len(ranges)<=MAX_PARTS:
        raise ValueError('원격 모형 부품 범위 오류')
    if materials.dtype!=np.dtype('float32') or materials.shape!=(len(ranges),5):raise ValueError('원격 모형 재질 오류')
    if (not np.isfinite(v).all() or not np.isfinite(materials).all() or np.abs(v[:,:3]).max()>512
            or np.abs(v[:,3:]).max()>2 or np.any(np.sum(v[:,3:]*v[:,3:],axis=1)<1e-12)
            or np.any(materials<0) or np.any(materials>1)):
        raise ValueError('원격 모형의 유한한 좌표·재질 범위 오류')
    result=[];vend=iend=0
    for row,material in zip(ranges,materials):
        vs,vc,is_,ic=map(int,row)
        if vs!=vend or is_!=iend or vc<3 or ic<3 or ic%3 or vs+vc>len(v) or is_+ic>len(ix):
            raise ValueError('원격 모형의 연속 부품 범위 오류')
        local=ix[is_:is_+ic]
        if int(local.max())>=vc:raise ValueError('원격 모형 삼각형 범위 오류')
        vertices=v[vs:vs+vc];vertices.flags.writeable=False;local.flags.writeable=False
        result.append(((vertices,local),tuple(float(x) for x in material[:3]),float(material[3]),float(material[4])))
        vend=vs+vc;iend=is_+ic
    if vend!=len(v) or iend!=len(ix):raise ValueError('사용하지 않는 원격 모형 자료')
    return result
