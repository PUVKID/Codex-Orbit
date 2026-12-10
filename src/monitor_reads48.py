"""Reuse unchanged monitor inputs without changing the observation interval."""
from collections import OrderedDict
from copy import deepcopy
from pathlib import Path
import core


def _file_signature(path):
    path=Path(path)
    try:info=path.stat()
    except FileNotFoundError:return (str(path),None)
    return (str(path),info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns,info.st_ctime_ns)


def _title_signature(index_path,cache_path):
    index_path=Path(index_path);cache_path=Path(cache_path)
    databases=sorted(index_path.parent.glob('state_*.sqlite'),key=lambda item:str(item))
    paths=[index_path,cache_path]
    # Committed renames may still be in WAL while the database writer is open.
    for path in databases:paths.extend((path,Path(str(path)+'-wal')))
    return tuple(_file_signature(path) for path in paths)


class MonitorReadCache:
    def __init__(self,max_tails=8):
        if type(max_tails) is not int or not 1<=max_tails<=32:raise ValueError('Invalid tail cache capacity')
        self.max_tails=max_tails;self._tails=OrderedDict();self._titles=None

    def titles(self,index_path,cache_path):
        try:before=_title_signature(index_path,cache_path)
        except OSError:before=None
        if before is not None and self._titles is not None and self._titles[0]==before:
            return deepcopy(self._titles[1])
        errors=[]
        value=core.title_catalog(index_path,cache_path,on_error=errors.append)
        try:after=_title_signature(index_path,cache_path)
        except OSError:after=None
        if before is not None and before==after and not errors:self._titles=(before,deepcopy(value))
        else:self._titles=None
        return value

    def tail(self,path,max_bytes=core.MAX_TEXT_BYTES,max_records=500):
        key=(str(Path(path).absolute()),max_bytes,max_records)
        before=_file_signature(path)
        entry=self._tails.get(key)
        if entry is not None and entry[0]==before:
            self._tails.move_to_end(key)
            return deepcopy(entry[1])
        value=core.read_jsonl_tail(path,max_bytes=max_bytes,max_records=max_records)
        after=_file_signature(path)
        if before==after:
            self._tails[key]=(after,deepcopy(value));self._tails.move_to_end(key)
            while len(self._tails)>self.max_tails:self._tails.popitem(last=False)
        else:self._tails.pop(key,None)
        return value
