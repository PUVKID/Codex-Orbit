# Full comparison

[Index](README.md) · [Previous](part-039.md) · [Next](part-041.md)

```diff
+            except (OSError,ValueError,KeyError,zipfile.BadZipFile):continue
+
+    def _load(self,row):
+        month=row['month'];digest=row['sha256']
+        if not re.fullmatch('[a-f0-9]{64}',digest):raise ValueError('캐시 해시 오류')
+        path=self.root/(digest+'.zip');raw=path.read_bytes()
+        if hashlib.sha256(raw).hexdigest()!=digest:raise ValueError('캐시 손상')
+        meta=verify_package(raw,month)
+        scope=row.get('scope','');key=month+scope
+        if scope and not re.fullmatch(r'@[A-Z]{2}(?:@(?:g[1-9][0-9]*|Q[1-9][0-9]*))?',scope):raise ValueError('지역 캐시 형식 오류')
+        with self.lock:self.packages[key]=(meta,path,digest)
+
+    def refresh(self,month):
+        with self.lock:country=self.wanted_country;city=self.wanted_city
+        identity=self.config.get('manifest_file_id')
+        if not identity:return {'state':'not_published','message':'디자인 배포 연결 준비 중'}
+        manifest=validate_manifest(json.loads(self.download(identity,2*1024*1024)))
+        results=[self._refresh_pack(manifest,month,'')]
+        country_id=manifest.get('countries',{}).get(country)
+        if country_id:
+            local=validate_manifest(json.loads(self.download(country_id,8*1024*1024)))
+            if local.get('country_code')!=country:raise ValueError('다른 국가의 배포 목록')
+            results.append(self._refresh_pack(local,month,'@'+country))
+            city_id=local.get('cities',{}).get(city)
+            if city_id:
+                urban=validate_manifest(json.loads(self.download(city_id,2*1024*1024)))
+                if urban.get('country_code')!=country or urban.get('city_id')!=city:raise ValueError('다른 도시의 배포 목록')
+                results.append(self._refresh_pack(urban,month,'@'+country+'@'+city))
+        return next((r for r in results if r['state']=='updated'),next((r for r in reversed(results) if r['state']=='current'),results[0]))
+
+    def _refresh_pack(self,manifest,month,scope):
+        row=manifest['months'].get(month)
+        if row is None:return {'state':'not_prepared','month':month}
+        with self.lock:current=self.packages.get(month+scope)
+        if current and current[2]==row['sha256']:return {'state':'current','month':month}
+        raw=self.download(row['file_id'],MAX_PACK)
+        if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:raise ValueError('디자인 크기·해시 불일치')
+        verify_package(raw,month)
+        target=self.root/(row['sha256']+'.zip');temporary=target.with_suffix('.tmp')
+        temporary.write_bytes(raw);os.replace(temporary,target)
+        record={'month':month,'scope':scope,'sha256':row['sha256'],'revision':manifest['revision']}
+        marker=self.root/(month+scope+'.active.json');temp=marker.with_suffix('.tmp');temp.write_text(json.dumps(record),encoding='utf-8');os.replace(temp,marker)
+        self._load(record)
+        decoded_frames.cache_clear();self.changed.emit()
+        return {'state':'updated','month':month,'revision':manifest['revision']}
+
+    def start(self):
+        if self.thread and self.thread.is_alive():return
+        self.thread=threading.Thread(target=self._run,name='orbit-design-sync47',daemon=True);self.thread.start()
+
+    def _run(self):
+        while not self.stop_event.is_set():
+            self.wake_event.clear()
+            try:
+                month=self.wanted_month or date.today().isoformat()[:7]
+                result=self.refresh(month);self.status.emit(result)
+            except Exception as error:
+                if not self.stop_event.is_set():self.status.emit({'state':'offline','message':'마지막 정상 디자인을 사용합니다.','detail':type(error).__name__})
+            if not self.stop_event.is_set() and time.monotonic()-self.last_app_check>=21600:
+                self.last_app_check=time.monotonic()
+                try:
+                    from safe_update import SafeUpdater
+                    from update_widgets import VERSION
+                    result=SafeUpdater(self.root.parent).check(VERSION)
+                    if not self.stop_event.is_set():self.status.emit({'state':'app_update','result':result})
+                except Exception as error:
+                    if not self.stop_event.is_set():self.status.emit({'state':'app_update_offline','detail':type(error).__name__})
+            self.wake_event.wait(max(15,min(300,int(self.config.get('poll_seconds',15)))))
+
+    def request_region(self,month,country,city):
+        with self.lock:
+            changed=(month,country,city)!=(self.wanted_month,self.wanted_country,self.wanted_city)
+            self.wanted_month,self.wanted_country,self.wanted_city=month,country,city
+        if changed:self.wake_event.set()
+
+    def close(self):self.stop_event.set();self.wake_event.set()
+
+def install(service):
+    global _active
+    _active=service
+
+def enabled():return _active is not None
+
+def remote_record(day,country,city_ref=None):
+    if _active is None:return None
+    from regional_calendar46 import get_mode,selection,same_city
+    month=day.isoformat()[:7];city=region_city(city_ref) if get_mode() in ('city','auto') else None
+    _active.request_region(month,country,city)
+    with _active.lock:
+        packages=[_active.packages[k] for k in [month+'@'+country+'@'+str(city),month+'@'+country,month] if k in _active.packages]
+    if not packages:return None
+    if get_mode()!='monthly':
+        decision=selection(day,country,city_ref)
+        for meta,path,digest in packages:
+            special=meta.get('specials',{}).get(day.isoformat())
+            city_matches=bool(special) and (not special.get('city_ref') or same_city(special['city_ref'],city_ref))
+            if get_mode()=='country' and special and special.get('city_ref'):city_matches=False
+            if get_mode()=='city':city_matches=bool(special and same_city(special.get('city_ref'),city_ref))
+            if special and city_matches and country in special.get('eligible_countries',[]) and decision.get('kind')==special.get('event_kind'):return special,path,digest
+        if decision['status']!='monthly':return None
+    for meta,path,digest in packages:
+        row=meta['dates'].get(day.isoformat())
+        if row:return row,path,digest
+    return None
+
+def remote_design(day,country,city_ref=None):
+    found=remote_record(day,country,city_ref)
+    if not found:return None
+    row,path,digest=found
+    from calendar_art import Design,_seed_for_date
+    from design_names48 import display_subject_name
+    title=display_subject_name(row['render_key'],row['name'],row.get('name_localizations'))
+    return Design(day,title,row['theme'],'drive:'+digest+':'+day.isoformat()+':'+_row_digest(row),'#91d8b4',_seed_for_date(day),day.day-1,0.,row['render_key'],'','','','배포된 날짜별 회전 모션','cloud3d' if row.get('model') else 'cloud')
+
+def _row_digest(row):
+    return hashlib.sha256(json.dumps(row,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
+
+def _selected_row(meta,day,selection_digest):
+    return next(row for row in (meta['dates'].get(day),meta.get('specials',{}).get(day)) if row and _row_digest(row)==selection_digest)
+
+@lru_cache(maxsize=8)
+def _materialize_model(path,digest,day,identity,selection_digest):
+    from remote_assets48 import validate_model_bytes
+    with zipfile.ZipFile(path) as archive:
+        meta=json.loads(archive.read('calendar.json'))
+        row=_selected_row(meta,day,selection_digest)
+        model=row['model'];raw=archive.read(model['file'])
+    validate_model_bytes(raw,model,identity)
+    target=Path(path).parent/(model['sha256']+'.npz')
+    temporary=target.with_suffix('.tmp');temporary.write_bytes(raw);os.replace(temporary,target)
+    return {'path':str(target.resolve()),'identity':identity,'model':model}
+
+def remote_model_descriptor(design):
+    if _active is None or design.artwork_state!='cloud3d':return None
+    digest=design.key.split(':')[1];path=_active.root/(digest+'.zip')
+    # Content-addressed model is materialized once, never read or hashed per frame.
+    return _materialize_model(str(path),digest,design.date.isoformat(),design.object_id,design.key.split(':')[3])
+
+@lru_cache(maxsize=2)
+def decoded_frames(path,gif,digest):
+    from PIL import Image
+    result=[];ends=[];total=0
+    with zipfile.ZipFile(path) as archive,Image.open(io.BytesIO(archive.read(gif))) as image:
+        for n in range(24):
+            image.seek(n);rgba=image.convert('RGBA');raw=rgba.tobytes()
+            result.append(QImage(raw,rgba.width,rgba.height,rgba.width*4,QImage.Format.Format_RGBA8888).copy())
+            # GIF timing belongs to the artwork, including unequal frame delays.
+            total+=max(10,int(image.info.get('duration',100)))
+            ends.append(total)
+    return tuple(result),tuple(ends),total
+
+def timed_frame(animation,elapsed):
+    frames,ends,total=animation
+    return QImage(frames[bisect_right(ends,(elapsed*1000)%total)])
+
+@lru_cache(maxsize=4)
+def package_metadata(path,digest):
+    with zipfile.ZipFile(path) as archive:return json.loads(archive.read('calendar.json'))
+
+def remote_frame(design,elapsed,country):
+    digest=design.key.split(':')[1];path=_active.root/(digest+'.zip')
+    # A painter that began just before a refresh finishes with the same pack.
+    meta=package_metadata(str(path),digest)
+    row=_selected_row(meta,design.date.isoformat(),design.key.split(':')[3])
+    return timed_frame(decoded_frames(str(path),row['gif'],digest),elapsed)
--- before/src/desktop_fit48.py
+++ after/src/desktop_fit48.py
@@ -0,0 +1,16 @@
+"""Fit the complete desktop information before reducing any requested type size."""
+from visuals import desktop_widget_layout
+
+def fit_desktop_layout(width,height,title,available_width,available_height,**options):
+    if any(type(value) is not int or value<=0 for value in (available_width,available_height)):
+        raise ValueError('Invalid desktop work area')
+    width=max(180,min(int(width),max(180,available_width)))
+    candidate=desktop_widget_layout(width,available_height,title,**options)
+    while candidate['minimum_height']>available_height and width<available_width:
+        width=min(available_width,width+32)
+        candidate=desktop_widget_layout(width,available_height,title,**options)
+    height=max(candidate['minimum_height'],min(max(250,int(height)),available_height))
+    layout=desktop_widget_layout(width,height,title,**options)
+    return {'width':width,'height':min(height,available_height),'content_height':height,'layout':layout,
+        'scroll_required':height>available_height,
+        'fits':width<=available_width and height<=available_height}
--- before/src/dessert_structure46.py
+++ after/src/dessert_structure46.py
@@ -0,0 +1,60 @@
+"""Existing desserts rebuilt without shared circular-cake silhouettes."""
+import math
+import numpy as np
+from decade_botanical_b02_46 import _Builder
+from botanical_b05_finalcontrast46 import _finish
+
+def C(h):
+    a=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
+    return tuple(np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4))
+
+COLORS={'baumkuchen':'#D6A456','dobos_torte':'#BE702D',
+        'paris_brest':'#B87B40','halva':'#C9B88C'}
+FEATURES={'baumkuchen':'옆으로 세운 나이테 단면의 바움쿠헨과 잘라낸 호',
+ 'dobos_torte':'스펀지와 초콜릿 크림 단면 위로 솟은 캐러멜 부채 조각',
+ 'paris_brest':'열린 고리 슈와 굽은 프랄린 크림 물결, 비스듬히 얹은 뚜껑',
+ 'halva':'깨 섬유질 결이 드러난 부서진 직육면체 할바와 작은 부스러기'}
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;b=_Builder(color);cream=C('EAD5A6');dark=C('583023');gold=C('C4802C')
+    if k=='baumkuchen':
+        # Upright annular segment, alternating real concentric baked layers.
+        for j in range(12):
+            r=10+j*.95
+            pts=[(r*math.cos(t),r*math.sin(t),z) for z in (-7,7)
+                 for t in np.linspace(-.45,math.pi*1.5,90)]
+            ix=[]
+            for n in range(89):ix += [n,n+1,n+90,n+1,n+91,n+90]
+            b.mesh(pts,ix,cream if j%2 else gold)
+        for z in (-7,7):
+            for j in range(12):
+                r=10+j*.95;b.tube([(r*math.cos(t),r*math.sin(t),z)
+                    for t in np.linspace(-.45,math.pi*1.5,90)],.55,cream if j%2 else gold)
+        b.box((16,-22,11),(18,4,11),cream,angle=.3)
+        for j in range(5):b.tube([(8,-20+j*.7,7),(24,-20+j*.7,14)],.35,gold)
+    elif k=='dobos_torte':
+        triangle=[(-22,-16),(23,-16),(-14,19)]
+        for j in range(11):b.wedge(triangle,1.7,cream if j%2 else dark,y=-16+j*1.7)
+        # Three angled sugar-glass sails, not another closed round cake.
+        for j in range(3):
+            x=-15+j*11;pts=[(x,2.7,-12),(x+9,2.7,-12),(x+8,25-j*3,4)]
+            b.mesh(pts,[0,1,2,2,1,0],C('E4A127'))
+            b.ball((x+4,2.5,-9),(3,2,3),dark)
+        for j in range(14):b.ball((-20+j%5*8,-17,(-1)**j*14),(1,.6,1.3),gold)
+    elif k=='paris_brest':
+        arc=np.linspace(-.25,math.pi*1.65,95)
+        b.tube([(22*math.cos(t),-13,16*math.sin(t)) for t in arc],4.5,C('95602C'))
+        for j,t in enumerate(np.linspace(-.2,math.pi*1.6,29)):
+            b.ball((22*math.cos(t),-6+math.sin(j*1.5),16*math.sin(t)),(3,5,3),C('C8A174'))
+        b.tube([(22*math.cos(t),8+6*math.cos(t),16*math.sin(t)-5) for t in arc],4,C('D69B54'))
+        for j,t in enumerate(np.linspace(0,math.pi*1.5,24)):
+            b.ball((22*math.cos(t),11+6*math.cos(t),16*math.sin(t)-5),(1.8,.4,.8),cream)
+    else:
+        b.wedge([(-25,-13),(7,-13),(10,12),(-24,15)],22,C('D5C49A'),y=-18)
+        b.box((20,-13,7),(12,10,14),C('BCA675'),angle=.45)
+        for j in range(47):
+            x=-23+(j%12)*2;z=-11+(j//12)*7
+            b.tube([(x,-6.8,z),(x+2,-6.6,z+2),(x+4,-6.8,z+1)],.28,cream if j%3 else C('8D7851'))
+        for j in range(13):
+            t=j*2.399;b.ball((20+7*math.cos(t),-18,12*math.sin(t)),(.7+j%3,.6,1),C('C7B17E'))
+    return _finish(b)
--- before/src/emoji_widgets47.py
+++ after/src/emoji_widgets47.py
@@ -0,0 +1,120 @@
+"""Bundled Unicode emoji images, independent of operating-system emoji fonts."""
+from pathlib import Path
+from functools import lru_cache
+import json,sys,html,re
+from PySide6.QtCore import Qt,QEvent
+from PySide6.QtWidgets import QLabel,QTextEdit,QApplication
+from PySide6.QtGui import QTextCursor,QTextImageFormat,QTextFormat
+
+@lru_cache(maxsize=1)
+def catalog():
+    folder=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/emoji17'
+    data=json.loads((folder/'index.json').read_bytes());trie={}
+    for sequence,name in data['sequences'].items():
+        node=trie
+        for character in sequence:node=node.setdefault(character,{})
+        node[None]=(folder/name).as_uri()
+    return trie
+
+def emoji_html(text,size=20,rich=False):
+    """Longest Unicode sequence first: ZWJ, flags and skin tones stay together."""
+    trie=catalog();replaced=0
+    def segment(value):
+        nonlocal replaced
+        result=[];i=0;plain=[]
+        def flush():
+            if plain:result.append(html.escape(''.join(plain)).replace('\n','<br>'));plain.clear()
+        while i<len(value):
+            node=trie;j=i;best=None
+            while j<len(value) and value[j] in node:
+                node=node[value[j]];j+=1
+                if None in node:best=(j,node[None])
+            if best:
+                end,url=best
+                # Explicit text presentation is not an emoji request.
+                if end<len(value) and value[end]=='\ufe0e':plain.extend(value[i:end+1]);i=end+1;continue
+                flush();original=value[i:end]
+                result.append(f'<img src="{url}" width="{size}" height="{size}" alt="{html.escape(original,quote=True)}" style="vertical-align:middle">')
+                replaced+=1;i=end
+            else:plain.append(value[i]);i+=1
+        flush();return ''.join(result)
+    if rich:
+        # Existing trusted application markup is retained. Text is decoded once.
+        parts=re.split(r'(<[^>]*>)',text)
+        output=''.join(part if part.startswith('<') else segment(html.unescape(part)) for part in parts)
+    else:output=segment(text)
+    return output,replaced
+
+class EmojiLabel(QLabel):
+    def __init__(self,*args,**kwargs):
+        self._emoji_ready=False;self._source='';self._source_format=Qt.TextFormat.AutoText;self._has_picture=False
+        super().__init__(*args,**kwargs)
+        self._source=super().text();self._emoji_ready=True;self._render()
+
+    def text(self):return self._source if self._emoji_ready else super().text()
+
+    def setText(self,text):
+        self._source=str(text);self._has_picture=False
+        if self._emoji_ready:self._render()
+        else:super().setText(text)
+
+    def setTextFormat(self,value):
+        self._source_format=value
+        if self._emoji_ready:self._render()
+        else:super().setTextFormat(value)
+
+    def _render(self):
+        if self._has_picture:return
+        rich=self._source_format==Qt.TextFormat.RichText or (self._source_format==Qt.TextFormat.AutoText and bool(re.search(r'<(?:b|p|span|div|br|small|strong)\b',self._source)))
+        rendered,count=emoji_html(self._source,max(14,self.fontMetrics().height()),rich)
+        super().setTextFormat(Qt.TextFormat.RichText if count else self._source_format)
+        super().setText(rendered if count else self._source)
+
+    def changeEvent(self,event):
+        super().changeEvent(event)
+        if self._emoji_ready and event.type()==QEvent.Type.FontChange:self._render()
+
+    def setPixmap(self,pixmap):
+        self._source='';self._has_picture=True;super().setPixmap(pixmap)
+
+    def clear(self):
+        self._source='';self._has_picture=False;super().clear()
+
+
+class EmojiTextEdit(QTextEdit):
+    """Expandable plain-text explanations with image emoji and exact text copying."""
+    def setPlainText(self,text):
+        text=str(text);self.clear();cursor=self.textCursor();trie=catalog();i=0;plain=[]
+        def flush():
+            if plain:cursor.insertText(''.join(plain));plain.clear()
+        while i<len(text):
+            node=trie;j=i;best=None
+            while j<len(text) and text[j] in node:
+                node=node[text[j]];j+=1
+                if None in node:best=(j,node[None])
+            if best and not (best[0]<len(text) and text[best[0]]=='\ufe0e'):
+                flush();end,url=best;image=QTextImageFormat();image.setName(url)
+                image.setWidth(max(14,self.fontMetrics().height()));image.setHeight(max(14,self.fontMetrics().height()))
+                image.setProperty(QTextFormat.Property.UserProperty,text[i:end]);cursor.insertImage(image);i=end
+            else:plain.append(text[i]);i+=1
+        flush();cursor.movePosition(QTextCursor.MoveOperation.Start);self.setTextCursor(cursor)
+
+    def _plain_range(self,start,end):
+        result=[];cursor=QTextCursor(self.document());cursor.setPosition(start)
+        while cursor.position()<end:
+            before=cursor.position();cursor.movePosition(QTextCursor.MoveOperation.NextCharacter,QTextCursor.MoveMode.KeepAnchor)
+            if cursor.position()==before:break
+            value=cursor.selectedText().replace('\u2029','\n')
+            if value=='\ufffc':value=cursor.charFormat().property(QTextFormat.Property.UserProperty) or value
+            result.append(value);cursor.clearSelection()
+        return ''.join(result)
+
+    def toPlainText(self):return self._plain_range(0,self.document().characterCount()-1)
+
+    def copy(self):
+        cursor=self.textCursor()
+        if cursor.hasSelection():QApplication.clipboard().setText(self._plain_range(cursor.selectionStart(),cursor.selectionEnd()))
+
+    def appendPlainText(self,text):self.setPlainText(self.toPlainText()+'\n'+str(text))
+
+    def setMaximumBlockCount(self,count):self.document().setMaximumBlockCount(count)
--- before/src/external_subjects46.py
+++ after/src/external_subjects46.py
@@ -0,0 +1,57 @@
+"""오프라인 배포 가능한 실제 입체 픽셀 메시 로더. 후보와 검토 완료를 구분합니다."""
+from pathlib import Path
+from functools import lru_cache
+import sys,json,hashlib,re,zipfile
+from calendar_catalog import ObjectSpec
+
+def root():
+    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'
+
+@lru_cache(maxsize=1)
+def models():
+    path=root()/'external-models.json'
+    if not path.exists():return {}
+    if path.stat().st_size>24*1024*1024:raise ValueError('외부 소재 사전 크기 상한 초과')
+    value=json.loads(path.read_bytes())
+    if value.get('schema_version')!=1 or not isinstance(value.get('models'),dict):raise ValueError('외부 소재 사전 버전 오류')
+    return value['models']
+
+def record(key,require_reviewed=False):
+    if not re.fullmatch(r'external46_[a-z][a-z0-9_]{0,100}',key):raise KeyError(key)
+    row=models()[key]
+    if require_reviewed and row.get('subject_reviewed') is not True:raise ValueError('소재·실제 그림 검토 미완료: '+key)
+    if row.get('license') not in ('CC0-1.0','CC-BY-4.0'):raise ValueError('배포 조건이 지원되지 않는 소재')
+    if not row.get('author') or not str(row.get('source_url','')).startswith('https://'):raise ValueError('원본 출처 누락')
+    if not re.fullmatch(r'[a-z][a-z0-9_]{0,100}',row.get('material_key','')):raise ValueError('정규 소재 식별자 오류')
+    return row
+
+def subject_for_id(key):
+    row=record(key)
+    return ObjectSpec(key,row['name'],'외부 입체 픽셀','asset46_'+key,'#CCD7D1',1,1,24,30,row['name'])
+
+@lru_cache(maxsize=2)
+def load_geometry(key):
+    import numpy as np
+    row=record(key)
+    base=root().resolve();raw=base/row['file'];path=raw.resolve()
+    if not path.is_relative_to(base) or raw.is_symlink() or path.suffix!='.npz':raise ValueError('메시 경로 범위 오류')
+    if path.stat().st_size>32*1024*1024:raise ValueError('메시 압축 파일 상한 초과')
+    if hashlib.sha256(path.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('메시 해시 불일치')
+    with zipfile.ZipFile(path) as archive:
+        if sum(x.file_size for x in archive.infolist())>96*1024*1024:raise ValueError('메시 해제 크기 상한 초과')
+    parts=[];total=0
+    with np.load(path,allow_pickle=False) as values:
+        if values['format_version'].tolist()!=[1]:raise ValueError('메시 파일 버전 오류')
+        count=values['part_count'].tolist()[0]
+        if not 1<=count<=64:raise ValueError('메시 부품 수 상한 오류')
+        for index in range(count):
+            v=values[f'v{index}'];ix=values[f'i{index}'];color=values[f'c{index}']
+            if v.dtype!=np.dtype('f4') or v.ndim!=2 or v.shape[1]!=6 or not len(v) or not np.isfinite(v).all():raise ValueError('메시 정점 오류')
+            if ix.dtype!=np.dtype('u4') or ix.ndim!=1 or not len(ix) or len(ix)%3 or int(ix.max())>=len(v):raise ValueError('삼각형 인덱스 오류')
+            if color.shape!=(3,) or not np.isfinite(color).all() or (color<0).any() or (color>1).any():raise ValueError('표면 색 오류')
+            if (np.linalg.norm(v[:,3:],axis=1)<.5).any():raise ValueError('표면 법선 오류')
+            total+=len(v)
+            if total>1500000:raise ValueError('정점 수 상한 초과')
+            v.setflags(write=False);ix.setflags(write=False)
+            parts.append(((v,ix),tuple(float(x) for x in color),0.,.7))
+    return tuple(parts)
--- before/src/fern_reproductive_scene46.py
+++ after/src/fern_reproductive_scene46.py
@@ -0,0 +1,129 @@
+"""Reproductive fern morphology staged as three-dimensional plants and underside studies.
+
+Existing taxa only. No new subject, hue-derived identity, or date-seeded geometry.
+"""
+import math
+import numpy as np
+import decade_botanical_b08_46 as B
+from botanical_visual46 import _copy_pose
+
+KEYS=tuple(B.GROUPS['botanical_b08_fern_sporophytes'])
+COLORS={k:B.COLORS[k] for k in KEYS}
+SOURCE_INFO={k:dict(B.SOURCE_INFO[k],display_scope='Pixel interpretation: reproductive structure and curved frond, not a botanical measurement') for k in KEYS}
+# Authored orientation and continuous depth curvature, preserving connected organs.
+VIEWS={
+ 'osmunda_regalis':((.24,-.45,-.34),(.45,-.2,.30)),
+ 'osmundastrum_cinnamomeum':((.12,.36,.10),(-.35,.24,.40)),
+ 'botrychium_lunaria':((.35,-.35,.55),(.50,.24,-.35)),
+ 'ophioglossum_vulgatum':((.30,.18,-.62),(.65,-.20,.30)),
+ 'angiopteris_evecta':((.20,.36,.21),(-.45,.35,.45)),
+ 'ptisana_salicina':((.35,-.35,-.47),(.6,.15,-.30)),
+ 'sphaeropteris_medullaris':((.35,.35,-.12),(.45,-.40,.25)),
+ 'dicksonia_antarctica':((.25,-.4,.34),(-.5,.4,-.25)),
+ 'leptopteris_hymenophylloides':((.45,.12,-.36),(.75,-.2,.35)),
+ 'todea_barbara':((.20,-.32,.53),(-.35,.25,.45)),
+ 'dipteris_conjugata':((.45,.2,.08),(.70,.10,-.25)),
+ 'matonia_pectinata':((.35,-.25,-.54),(-.5,.15,.35)),
+ 'schizaea_dichotoma':((.15,.25,.26),(.35,-.2,-.3)),
+ 'actinostachys_pennula':((.30,-.2,-.4),(-.45,.3,.25)),
+ 'anemia_mexicana':((.28,.22,.26),(.6,-.2,.35)),
+ 'onoclea_sensibilis':((.25,-.4,-.29),(-.40,.3,.3)),
+ 'matteuccia_struthiopteris':((.38,.32,.12),(.45,.20,-.4)),
+ 'oceaniopteris_gibba':((.28,-.3,-.46),(-.35,-.15,.5)),
+ 'diplazium_esculentum':((.38,-.34,-.67),(.35,-.2,.45)),
+ 'athyrium_filix_femina':((.28,.28,.63),(-.45,.25,.35)),
+ 'asplenium_scolopendrium':((.42,-.25,.37),(.70,.2,-.4)),
+ 'polystichum_aculeatum':((.25,.42,-.29),(-.4,.25,.5)),
+ 'dryopteris_filix_mas':((.40,-.32,.56),(.65,-.25,.35)),
+ 'pteris_cretica':((.38,.35,-.38),(-.5,.15,.5)),
+ 'adiantopsis_radiata':((.45,-.28,.42),(.45,-.3,.25)),
+ 'astrolepis_sinuata':((.25,.4,-.53),(.65,.2,-.4)),
+ 'parahemionitis_arifolia':((.45,-.3,.28),(-.5,.25,.35)),
+ 'pellaea_rotundifolia':((.36,.4,-.47),(.4,-.15,-.5)),
+ 'cyrtomium_falcatum':((.30,-.38,.61),(-.5,.3,.45)),
+ 'woodwardia_radicans':((.42,.26,-.28),(.7,-.25,.3)),
+ 'cibotium_barometz':((.22,-.4,.45),(-.4,.25,-.35)),
+}
+MACROS={
+ 'ptisana_salicina':('synangium',15,0),
+ 'diplazium_esculentum':('paired',12,1),
+ 'athyrium_filix_femina':('j',17,5),
+ 'asplenium_scolopendrium':('line',10,0),
+ 'polystichum_aculeatum':('shield',14,6),
+ 'dryopteris_filix_mas':('kidney',16,3),
+ 'astrolepis_sinuata':('scales',10,2),
+ 'parahemionitis_arifolia':('net',19,0),
+ 'cyrtomium_falcatum':('round',15,1),
+}
+FEATURES={k:B.FEATURES[k]+' · 입체 잎과 생식 구조 중심 구성' for k in KEYS}
+
+def macro_leaf(b,k,a,fertile,stem):
+    kind,width,lobes=MACROS[k]
+    start=(-6,-26,0);end=(5,29,0)
+    B.twig(b,(-10,-34,-1),start,stem,1)
+    if kind=='net':B.veinleaf(b,start,end,width,a,stem,n=7,heart=True)
+    else:B.leaf(b,start,end,width,a,stem,lobes=lobes)
+    count=9 if kind in ('line','paired') else 7
+    for j in range(count):
+        u=.18+j*.67/(count-1);y=-26+55*u;x=-6+11*u
+        radius=width*math.sin(math.pi*u)**.65
+        if lobes:radius*=.65+.35*math.cos(u*math.tau*lobes)
+        radius*=.84
+        z=2*math.sin(math.pi*u)+1.3
+        for side in (-1,1):
+            px=x+side*radius*.46
+            if kind=='line':
+                b.tube([(x+side*.9,y,z),(x+side*radius*.84,y+3.4,z)],.60,fertile)
+            elif kind=='paired':
+                for delta in (-.8,.8):b.tube([(x+side*2,y+delta,z),(x+side*radius*.81,y+3+delta,z)],.38,fertile)
+            elif kind=='net':
+                b.tube([(x,y,z),(x+side*radius*.78,y+3,z),(x+side*radius*.4,y+8,z)],.46,fertile)
+            elif kind=='scales':
+                for n in range(3):
+                    q=(x+side*radius*(.25+n*.22),y+1.4*n,z)
+                    for dx,dy in ((-1.2,0),(1.2,0),(0,-1.2),(0,1.2)):b.tube([q,(q[0]+dx,q[1]+dy,q[2]+.2)],.22,fertile)
+            elif kind=='round':
+                for n in range(2):b.ball((x+side*radius*(.34+n*.30),y+n*2,z),(1.1,1.1,.6),fertile)
+            else:B.sori(b,(px,y,z),1,fertile,kind,step=3)
+    if k=='asplenium_scolopendrium':
+        # Continuous blade and parallel lines form a tongue, not a second pinnate branch.
+        for side in (-1,1):b.tube([(-6+11*u+side*width*math.sin(math.pi*u)**.65,-26+55*u,2*math.sin(math.pi*u)) for u in np.linspace(.05,.96,45)],.32,a)
+    if k=='ptisana_salicina':
+        # A broad attached fertile pinna with paired fused sporangia.
+        b.ball((-10,-30,-2),(5,4,4),stem)
+    if k=='cyrtomium_falcatum':
+        B.twig(b,(-10,-34,-2),(-19,-9,-3),stem,.65)
+        B.leaf(b,(-19,-9,-3),(-30,10,-3),6,a,stem,1)
+
+def organic_depth(parts,coefficients):
+    ax,ay,twist=coefficients;output=[]
+    for (vertices,indices),color,metal,rough in parts:
+        v=vertices.copy();x=v[:,0].astype(float);y=v[:,1].astype(float)
+        v[:,2]+=ax*x*x/70+ay*y*y/70+twist*x*y/70
+        dx=(2*ax*x+twist*y)/70;dy=(2*ay*y+twist*x)/70
+        normals=v[:,3:].astype(float);normals[:,0]-=dx*normals[:,2];normals[:,1]-=dy*normals[:,2]
+        normals/=np.maximum(np.linalg.norm(normals,axis=1)[:,None],1e-12);v[:,3:]=normals
+        output.append(((v,indices),color,.01,.72))
+    return output
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key
+    if k not in COLORS:return base_parts
+    a,fertile,stem=map(B.C,B.DATA[k][3:6]);b=B._Builder(color)
+    if k in MACROS:macro_leaf(b,k,a,fertile,stem)
+    else:
+        B._fern(b,k,a,fertile,stem)
+        if k=='osmundastrum_cinnamomeum':
+            # Dense central cinnamon fertile crown gains volume around its stem.
+            B.fertile_panicle(b,(1,-18,5),(5,32,5),fertile,19,4.8)
+        elif k=='matteuccia_struthiopteris':
+            for angle in (-.55,.75):
+                q=B._Builder(color);B.fern(q,(0,-23,0),(0,24,0),10,8,a,stem,1.6)
+                b.parts+=_copy_pose(q.finish(),(.10,angle,.1 if angle<0 else -.1))
+        elif k=='woodwardia_radicans':
+            for x,z in ((23,-2),(27,1),(29,3)):b.tube([(26,-9,1),(x,-14,z),(x-2,-24,z+1)],.30,stem)
+        elif k=='cibotium_barometz':
+            B.crozier(b,(5,13,6),9,fertile,stem)
+    angles,curvature=VIEWS[k]
+    result=organic_depth(b.finish(),curvature)
+    return _copy_pose(result,angles)
--- before/src/flowers_month_scene46.py
+++ after/src/flowers_month_scene46.py
@@ -0,0 +1,367 @@
+"""Rebuild all 31 original garden flower subjects from actual January GPU review.
+No new subjects, dates, or formal sources. Individual plant silhouettes and petal anatomy.
+"""
+import math
+import numpy as np
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+PALETTES={
+'rose':('B82957','F07858','477C72'),'tulip':('ED403C','FFE7A4','4E9684'),'daffodil':('FFF0BF','EA8B23','5A9971'),
+'lily':('FFF1DB','E778A6','4E9789'),'lotus':('E66B9E','F1C6D5','77A58A'),'cherry':('F2D4E1','C96392','75987A'),
+'plum':('C94E75','F3B7BD','76564C'),'camellia':('DB3D45','F3BE48','387F70'),'magnolia':('F0E2CC','B67A9E','896F56'),
+'hibiscus':('C45CC2','F1B8D7','549B72'),'sunflower':('EBC337','B8792D','527A6D'),'daisy':('F2E5CE','D7B648','70A583'),
+'cosmos':('DF5792','F3AEBF','549C8B'),'chrysanthemum':('DDAF3D','F3D991','7F9A69'),'gerbera':('ED7852','FFBA82','4A8B83'),
+'dahlia':('8A5BC5','CE96D1','5A997A'),'zinnia':('D15D6C','F0C583','639276'),'marigold':('E79530','F4C64F','4D956A'),
+'carnation':('EC969E','FFF0DB','729C98'),'peony':('D856A1','F3C6DB','648F78'),'poppy':('E85143','9E3F5D','789C75'),
+'anemone':('7675CA','B3B7E4','5B8F80'),'ranunculus':('E4BC5C','F6E0A7','538B7E'),'bellflower':('7166CA','B4A6E4','679C84'),
+'morning_glory':('438BCB','D7E7E9','5E9B76'),'petunia':('B34EA5','E7A3D3','7B9B65'),'foxglove':('C76B9D','F3D6CD','6C9A79'),
+'lavender':('9271BF','CCB5DB','8FA9A3'),'hydrangea':('6CB5CC','B6D6DA','548F78'),'lilac':('B285BB','E8C4D9','62997E'),
+'gujeolcho':('E9DFD1','D9B54A','5F9D84')}
+COLORS={k:'#'+p[0] for k,p in PALETTES.items()}
+REVISION='flowers.month_scene.1'
+def C(h):return tuple((int(h[j:j+2],16)/255)**2.2 for j in (0,2,4))
+W=C('F0DDB5');D=C('593745');POLLEN=C('DDB04E');BARK=C('856450')
+def place(b,q,p=(0,0,0),rot=(0,0,0),sc=1):b.parts+=_copy_pose(q.finish(),rot,(sc,sc,sc),p)
+def petal(b,ang,L,w,col,r0=1,cup=2,curl=1,ruffle=0,notch=0,point=False,rim=None):
+ # Longitudinal rows and real undulating/serrated margins; no triangle-wise color noise.
+ vs=[];ix=[];nu=13;nt=27
+ for j,t in enumerate(np.linspace(0,1,nt)):
+  ww=w*(math.sin(math.pi*t)**.6 if point else math.sin(math.pi*.86*t)**.7)
+  for u in np.linspace(-1,1,nu):
+   edge=abs(u)**4;rr=r0+L*t-notch*math.exp(-u*u*20)*t**8
+   x=ww*u;y=cup*t*t+curl*math.sin(math.pi*t)+edge*ruffle*(.5+.5*math.sin(u*math.pi*8+t*11))*t*t
+   rr+=ruffle*.3*math.cos(u*math.pi*10)*t**10
+   vs.append((x*math.cos(ang)+rr*math.sin(ang),y,-x*math.sin(ang)+rr*math.cos(ang)))
+ for j in range(nt-1):
+  for n in range(nu-1):q=j*nu+n;ix += [q,q+1,q+nu,q+1,q+nu+1,q+nu]
+ b.mesh(vs,ix,col)
+ if rim is not None:
+  pts=[]
+  for u in np.linspace(-1,1,45):
+   t=1;ww=w*(0 if point else math.sin(math.pi*.86)**.7);rr=r0+L-notch*math.exp(-u*u*20)+ruffle*.3*math.cos(u*math.pi*10);x=ww*u;y=cup+abs(u)**4*ruffle*(.5+.5*math.sin(u*math.pi*8+11));pts.append((x*math.cos(ang)+rr*math.sin(ang),y,-x*math.sin(ang)+rr*math.cos(ang)))
+  b.tube(pts,.13,rim)
+def stalk(b,points,c,r=.65):b.tube(points,r,c)
+def leaf(b,p,end,w,c,vein=W,lobes=0):
+ p=np.array(p,float);v=np.array(end)-p;s=np.cross(v,(0,1,0));s=s/np.linalg.norm(s) if np.linalg.norm(s)>.001 else np.array((1.,0,0));vs=[];mid=[]
+ for j,t in enumerate(np.linspace(0,1,35)):
+  m=p+v*t+np.array((0,2*math.sin(t*math.pi),0));ww=w*math.sin(t*math.pi)**.7*(1 if not lobes else .5+.5*(.5+.5*math.cos(t*math.tau*lobes)));vs += [tuple(m-s*ww),tuple(m+np.array((0,.4,0))),tuple(m+s*ww)];mid.append(tuple(m+np.array((0,.5,0))))
+ ix=[v for j in range(34) for v in (j*3,j*3+1,j*3+3,j*3+1,j*3+4,j*3+3,j*3+1,j*3+2,j*3+4,j*3+2,j*3+5,j*3+4)];b.mesh(vs,ix,c);b.tube(mid,.18,vein)
+def sepals(b,n,r,c):
+ for j in range(n):petal(b,j*math.tau/n,r,r*.18,c,r0=0,cup=-r*.3,curl=0,point=True)
+def seeddisc(b,r,c,florets=POLLEN,n=70,y=0):
+ b.ball((0,y,0),(r,.8,r),c)
+ for j in range(n):t=j*2.39996;rr=r*math.sqrt((j+.5)/n);b.ball((rr*math.cos(t),y+.9,rr*math.sin(t)),(.32,.35,.32),florets)
+def stamen(b,n,r,height,c=POLLEN,anther=D):
+ for j in range(n):t=j*math.tau/n;x=r*math.cos(t);z=r*math.sin(t);b.tube([(x*.4,.5,z*.4),(x,height,z)],.16,c);b.ball((x,height,z),(.45,.35,.7),anther)
+def rayhead(b,n,L,w,a,i,center=D,r=3,cup=0,ruffle=0,notch=0):
+ for j in range(n):petal(b,j*math.tau/n,L,w,a,r0=r,cup=cup,curl=.7,ruffle=ruffle,notch=notch,rim=i)
+ seeddisc(b,r,center,i,45)
+def bud(b,p,size,c,petalcolor):
+ b.ball(p,size,petalcolor)
+ for j in range(5):
+  t=j*math.tau/5;b.tube([(p[0]+size[0]*math.cos(t),p[1]-size[1]*.6,p[2]+size[2]*math.sin(t)),(p[0]+size[0]*.4*math.cos(t),p[1]+size[1]*.7,p[2]+size[2]*.4*math.sin(t))],.45,c)
+def stemleaves(b,c,style='oval',p=(0,-15,0)):
+ if style=='needle':
+  for j in range(7):leaf(b,(0,-22+j*3,0),((-1)**j*8,-16+j*3,1),.6,c,c)
+ elif style=='pinnate':
+  for side in (-1,1):
+   stalk(b,[(0,-15,0),(side*15,-12,0)],c,.3)
+   for j in range(5):leaf(b,(side*j*3,-15+j*.6,0),(side*(j*3+4),-10+j*.6,(-1)**j*3),1.3,c,c)
+ else:
+  leaf(b,(0,-19,0),(-15,-9,2),4,c,c,lobes=3 if style=='lobed' else 0);leaf(b,(0,-11,0),(12,-4,-1),3,c,c,lobes=3 if style=='lobed' else 0)
+NOTES={}
+def funnel(b,r,h,a,i,n=5,flare=1):
+ vs=[];nu=65;ny=24
+ for j,t in enumerate(np.linspace(0,1,ny)):
+  rr=1+(r-1)*t**1.5
+  for ang in np.linspace(0,math.tau,nu):
+   rim=1+.08*t**5*math.cos(n*ang);y=h*t+flare*math.cos(n*ang)*t**8;vs.append((rr*rim*math.cos(ang),y,rr*rim*math.sin(ang)))
+ ix=[v for j in range(ny-1) for u in range(nu-1) for v in (j*nu+u,j*nu+u+1,(j+1)*nu+u,j*nu+u+1,(j+1)*nu+u+1,(j+1)*nu+u)];b.mesh(vs,ix,a)
+ for j in range(n):
+  ang=j*math.tau/n;b.tube([(0,0,0),((r*.35)*math.cos(ang),h*.6,(r*.35)*math.sin(ang)),(r*math.cos(ang),h+flare,r*math.sin(ang))],.22,i)
+ b.ball((0,1,0),(1.4,.6,1.4),i)
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in COLORS:return base_parts
+ b=_Builder(color);a,i,g=[C(q) for q in PALETTES[k]]
+ if k=='rose':
+  stalk(b,[(0,-25,0),(-2,-10,0),(0,3,0)],g,.8)
+  for y,side in [(-18,-1),(-8,1)]:
+   stalk(b,[(0,y,0),(side*7,y+2,0)],g,.35)
+   for j in range(3):leaf(b,(side*(2+j*2),y+j,0),(side*(7+j*3),y+5+j,(-1)**j*3),2,g,g,lobes=5)
+   b.mesh([(0,y,0),(4*side,y+1,0),(0,y+2,0)],[0,1,2],BARK)
+  q=_Builder(a);sepals(q,5,7,g)
+  for n,L,w,cup,r0,off in [(7,12,5,3,1,0),(9,8,4,7,1,.5),(7,5,2.6,9,1,1.1),(4,3,1.5,11,.3,1.8)]:
+   for j in range(n):petal(q,j*math.tau/n+off,L,w,a if L>5 else i,r0,cup,1.5,.3,0,False,rim=i if L>8 else None)
+  place(b,q,(0,4,0),(.65,0,.2))
+ elif k=='tulip':
+  stalk(b,[(0,-25,0),(3,-11,0),(0,2,0)],g,.85);leaf(b,(0,-24,0),(-17,6,2),5,g,W);leaf(b,(1,-17,0),(17,13,-5),4,g,W)
+  q=_Builder(a)
+  for j in range(3):petal(q,j*math.tau/3,14,5,a,.5,18,.5,0,0,False,rim=i)
+  for j in range(3):petal(q,j*math.tau/3+.8,12,4,i,.7,16,.7)
+  place(b,q,(0,1,0),(.2,0,-.2))
+ elif k=='daffodil':
+  stalk(b,[(-2,-25,0),(0,-5,0),(9,7,0)],g,.6)
+  for x in (-8,5):leaf(b,(0,-24,0),(x,10,-4),1,g,W)
+  q=_Builder(a)
+  for j in range(6):petal(q,j*math.tau/6,12,3.2,a,2,0,1,.3,0,True,rim=W)
+  q.profile([(0,0),(2,0),(3,3),(4,8),(6,10),(5,11),(3,7),(2,2),(0,2)],color=i)
+  q.tube([(6*math.cos(t),10.5+.5*math.cos(10*t),6*math.sin(t)) for t in np.linspace(0,math.tau,100)],.35,i,True);stamen(q,6,1.8,8,POLLEN,D)
+  place(b,q,(8,7,0),(1.05,0,-.25))
+ elif k=='lily':
+  stalk(b,[(0,-25,0),(0,-2,0),(-8,12,0)],g,.7)
+  for j in range(6):leaf(b,(0,-22+j*4,0),((-1)**j*11,-15+j*4,3),1.5,g,g)
+  q=_Builder(a)
+  for j in range(6):
+   petal(q,j*math.tau/6,18,4.2,a,1,-5,7,.3,0,True,rim=i)
+   for n in range(4):t=j*math.tau/6;x=(5+n*1.4)*math.sin(t);z=(5+n*1.4)*math.cos(t);q.ball((x,3,z),(.3,.15,.3),i)
+  for j in range(6):t=j*math.tau/6;q.tube([(0,1,0),(4*math.cos(t),7,4*math.sin(t)),(7*math.cos(t),12,7*math.sin(t))],.18,g);q.ball((7*math.cos(t),12,7*math.sin(t)),(.7,.4,1.6),C('A46B38'))
+  place(b,q,(-8,12,0),(.9,0,-.35));bud(b,(12,3,-3),(3,6,3),g,i)
+ elif k=='lotus':
+  stalk(b,[(0,-24,0),(0,-6,0),(0,7,0)],g,.8)
+  # Side view shows a broad tiered bowl and a flat perforated seed receptacle.
+  q=_Builder(a)
+  for n,L,w,cup,r0,off in [(10,17,5,-1,2,0),(9,13,4.5,3,2,.4),(7,8,3,7,2,.8)]:
+   for j in range(n):petal(q,j*math.tau/n+off,L,w,a if L>10 else i,r0,cup,3,.2,0,True,rim=i)
+  q.profile([(0,2),(3,2),(4,6),(4,7),(0,7)],color=POLLEN)
+  for j in range(7):t=j*2.4;q.ball((2.5*math.cos(t),7.2,2.5*math.sin(t)),(.45,.15,.45),D)
+  stamen(q,22,5,6,POLLEN,POLLEN);place(b,q,(0,7,0),(.3,0,.15))
+  stalk(b,[(0,-24,0),(-17,-5,-4)],g,.7);q=_Builder(g)
+  for j in range(9):petal(q,j*math.tau/9,12,4.8,g,0,-1,.2,0,0,True,rim=None)
+  place(b,q,(-17,-5,-4),(.8,0,-.2))
+ elif k=='cherry':
+  stalk(b,[(-28,-12,0),(-9,-2,0),(12,5,1),(27,9,0)],BARK,1)
+  for j in range(3):
+   x=-16+j*16
+   for n in range(2):
+    p=(x+n*6,4+j*3,5+n*5);stalk(b,[(x,-5+j*4,0),p],BARK,.3);q=_Builder(a)
+    for z in range(5):petal(q,z*math.tau/5,5.6,2.7,a,.5,.3,.5,.1,1.4,False,rim=i)
+    stamen(q,12,1.3,2,POLLEN,i);place(b,q,p,(.8,0,.2*n))
+  leaf(b,(19,6,0),(28,12,-2),2.7,C('AA826C'),g)
+ elif k=='plum':
+  stalk(b,[(-13,-27,0),(-7,-7,0),(2,10,0),(9,27,0)],BARK,1.1);stalk(b,[(-6,-7,0),(17,6,0),(25,15,0)],BARK,.65)
+  for p,sc in [((-9,-11,2),1.2),((1,8,2),1),((11,23,2),.7),((21,12,3),.8)]:
+   q=_Builder(a)
+   for j in range(5):petal(q,j*math.tau/5,6.5,3.4,a,.3,1.5,.5,.2,0,False,rim=i)
+   stamen(q,18,1.5,4,POLLEN,POLLEN);place(b,q,p,(.9,0,.25),sc)
+  bud(b,(-1,-1,2),(2,2,2),g,a);bud(b,(5,17,-1),(1.5,2,1.5),g,a)
+ elif k=='camellia':
+  stalk(b,[(-22,-22,0),(-3,-8,0),(12,13,0)],BARK,1.1)
+  for p,end,w in [((-8,-11,0),(-25,-4,3),5),((-4,-6,0),(16,-6,-4),5),((7,6,0),(23,18,-1),4)]:leaf(b,p,end,w,g,W,lobes=8)
+  q=_Builder(a)
+  for n,L,w,off,cup in [(8,13,5,0,1),(6,8,4,.5,3)]:
+   for j in range(n):petal(q,j*math.tau/n+off,L,w,a,1,cup,1.2,.3,0,False,rim=i if L<10 else None)
+  stamen(q,35,3.8,5.5,POLLEN,POLLEN);place(b,q,(-4,2,5),(.9,0,-.2));bud(b,(15,16,0),(4,4,4),g,a)
+ elif k=='magnolia':
+  stalk(b,[(-14,-25,0),(-2,-10,0),(3,2,0)],BARK,1.4);stalk(b,[(-6,-15,0),(15,-6,0),(21,2,0)],BARK,.7)
+  q=_Builder(a)
+  for j in range(9):petal(q,j*math.tau/9,18,5,a,.7,14-j%3*3,2,.2,0,False,rim=i)
+  q.profile([(0,0),(1.5,0),(2,6),(0,9)],color=C('B19A65'));place(b,q,(3,2,0),(.25,0,-.25))
+  bud(b,(21,3,0),(3,6,3),C('A29474'),a)
+ elif k=='hibiscus':
+  stalk(b,[(0,-24,0),(-2,-8,0),(0,4,0)],g,.7);stemleaves(b,g,'lobed')
+  q=_Builder(a)
+  for j in range(5):petal(q,j*math.tau/5,16,7,a,1,1.2,2.3,1.2,0,False,rim=i)
+  q.ball((0,1,0),(3,.6,3),C('8F3B74'));q.tube([(0,0,0),(2,9,1),(4,17,1)],.6,i)
+  for j in range(16):t=j*2.4;q.ball((3+1.8*math.cos(t),10+j%6,1+1.8*math.sin(t)),(.45,.35,.45),POLLEN)
+  for j in range(5):t=j*math.tau/5;q.ball((4+1.6*math.cos(t),18,1+1.6*math.sin(t)),(.65,.45,.65),C('C14E6B'))
+  place(b,q,(0,5,0),(.85,0,.25))
+ elif k=='sunflower':
+  stalk(b,[(0,-25,0),(1,-8,0),(0,6,0)],g,1.1);leaf(b,(0,-19,0),(-20,-8,0),6,g,W,lobes=6);leaf(b,(0,-11,0),(18,0,-3),5,g,W,lobes=6)
+  q=_Builder(a)
+  for j in range(26):petal(q,j*math.tau/26,10,2,a,8.5,-.8,1,.25,0,True,rim=i)
+  seeddisc(q,9.5,C('543B39'),C('A57440'),210);q.ring((0,1,0),8.5,.3,i);place(b,q,(0,7,0),(1.0,0,-.25))
+ elif k=='daisy':
+  stalk(b,[(0,-22,0),(0,-4,0),(0,7,0)],g,.6)
+  for j in range(6):t=j*2.4;leaf(b,(0,-22,0),(13*math.cos(t),-16,10*math.sin(t)),3.2,g,W,lobes=3)
+  q=_Builder(a);rayhead(q,18,12,1.8,a,a,POLLEN,3.4,0,.1,.2);q.ball((0,1,0),(3.2,1.6,3.2),i);place(b,q,(0,7,0),(.85,0,.25))
+  stalk(b,[(0,-20,0),(14,-10,0),(17,-3,0)],g,.4);bud(b,(17,-2,0),(2.3,3,2.3),g,a)
+ elif k=='cosmos':
+  stalk(b,[(-3,-25,0),(0,-7,0),(-6,9,0)],g,.45);stalk(b,[(0,-8,0),(19,8,0)],g,.4)
+  for j in range(5):
+   y=-22+j*4
+   for side in (-1,1):
+    stalk(b,[(0,y,0),(side*11,y+5,0)],g,.2)
+    for n in range(4):leaf(b,(side*n*2.5,y+n,0),(side*(n*2.5+5),y+n+4,(-1)**n*3),.25,g,g)
+  for p,sc,rot in [((-6,10,0),1,(.9,0,-.15)),((19,8,0),.55,(1.5,0,.3))]:
+   q=_Builder(a)
+   for j in range(8):petal(q,j*math.tau/8,12,4,a,1,0,1,.2,1.4,False,rim=i)
+   seeddisc(q,2,POLLEN,POLLEN,25);place(b,q,p,rot,sc)
+ elif k=='chrysanthemum':
+  stalk(b,[(0,-24,0),(0,-7,0),(1,7,0)],g,.7);stemleaves(b,g,'lobed')
+  q=_Builder(a)
+  # Long curling tubular florets give a spider-like chrysanthemum profile.
+  for j in range(95):
+   t=j*2.4;r=6+(j%5)*2.2;end=(r*math.cos(t),j%3*1.5,r*math.sin(t));q.tube([(0,2,0),(end[0]*.65,7,end[2]*.65),(end[0],2,end[2]),(end[0]*1.12,4,end[2]*1.12)],.38,a if j%3 else i)
+  place(b,q,(0,7,0),(.8,0,.3));bud(b,(15,-4,0),(3,3,3),g,a)
+ elif k=='gerbera':
+  stalk(b,[(0,-26,0),(1,-9,0),(2,8,0)],g,.75)
+  for j in range(4):t=j*2.4;leaf(b,(0,-25,0),(18*math.cos(t),-12,14*math.sin(t)),4,g,W,lobes=5)
+  q=_Builder(a)
+  for n,L,r,off in [(36,15,5.5,0),(30,9,5,.08)]:
+   for j in range(n):petal(q,j*math.tau/n+off,L,.85,a,r,-.2,1,.1,.3,False,rim=i)
+  seeddisc(q,5.8,C('59313F'),C('A96D4D'),95);q.ring((0,1,0),4.5,.3,POLLEN);place(b,q,(2,8,0),(.65,0,-.35))
+ elif k=='dahlia':
+  stalk(b,[(0,-25,0),(0,-7,0),(0,7,0)],g,.8);stemleaves(b,g,'pinnate')
+  q=_Builder(a)
+  for row,(n,L,r,cup) in enumerate([(24,14,3,-1),(22,11,2,2),(18,8,1.5,4),(14,5,1,6)]):
+   for j in range(n):petal(q,j*math.tau/n+row*.15,L,1.6,a if row%2==0 else i,r,cup,2,.15,0,True,rim=None)
+  place(b,q,(0,7,0),(.9,0,-.2))
+ elif k=='zinnia':
+  stalk(b,[(0,-24,0),(0,-8,0),(0,5,0)],g,.8);leaf(b,(0,-20,0),(-15,-8,0),5,g,W);leaf(b,(0,-12,0),(15,-1,0),4,g,W)
+  q=_Builder(a)
+  for row,(n,L,r,cup) in enumerate([(18,12,3,0),(16,9,2.5,3),(12,6,2,6)]):
+   for j in range(n):petal(q,j*math.tau/n+row*.2,L,2.3,a if row<2 else i,r,cup,.5,.1,.6,False,rim=i)
+  for j in range(9):t=j*math.tau/9;f=_Builder(i);rayhead(f,5,1.2,.3,i,i,POLLEN,.3);place(q,f,(2*math.cos(t),7,2*math.sin(t)),sc=.9)
+  place(b,q,(0,5,0),(.7,0,.25))
+ elif k=='marigold':
+  stalk(b,[(0,-23,0),(0,-7,0),(0,6,0)],g,.8);stemleaves(b,g,'pinnate')
+  for p,sc,rot in [((0,7,0),1,(.65,0,0)),((-16,-1,1),.55,(1.1,0,-.4)),((17,-1,0),.5,(.9,0,.4))]:
+   stalk(b,[(0,-10,0),p],g,.5);q=_Builder(a);sepals(q,7,6,g)
+   for row in range(5):
+    n=15-row*2;L=11-row*1.8
+    for j in range(n):petal(q,j*math.tau/n+row*.3,L,2.6,a if row%2==0 else i,1,row*1.4,2,1.6,.2,False,rim=i)
+   place(b,q,p,rot,sc)
+ elif k=='carnation':
+  # Thin branching stems and long cylindrical calyces, rather than a giant peony cup.
+  stalk(b,[(0,-27,0),(0,-7,0),(-11,12,0)],g,.55);stalk(b,[(0,-9,0),(16,8,0)],g,.45)
+  for j in range(4):leaf(b,(0,-24+j*5,0),((-1)**j*11,-18+j*5,0),.7,g,W)
+  for p,sc,rot in [((-11,12,0),1,(1.15,0,-.35)),((16,8,0),.65,(.85,0,.3))]:
+   q=_Builder(a);q.profile([(0,-9),(2,-9),(3,0),(0,0)],color=g)
+   for row in range(4):
+    n=9-row;L=12-row*2
+    for j in range(n):petal(q,j*math.tau/n+row*.35,L,4,a,1,1+row*1.8,2,3.5,.5,False,rim=i)
+   place(b,q,p,rot,sc)
+  bud(b,(12,-8,-4),(2,4,2),g,a)
+ elif k=='peony':
+  # A side-open main bloom hangs from an oblique leafy branch; no central dot.
+  stalk(b,[(-12,-24,0),(-6,-10,0),(2,4,0),(13,14,0)],g,.85)
+  for side in (-1,1):
+   stalk(b,[(-5,-12,0),(side*16,-6,0)],g,.4)
+   for j in range(3):leaf(b,(side*11,-8,0),(side*(17+j*3),-1+j*2,(-1)**j*6),2.6,g,W,lobes=3)
+  q=_Builder(a);sepals(q,5,9,g)
+  for row,(n,L,w,cup) in enumerate([(9,19,7,0),(11,14,5,3),(10,9,4,7),(8,5,2.8,10)]):
+   for j in range(n):petal(q,j*math.tau/n+row*.4,L,w,a if row<2 else i,.6,cup,3,1.4,.1,False,rim=i)
+  place(b,q,(7,8,0),(.45,0,-.55));bud(b,(-16,5,-2),(5,6,5),g,a)
+ elif k=='poppy':
+  stalk(b,[(0,-25,0),(-2,-6,0),(0,7,0)],g,.55);stemleaves(b,g,'lobed')
+  q=_Builder(a)
+  for j in range(4):petal(q,j*math.pi/2,17,9,a,.5,0,3,2,.3,False,rim=i)
+  for j in range(4):t=j*math.pi/2;q.ball((4*math.sin(t),1,4*math.cos(t)),(3,.4,3),C('6C374C'))
+  stamen(q,28,4,4,C('49374D'),C('49374D'));q.profile([(0,0),(2,0),(2.4,3),(0,3)],color=C('89996C'))
+  for j in range(9):t=j*math.tau/9;q.tube([(0,3.5,0),(2.5*math.cos(t),3.5,2.5*math.sin(t))],.18,C('C6BA8B'))
+  place(b,q,(0,7,0),(.9,0,-.35));stalk(b,[(0,-15,0),(14,-2,0),(17,5,0),(21,3,0)],g,.4);bud(b,(21,0,0),(3,4,3),g,g)
+  for j in range(6):b.tube([(20+math.cos(j)*2,1,math.sin(j)*2),(20+math.cos(j)*3,2,math.sin(j)*3)],.12,W)
+ elif k=='anemone':
+  stalk(b,[(0,-25,0),(0,-7,0),(0,7,0)],g,.55)
+  for side in (-1,1):
+   for j in range(3):leaf(b,(0,-14,0),(side*(10+j*3),-8+j*3,(-1)**j*4),2.3,g,W,lobes=5)
+  q=_Builder(a)
+  for j in range(7):petal(q,j*math.tau/7,14,5,a,1,3,1,.3,0,False,rim=i)
+  seeddisc(q,3.5,C('343650'),C('5E5376'),55);stamen(q,25,4.2,3.3,C('7771A8'),C('343650'));place(b,q,(0,8,0),(1,0,.25))
+ elif k=='ranunculus':
+  # Three different opening stages and axes; each head is many thin, soft petals.
+  stalk(b,[(0,-25,0),(-4,-7,0),(-12,10,0)],g,.6);stalk(b,[(-3,-9,0),(16,9,0)],g,.5);stemleaves(b,g,'lobed')
+  for p,sc,rot,rows in [((-12,10,0),1,(.85,0,-.35),6),((16,9,0),.55,(.2,0,.3),4)]:
+   q=_Builder(a)
+   for row in range(rows):
+    n=17-row;L=13-row*1.65
+    for j in range(n):petal(q,j*math.tau/n+row*.22,L,2.7,a if row%2==0 else i,.5,row*1.5,1,.35,0,False,rim=i)
+   place(b,q,p,rot,sc)
+  stalk(b,[(0,-15,0),(17,-9,0)],g,.35);bud(b,(18,-7,0),(3.5,5,3.5),g,a)
+ elif k=='bellflower':
+  stalk(b,[(0,-25,0),(0,-8,0),(-6,8,0)],g,.6);stemleaves(b,g,'oval')
+  q=_Builder(a);funnel(q,11,6,a,i,5,2.6)
+  for j in range(5):petal(q,j*math.tau/5,7,2.8,a,7,-1,1,.2,0,True,rim=i)
+  stamen(q,5,1.3,7,POLLEN,POLLEN);place(b,q,(-6,8,0),(1.1,0,-.2))
+  stalk(b,[(0,-9,0),(16,8,0)],g,.4);b.ball((17,12,0),(5,6,5),i)
+  for j in range(5):t=j*math.tau/5;b.tube([(17+5*math.cos(t),10,5*math.sin(t)),(17+2*math.cos(t),18,2*math.sin(t))],.25,a)
+ elif k=='morning_glory':
+  # Twining vine and two trumpets seen along very different axes.
+  b.tube([(5*math.cos(t),-28+t*2.4,5*math.sin(t)) for t in np.linspace(0,math.pi*6,150)],.45,g)
+  for p,end in [((0,-17,1),(-18,-10,3)),((1,-3,0),(17,5,-4))]:leaf(b,p,end,6,g,W)
+  q=_Builder(a);funnel(q,13,13,a,i,5,1);place(b,q,(-8,5,3),(1.1,0,-.35));q=_Builder(a);funnel(q,9,12,a,i,5,.5);place(b,q,(13,15,-3),(.25,0,.8))
+ elif k=='petunia':
+  # Low spreading sticky-stem habit, not a twining morning-glory stalk.
+  for p,end in [((-20,-16,0),(-7,1,0)),((0,-17,0),(10,7,0)),((14,-15,-3),(23,-2,-1))]:
+   stalk(b,[p,(p[0]+4,-8,0),end],g,.65)
+   for j in range(3):leaf(b,(p[0]+j*3,-15+j*4,0),(p[0]+(-1)**j*8,-10+j*4,3),2.7,g,W)
+   q=_Builder(a);funnel(q,10,7,a,i,5,1.5);place(b,q,end,(1.0,0,(p[0]/30)*.4))
+  for j in range(9):b.tube([(-14+j*4,-11+j%3,1),(-14+j*4,-10+j%3,2)],.12,W)
+ elif k=='foxglove':
+  stalk(b,[(0,-28,0),(0,-6,0),(0,30,0)],g,.7)
+  for j in range(5):t=j*2.4;leaf(b,(0,-25,0),(15*math.cos(t),-12,9*math.sin(t)),4,g,W,lobes=8)
+  for j in range(12):
+   y=-6+j*2.8;sc=1-j*.035;side=-1 if j%3==0 else 1;stalk(b,[(0,y,0),(side*4,y+1,0)],g,.3);q=_Builder(a)
+   q.profile([(0,-5),(1.3,-5),(2,-1),(3.5,3),(3,4),(2.2,2),(1,-2),(0,-2)],color=a)
+   for n in range(7):q.ball((1.7*math.cos(n*2.4),1+n%3*.6,2.3),(.3,.25,.15),C('824A73'))
+   q.ring((0,3.5,0),3,.2,i);place(b,q,(side*5,y+1,0),(2.15,0,side*.45),sc)
+ elif k=='lavender':
+  for j in range(5):
+   x=(j-2)*6;end=(x,15+j%2*7,0);stalk(b,[(0,-27,0),(x*.6,-8,0),end],g,.35)
+   for n in range(6):leaf(b,(x*.5,-25+n*3,0),(x*.5+(-1)**n*5,-22+n*3,1),.45,g,W)
+   for n in range(7):
+    y=end[1]-14+n*2
+    for z in range(3):t=z*math.tau/3+n*.3;b.ball((x+1.4*math.cos(t),y,1.4*math.sin(t)),(1.1,.75,1.1),a if n%2 else i)
+ elif k=='hydrangea':
+  stalk(b,[(-4,-25,0),(-1,-5,0),(0,5,0)],g,.85);leaf(b,(-2,-19,0),(-23,-6,2),7,g,W,lobes=12);leaf(b,(-1,-11,0),(22,0,-2),6,g,W,lobes=12)
+  q=_Builder(a)
+  # Flat lacecap center: tiny fertile florets, surrounded by a few large sterile flowers.
+  for j in range(42):
+   t=j*2.4;r=11*math.sqrt((j+.5)/42);x=r*math.cos(t);z=r*.7*math.sin(t);q.tube([(0,-2,0),(x,0,z)],.16,g);q.ball((x,1,z),(.8,.6,.8),a)
+  for j in range(8):
+   t=j*math.tau/8;x=16*math.cos(t);z=11*math.sin(t);f=_Builder(a)
+   for n in range(4):petal(f,n*math.pi/2,5,2.3,a if j%2 else i,.3,0,.4,0,0,False)
+   q.tube([(0,-2,0),(x,0,z)],.2,g);place(q,f,(x,1,z),(0,0,.1*j))
+  place(b,q,(0,5,0),(.55,0,.2))
+ elif k=='lilac':
+  stalk(b,[(-15,-26,0),(-2,-9,0),(3,11,0)],BARK,.9);stalk(b,[(-1,-7,0),(20,7,0)],BARK,.55)
+  leaf(b,(-9,-19,0),(-24,-7,0),6,g,W);leaf(b,(-3,-11,0),(15,-10,-3),5,g,W)
+  for p,sc,rot in [((1,4,0),1,(.25,0,-.15)),((18,2,-1),.65,(.2,0,-.8))]:
+   q=_Builder(a)
+   for j in range(65):
+    y=j%16*1.4;r=8*(1-y/25);t=j*2.4;x=r*math.cos(t);z=r*math.sin(t);q.tube([(0,0,0),(x,y,z)],.12,g);f=_Builder(a)
+    for n in range(4):petal(f,n*math.pi/2,1.7,.65,a if j%3 else i,.1,0,.2,0,0,False)
+    place(q,f,(x,y,z),(0,t,0))
+   place(b,q,p,rot,sc)
+ elif k=='gujeolcho':
+  stalk(b,[(-8,-26,0),(-4,-11,0),(0,8,0)],g,.5)
+  for j in range(5):
+   x=-23+j*11;y=6+8*math.sin(j*.8);stalk(b,[(-4,-11+j*2,0),(x,y,0)],g,.35);q=_Builder(a);rayhead(q,13,5.8,1,a,a,POLLEN,1.6,0,.1,.2);place(b,q,(x,y,0),(.9,0,(j-2)*.2))
+   leaf(b,(-4,-20+j*4,0),((-1)**j*14,-16+j*4,2),2,g,W,lobes=4)
+ parts=b.finish(.1);xyz=np.concatenate([v[:,:3] for (v,ix),co,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),co,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),co,m,r))
+ return out
+NOTES={
+'rose':'Thorned branching stem and serrated leaflets; one tight spiraling flower with upright inner petals, no yellow central ball.',
+'tulip':'Tall closed six-tepal cup and two long broad leaves; seen from side and above.',
+'daffodil':'Side-facing projecting frilled trumpet surrounded by six pale tepals and strap leaves.',
+'lily':'Six recurved speckled tepals and long separate brown anthers, a side bud and lance leaves.',
+'lotus':'Low side-view tiered open bowl; flat perforated seed receptacle and broad foliar outline.',
+'cherry':'Horizontal woody spray with hanging flower pairs, five notched pale petals and fine filaments.',
+'plum':'Upright bare woody fork; directly attached red five-rounded-petal flowers and winter buds.',
+'camellia':'Leathery toothed leaves, woody branch, broad flat red petals and many prominent gold stamens.',
+'magnolia':'Large upright thick nine-tepal cup on a bare woody branch, with a separate furry bud.',
+'hibiscus':'Five broad rippled petals and a long projecting staminal column with five stigmas; lobed leaves.',
+'sunflower':'Broad dark flattened seed disc with dense seed spiral and narrow golden rays; large toothed leaves.',
+'daisy':'Single large flat white ray head above a basal leaf cushion; one low unopened bud.',
+'cosmos':'Airy forked stems, divided thread leaves and eight broad notched rays in two views.',
+'chrysanthemum':'Long individually curling tubular ray florets form a spider-like head rather than a cup.',
+'gerbera':'Two narrow long-ray rows around a dark compound center, oblique head and basal lobed foliage.',
+'dahlia':'Four sharply structured layers of pointed recurved purple petals without a common yellow dot.',
+'zinnia':'Three stepped layers of blunt notched petals and small five-rayed central florets.',
+'marigold':'Low multi-head bush, fine pinnate leaves and dense rounded frilled orange pompoms.',
+'carnation':'Long cylindrical calyces, narrow opposite leaves and two fan-like blooms with deeply serrated ruffled margins.',
+'peony':'Large side-open irregular pink bloom, spreading lobed foliage, oblique branch and large opening bud.',
+'poppy':'Four thin crinkled red petals, dark basal blotches, radiating stigma disc and drooping hairy bud.',
+'anemone':'Seven broad violet tepals, dark domed receptacle and separate blackish stamens over divided leaves.',
+'ranunculus':'Two concentric thin-petal heads at different opening stages and axes, plus a closed bud.',
+'bellflower':'Five-point balloon-flower funnel and a conspicuous inflated unopened bud with seam lines.',
+'morning_glory':'Twining vine, heart leaves and two deep trumpets seen frontally and in profile.',
+'petunia':'Low prostrate branched habit, oval sticky leaves and three broad rippled shallow trumpets.',
+'foxglove':'One-sided tier of hollow spotted hanging tubes above a basal wrinkled leaf rosette.',
+'lavender':'Five narrow gray-green stems and separated whorls of purple florets, with needle leaves.',
+'hydrangea':'Flat asymmetric lacecap with small fertile florets and eight large four-bract sterile flowers.',
+'lilac':'Two differently angled conical compound panicles of four-lobed florets on a woody fork with heart leaves.',
+'gujeolcho':'Wide wildflower spray with five small white ray heads on irregular branches and divided leaves.'}
--- before/src/food_detail48.py
+++ after/src/food_detail48.py
@@ -0,0 +1,57 @@
+"""Original ingredient meshes; references inform structure, photographs are not copied."""
+import math
+from collections import defaultdict
+import numpy as np
+COLORS={'maki_roll':'#242D20'}
+FEATURES={'maki_roll':'얇은 검정 김, 낟알 밥, 달걀·오이·조린 속재료가 보이는 짧은 초밥 단면'}
+REFERENCE='https://www.maff.go.jp/e/policies/market/k_ryouri/search_menu/3655/index.html'
+
+def geometry(spec,color,parts):
+    if spec.key!='maki_roll':return parts
+    from calendar_renderer import sphere_mesh,lathe,box,_transformed,rotation
+    groups=defaultdict(list)
+    def add(mesh,tint,p=(0,0,0),scale=(1,1,1),rough=.64):
+        groups[(tint,rough)].append(_transformed(mesh,p,scale))
+    nori=(.022,.031,.016);rice=(.93,.90,.79)
+    add(lathe([(0,-10),(21.6,-10),(22,-9.6),(22.3,8.9),(21.8,10),(0,10)],64),nori)
+    add(lathe([(0,-10.2),(20.65,-10.2),(20.65,10.3),(0,10.3)],64),rice)
+    grain=sphere_mesh(1,8,5)
+    for face in (-1,1):
+        for j in range(142):
+            a=j*2.399963229728653;r=math.sqrt((j+.6)/142)*20.05
+            x,z=r*math.cos(a),r*math.sin(a)
+            if abs(x)<9 and abs(z)<7.5:continue
+            tint=((.97,.94,.85),(.87,.85,.74),(.94,.92,.83))[j%3]
+            add(grain,tint,(x,face*(10.5+.15*math.sin(j*7)),z),(1.25+.2*math.sin(j),.6,.75+.15*math.cos(j)),.48)
+        y=face*10.9
+        add(box((8,1.6,5),.5,3),(.86,.61,.12),(-3.6,y,-1),rough=.58)
+        add(box((5.5,1.5,6),.5,3),(.055,.19,.025),(4,y,-1.8),rough=.65)
+        add(box((3.3,1.7,4),.4,3),(.43,.63,.17),(4,y+.12*face,-1.6),rough=.52)
+        add(grain,(.28,.095,.025),(0,y,5.2),(5.2,.9,1.7),.67)
+        add(grain,(.44,.23,.07),(-6.4,y,4),(2.4,.9,2),.63)
+        for j in range(4):add(grain,(.91,.76,.31),(-6.4+j*1.7,y+.7*face,-1),(.32,.25,1.8),.65)
+    v=[];ix=[];rings=12;sides=72
+    for j in range(rings+1):
+        y=-9.9+j*19.8/rings
+        for q in range(sides+1):
+            a=math.tau*q/sides;r=22.25+.13*math.sin(q*5.3+j*4.1)+.09*math.sin(q*1.1-j*2)
+            v.append((r*math.cos(a),y,r*math.sin(a),math.cos(a),.015*math.sin(q+j),math.sin(a)))
+    for j in range(rings):
+        for q in range(sides):
+            n=j*(sides+1)+q;ix.extend((n,n+sides+1,n+1,n+1,n+sides+1,n+sides+2))
+    add((np.array(v,dtype='f4'),np.array(ix,dtype='u4')),nori,rough=.77)
+    for j in range(17):
+        a=j*math.tau/17;r=22.25
+        add(grain,(.032,.045,.02),(r*math.cos(a),9.6+.25*math.sin(j),r*math.sin(a)),(.6,.65,.6),.8)
+    add(box((.7,19.6,1),.1,2),(.016,.023,.012),(0,0,-22.35),rough=.8)
+    result=[]
+    # Merge all grains per material to bound GPU draw calls.
+    for (tint,rough),meshes in groups.items():
+        vs=[];indices=[];offset=0
+        for v,ix in meshes:vs.append(v);indices.append(ix+offset);offset+=len(v)
+        result.append(((np.concatenate(vs),np.concatenate(indices).astype('u4')),tint,.01,rough))
+    tilt=rotation((1,0,0),.95)
+    for (vertices,indices),tint,metal,rough in result:
+        vertices[:,:3]=vertices[:,:3]@tilt.T
+        vertices[:,3:]=vertices[:,3:]@tilt.T
+    return result
--- before/src/food_kimbap48.py
+++ after/src/food_kimbap48.py
@@ -0,0 +1,68 @@
+"""Original gimbap geometry: dark laver, individual rice grains and six fillings."""
+import math
+from collections import defaultdict
+import numpy as np
+COLORS={'kimbap':'#1B281B'}
+FEATURES={'kimbap':'검은 김을 두른 긴 김밥과 두 조각의 단면, 흰 쌀알과 달걀·단무지·당근·시금치·오이·우엉'}
+REFERENCES=(
+    'https://www.mcst.go.kr/english/policy/kocis/newsView.jsp?pSeq=114',
+    'https://world.kbs.co.kr/service/contents_view.htm?board_code=&board_seq=337409&id=&lang=e&menu_cate=lifestyle&page=1',
+)
+
+def geometry(spec,color,parts):
+    if spec.key!='kimbap':return parts
+    from calendar_renderer import sphere_mesh,lathe,box,_transformed,rotation
+    groups=defaultdict(list);grain=sphere_mesh(1,8,5)
+    def add(mesh,tint,position=(0,0,0),scale=(1,1,1),rough=.62):
+        groups[(tint,rough)].append(_transformed(mesh,position,scale))
+    # Each cut is tilted separately; the back piece has the longer, continuous wrap.
+    pieces=[((-1,10,-12),14.8,15.5,.98,-.14),((-18,-16,6),16.5,5.2,1.12,-.20),((18,-17,8),16.5,5.2,1.20,.18)]
+    for number,(position,radius,half,tilt,turn) in enumerate(pieces):
+        begin={key:len(value) for key,value in groups.items()}
+        nori=(.018,.029,.015);rice=(.91,.88,.76)
+        add(lathe([(0,-half),(radius,-half),(radius+.25,half),(0,half)],56),nori,rough=.56)
+        add(lathe([(0,-half-.18),(radius-1.0,-half-.18),(radius-1.0,half+.18),(0,half+.18)],56),rice,rough=.66)
+        for face in (-1,1):
+            surface=face*(half+.38)
+            for j in range(108):
+                angle=j*2.39996323+.17*number;r=math.sqrt((j+.4)/108)*(radius-1.45)
+                x,z=r*math.cos(angle),r*math.sin(angle)
+                if abs(x)<8.1 and abs(z)<7.8:continue
+                add(grain,((.96,.94,.85),(.88,.86,.76),(.93,.91,.81))[j%3],(x,surface,z),(.94,.52,.64),.61)
+            # Wide, distinct ingredient sections rather than colored dots.
+            for dimensions,tint,offset in [((6.5,1.2,4.4),(.96,.73,.12),(-4.1,-3.6)),
+                    ((4.8,1.3,4.6),(.97,.86,.08),(3.3,-4.1)),
+                    ((5.0,1.3,4.1),(.18,.36,.055),(4.5,2.1)),
+                    ((4.3,1.2,3.5),(.42,.61,.18),(4.4,2.3)),
+                    ((5.5,1.1,4.5),(.36,.13,.045),(-3.6,3.7))]:
+                add(box(dimensions,.45,3),tint,(offset[0],surface+.30*face,offset[1]),rough=.58)
+            for j in range(7):
+                add(grain,(.91,.28,.025),(-6.1+j*.95,surface+.52*face,.2+.9*math.sin(j*2)),(.49,.62,2.1),.57)
+            for j in range(5):
+                add(grain,(.045,.15,.025),(1+j*.68,surface+.58*face,5.8-.55*j),(.64,.72,1.55),.70)
+        # Closed, gently irregular outer sheet with a visible overlapping seam.
+        vertices=[];indices=[];rings=9;sides=56
+        for j in range(rings+1):
+            y=-half+j*2*half/rings
+            for q in range(sides+1):
+                a=math.tau*q/sides;r=radius+.30+.15*math.sin(q*2.3+j*1.7)
+                vertices.append((r*math.cos(a),y,r*math.sin(a),math.cos(a),.01,math.sin(a)))
+        for j in range(rings):
+            for q in range(sides):
+                n=j*(sides+1)+q;indices.extend((n,n+sides+1,n+1,n+1,n+sides+1,n+sides+2))
+        add((np.array(vertices,dtype='f4'),np.array(indices,dtype='u4')),nori,rough=.71)
+        add(box((.7,half*1.95,1),.15,2),(.027,.043,.02),(0,0,-radius-.45),rough=.68)
+        for j in range(13 if number==0 else 5):
+            a=1.2+j*.57;y=-half+1.2+(j*.73%(max(1,2*half-2.4)))
+            add(grain,(.80,.72,.49),((radius+.55)*math.cos(a),y,(radius+.55)*math.sin(a)),(.52,.22,.27),.65)
+        matrix=rotation((0,0,1),turn)@rotation((1,0,0),tilt)
+        for key,meshes in groups.items():
+            for vertices,indices in meshes[begin.get(key,0):]:
+                vertices[:,:3]=vertices[:,:3]@matrix.T+position
+                vertices[:,3:]=vertices[:,3:]@matrix.T
+    result=[]
+    for (tint,rough),meshes in groups.items():
+        vertices=[];indices=[];offset=0
+        for v,ix in meshes:vertices.append(v);indices.append(ix+offset);offset+=len(v)
+        result.append(((np.concatenate(vertices),np.concatenate(indices).astype('u4')),tint,.015,rough))
+    return result
--- before/src/fruit_surface.py
+++ after/src/fruit_surface.py
@@ -214,7 +214,7 @@
             float wood=sin(surface_position.y*.85+grain(surface_position*.13)*5.);
             albedo*=.88+.12*wood;
         }
-        if (organic_kind == 2 && base_color.r > .05) {
+        if (organic_kind == 2 && base_color.r > base_color.g*1.15 && base_color.g > base_color.b*1.15) {
             albedo=shell(surface_position,normalize(surface_normal));
         }
         if(species_enabled==1) {
@@ -229,6 +229,10 @@
         float det=dot(q0,r0);
         if (abs(det)>.000001) n=normalize(n-(r0*dFdx(height)+r1*dFdy(height))/det);
     }''')
+    # 얇은 꽃잎의 뒷면 법선에서 nv가 0으로 잘리면 흰 프레넬 반사가 색을 덮습니다.
+    # 양면 자연물은 관찰 방향으로 법선을 정렬하고 비금속의 흰 반사를 낮춥니다.
+    body=body.replace('vec3 v = normalize(camera-position);',
+        'vec3 v = normalize(camera-position);\n    if(metallic<.5 && dot(n,v)<0.) n=-n;')
     body=body.replace('vec3 radiance = reflected + diffuse + .25*specular*nl;',
-                      'vec3 radiance = reflected + diffuse + .25*specular*nl;\n    if(organic_kind>0 && metallic<.5) radiance=albedo*(.10+.66*nl+translucency*(.20*max(dot(-n,l),0.)+.08*pow(1.-nv,3.)))+reflected*.24+.18*specular*nl;')
+                      'vec3 radiance = reflected + diffuse + .25*specular*nl;\n    if(organic_kind>0 && metallic<.5) radiance=albedo*(.16+.72*nl+translucency*(.12*max(dot(-n,l),0.)+.04*pow(1.-nv,3.)))+reflected*.10+.035*specular*nl;')
     return vertex, head+body
--- before/src/hud_icons48.py
+++ after/src/hud_icons48.py
@@ -0,0 +1,28 @@
+"""Small vector weather symbols with no dependency on installed emoji fonts."""
+from PySide6.QtCore import Qt,QRectF,QPointF
+from PySide6.QtGui import QColor,QPen,QPainterPath
+
+def draw_hud_icon(painter,rect,kind,color):
+    painter.save()
+    try:
+        painter.translate(rect.left(),rect.top());painter.scale(rect.width()/24,rect.height()/24)
+        painter.setPen(QPen(QColor(color),2.1,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap,Qt.PenJoinStyle.RoundJoin))
+        painter.setBrush(Qt.BrushStyle.NoBrush)
+        if kind=='humidity':
+            path=QPainterPath();path.moveTo(12,2);path.cubicTo(9,7,5,11,5,15)
+            path.cubicTo(5,24,19,24,19,15);path.cubicTo(19,11,15,7,12,2)
+            painter.drawPath(path);painter.drawArc(QRectF(8,12,8,8),190*16,80*16)
+        elif kind=='precipitation':
+            path=QPainterPath();path.moveTo(5,14);path.cubicTo(-1,13,1,5,7,7)
+            path.cubicTo(8,0,18,2,18,8);path.cubicTo(24,7,25,14,19,14)
+            painter.drawPath(path)
+            for x in (7,12,17):painter.drawLine(QPointF(x,17),QPointF(x-2,21))
+        else:
+            painter.drawLine(2,16,22,16);painter.drawArc(QRectF(6,9,12,12),0,180*16)
+            painter.drawLine(12,1,12,6)
+            if kind=='sunrise':
+                painter.drawLine(9,4,12,1);painter.drawLine(12,1,15,4)
+            else:
+                painter.drawLine(9,3,12,6);painter.drawLine(12,6,15,3)
+            painter.drawLine(3,10,5,12);painter.drawLine(19,12,21,10)
+    finally:painter.restore()
--- before/src/i18n.py
+++ after/src/i18n.py
@@ -5,6 +5,23 @@
 
 # 이 사전의 키는 앱 표시 문구이며 사용자 기록을 검색·치환하지 않습니다.
 _EN = {
+'패스트 모드':'Fast mode',
+'다크':'Dark',
+'라이트':'Light',
+'패스트 모드 첫 확인':'Fast mode first observed',
+'패스트 모드 변경':'Fast mode changed',
+'기존 작업자에게 작업을 이어 달라고 요청했어요.':'The existing worker was asked to continue.',
+'새 작업자에게 작업을 맡겼어요.':'A task was assigned to a new worker.',
+'모델을 바꿨어요.':'The model was changed.',
+'생각하는 깊이를 바꿨어요.':'The reasoning effort was changed.',
+'현재 모델과 생각하는 깊이를 확인했어요.':'The current model and reasoning effort were observed.',
+'기존 작업을 이어 달라는 요청':'Request to continue the existing task',
+'새 작업자에게 작업을 맡기는 요청':'Request to assign a task to a new worker',
+'이 채팅의 모델과 생각하는 깊이 설정 확인':'Checking this chat’s model and reasoning effort',
+'변경 내용: ':'Observed change: ',
+'확인된 동작에 대한 설명입니다. 모델을 선택한 사람의 의도를 추측하지 않습니다.':'This describes the recorded action, without guessing the intent behind the model selection.',
+'특집 그림은 행사 날짜·국가와 맞고 실제 제작된 경우에만 표시합니다. 도시 전용 그림이 없으면 월별 주제를 표시합니다.':'A special illustration appears only when its event date, country and prepared artwork match. Without city-specific artwork, the monthly theme is shown.',
+'특집 표시':'Special editions','기념일 우선 · 자동':'Holidays first · automatic','일반 월별 주제 확인':'Inspect ordinary monthly artwork','기념일을 먼저 표시합니다. 새 특집 그림이 아직 없으면 기념일 이름과 제작 상태를 표시합니다.':'Holidays appear first. If a new holiday illustration is not ready, its name and preparation status are shown.','국가·도시 특집 자동':'Country and city editions automatically','국가 특집만':'Country editions only','도시 특집만':'City editions only','월별 주제만':'Monthly theme only',
 '작업 설명이 비공개로 저장되어 읽을 수 없습니다.':'The task description is stored privately and cannot be read.',
 '작업 설명이 기록되지 않았습니다.':'No task description was recorded.',
 '이전 진단 기록이 있습니다. 자세히 보기를 눌러 확인할 수 있습니다.':'Earlier diagnostics are available. Open details to review them.',
@@ -109,16 +126,47 @@
     return _language
 
 
+def available_languages():
+    from locale_catalog48 import statuses
+    return tuple((row['code'],row['name']) for row in statuses(_EN) if row['available'])
+
+
+def normalize_language(language):
+    if language in ('ko','en'):return language
+    from locale_catalog48 import LANGUAGES,read_catalog,catalog_ready
+    if language not in tuple(code for code,_ in LANGUAGES):return 'ko'
+    try:
+        catalog=read_catalog(language)
+        return language if catalog_ready(catalog,_EN) else 'ko'
+    except (OSError,ValueError,TypeError):return 'ko'
+
+
+def provider_language(language=None):
+    """Existing bilingual data providers are separate from the UI locale."""
+    return 'ko' if (get_language() if language is None else normalize_language(language))=='ko' else 'en'
+
+
 def set_language(language):
     global _language
-    _language = language if language in ('ko', 'en') else 'ko'
+    _language = normalize_language(language)
     return _language
 
 
 def translate(text, **values):
     """명시한 앱 문구만 번역하고 전달된 값은 번역하지 않습니다."""

```
