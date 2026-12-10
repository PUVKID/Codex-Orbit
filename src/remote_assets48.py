"""Validation shared by monthly artwork packages and the GPU data boundary."""
import hashlib,re
from pathlib import Path
from remote_model48 import decode,MAX_BYTES

CATEGORIES=('모형','음식','꽃','잎','열매','특집')

def rendering_category(native_category):
    """Map the catalog's instrument taxonomy to its unchanged opaque shader path."""
    if native_category=='악기':return '모형'
    if native_category in CATEGORIES:return native_category
    raise ValueError('Unsupported native artwork rendering category')

def validate_model_descriptor(value):
    if (not isinstance(value,dict) or set(value)!={'file','sha256','bytes','category'}
            or not isinstance(value['file'],str) or not re.fullmatch(r'[A-Za-z0-9_-]+\.npz',value['file'])
            or not isinstance(value['sha256'],str) or not re.fullmatch(r'[a-f0-9]{64}',value['sha256'])
            or type(value['bytes']) is not int or not 1<=value['bytes']<=MAX_BYTES
            or value['category'] not in CATEGORIES):
        raise ValueError('원격 모형 배포 항목 오류')
    return value

def validate_model_bytes(raw,descriptor,identity):
    validate_model_descriptor(descriptor)
    if len(raw)!=descriptor['bytes'] or hashlib.sha256(raw).hexdigest()!=descriptor['sha256']:
        raise ValueError('원격 모형 크기·해시 불일치')
    return decode(raw,identity)

def load_gpu_model(descriptor):
    if not isinstance(descriptor,dict) or set(descriptor)!={'path','identity','model'}:
        raise ValueError('GPU 원격 모형 문맥 오류')
    path=descriptor['path'];identity=descriptor['identity'];model=validate_model_descriptor(descriptor['model'])
    if (not isinstance(path,str) or len(path)>4096 or not Path(path).is_absolute()
            or Path(path).name!=model['sha256']+'.npz'):
        raise ValueError('GPU 원격 모형 캐시 경로 오류')
    with Path(path).open('rb') as source:raw=source.read(MAX_BYTES+1)
    validate_model_bytes(raw,model,identity)
    return raw,identity,model['category']
