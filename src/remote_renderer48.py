"""GPU renderer for native artwork and validated, downloaded data meshes."""
from types import SimpleNamespace
import hashlib
import numpy as np
from calendar_renderer import CalendarRenderer,matrices
from remote_model48 import decode

class RemoteRenderer(CalendarRenderer):
    def set_model(self,raw,identity,category='모형'):
        self._assert_thread()
        if category not in ('모형','음식','꽃','잎','열매','특집'):raise ValueError('원격 모형 분류 오류')
        key=(hashlib.sha256(raw).hexdigest(),identity,category)
        if getattr(self,'remote_key',None)==key:return
        parts=decode(raw,identity)
        self.remote_key=None
        self._clear_meshes();self._set_species_texture('__remote_no_atlas__');self.parts=parts
        self.material_specs=[{'enabled':False,'mapping':np.eye(4)} for _ in parts]
        self.remote_subject=SimpleNamespace(key=identity,category=category)
        for (vertices,indices),_,_,_ in self.parts:
            vertex=self.ctx.buffer(vertices.tobytes());self.buffers.append(vertex)
            index=self.ctx.buffer(indices.tobytes());self.buffers.append(index)
            self.vaos.append(self.ctx.vertex_array(self.program,[(vertex,'3f 3f','in_position','in_normal')],index))
        self.remote_key=key

    def _draw(self,value,elapsed,country='KR',city_ref=None):
        self._assert_thread()
        if not getattr(self,'remote_key',None):return super()._draw(value,elapsed,country,city_ref)
        self._draw_prepared(matrices(elapsed),self.remote_subject)

    def clear_model(self):
        self._assert_thread()
        if getattr(self,'remote_key',None):
            self.remote_key=None;self._clear_meshes()

    def render_observatory(self,scene,elapsed=0):
        self.clear_model()
        return super().render_observatory(scene,elapsed)
