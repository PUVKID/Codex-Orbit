"""Validation shared by monthly artwork packages and the GPU data boundary."""
import ctypes
import hashlib
import re
import uuid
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

MAPPING_PREFIX = "Local\\CodexOrbitArtwork-"
MAPPING_NAME = re.compile(re.escape(MAPPING_PREFIX) + r"[a-f0-9]{32}")
PAGE_READWRITE = 4
FILE_MAP_READ = 4
FILE_MAP_WRITE = 2


class GpuModelMapping:
    """A current-user Windows memory section held by the GPU parent."""

    def __init__(self, raw, identity, model):
        from calendar_gpu_windows import kernel, require, UserSecurity

        validate_model_descriptor(model)
        if type(raw) is not bytes or len(raw) != model["bytes"] or hashlib.sha256(raw).hexdigest() != model["sha256"]:
            raise ValueError("GPU 원격 모형 크기·해시 불일치")
        self.kernel = kernel()
        self.name = MAPPING_PREFIX + uuid.uuid4().hex
        self.key = (model["sha256"], identity, model["category"])
        self.descriptor = {"mapping": self.name, "identity": identity, "model": model}
        self.handle = None
        security = UserSecurity(self.kernel)
        try:
            self.handle = require(self.kernel.CreateFileMappingW(
                ctypes.c_void_p(-1), ctypes.byref(security.attributes), PAGE_READWRITE, 0, len(raw), self.name,
            ), "GPU 원격 모형 공유 매핑을 만들 수 없습니다.")
            if ctypes.get_last_error() == 183:
                raise OSError("GPU 원격 모형 공유 매핑 이름 충돌")
            view = require(self.kernel.MapViewOfFile(self.handle, FILE_MAP_WRITE, 0, 0, len(raw)),
                           "GPU 원격 모형 공유 매핑을 연결할 수 없습니다.")
            try:
                ctypes.memmove(view, raw, len(raw))
            finally:
                require(self.kernel.UnmapViewOfFile(view), "GPU 원격 모형 공유 매핑을 분리할 수 없습니다.")
        except BaseException:
            self.close()
            raise
        finally:
            security.close()

    def close(self):
        if self.handle is not None:
            handle, self.handle = self.handle, None
            self.kernel.CloseHandle(handle)


def load_gpu_model(descriptor):
    from calendar_gpu_windows import kernel, require

    if not isinstance(descriptor, dict) or set(descriptor) != {"mapping", "identity", "model"}:
        raise ValueError("GPU 원격 모형 문맥 오류")
    name = descriptor["mapping"]
    identity = descriptor["identity"]
    model = validate_model_descriptor(descriptor["model"])
    if not isinstance(name, str) or not MAPPING_NAME.fullmatch(name):
        raise ValueError("GPU 원격 모형 공유 매핑 이름 오류")
    api = kernel()
    handle = require(api.OpenFileMappingW(FILE_MAP_READ, False, name), "GPU 원격 모형 공유 매핑을 열 수 없습니다.")
    try:
        size = model["bytes"]
        view = require(api.MapViewOfFile(handle, FILE_MAP_READ, 0, 0, size),
                       "GPU 원격 모형 공유 매핑을 읽을 수 없습니다.")
        try:
            raw = ctypes.string_at(view, size)
        finally:
            require(api.UnmapViewOfFile(view), "GPU 원격 모형 공유 매핑을 분리할 수 없습니다.")
    finally:
        require(api.CloseHandle(handle), "GPU 원격 모형 공유 매핑을 닫을 수 없습니다.")
    validate_model_bytes(raw, model, identity)
    return raw, identity, model["category"]
