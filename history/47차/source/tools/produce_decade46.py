"""실제 자원이 있는 만큼 월별로 제작·저장하고, 10년 묶음 전체의 남은 날짜를 기록합니다."""
from pathlib import Path
from datetime import date,timedelta,datetime,timezone
from dataclasses import replace
from collections import defaultdict
import argparse,calendar,csv,hashlib,json,os,sys,traceback
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tools')]
from daily_subjects import SubjectCatalog,DailyAssignments,identity,MATERIAL_GROUPS,FIRST,LAST
from daily_runtime46 import index as runtime_index,clear
from calendar_art import design_for_date
from decade_registry46 import subjects,metadata
from holiday_calendar import event_for_date
from art_direction46 import REVISION as VISUAL_REVISION,owner as visual_owner
from art_history46 import preserve as preserve_artifact

ASSETS=ROOT/'assets/daily-subjects'
PROOF=ROOT/'evidence/10년단위제작46'
RENDER_STYLE_SIGNATURE=hashlib.sha256(VISUAL_REVISION.encode()+b''.join((ROOT/'src'/name).read_bytes()
    for name in ('calendar_renderer.py','fruit_surface.py'))).digest()

def dump(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_suffix(path.suffix+'.tmp')
    temporary.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');temporary.replace(path)

def year_chunks(first=2026,last=2099):
    return [(year,min(year+9,last)) for year in range(first,last+1,10)]

def geometry_hash(parts,render_key):
    digest=hashlib.sha256()
    # 조명·재질 경로 변경도 실제 결과를 바꾸므로 이전 PNG/GIF를 무효화합니다.
    digest.update(RENDER_STYLE_SIGNATURE)
    # A new dispatcher entry must not invalidate unrelated finished artwork.
    # Its owner still matters because it controls atlas/skin shader selection.
    digest.update(render_key.encode())
    digest.update(getattr(visual_owner(render_key),'__name__','legacy-runtime').encode())
    for (vertices,indices),tint,metal,rough in parts:
        digest.update(vertices.tobytes());digest.update(indices.tobytes())
        digest.update(json.dumps([list(tint),float(metal),float(rough)],separators=(',',':')).encode())
    return digest.hexdigest()

def current_motion(row,motion_names=None):
    subject=row['subject']
    filename=subject['render_key']+'.gif'
    exists=filename in motion_names if motion_names is not None else (ASSETS/'motions'/filename).is_file()
    return (exists
        and subject.get('motion_geometry_sha256')==subject.get('geometry_sha256')
        and (not row.get('visual_target') or subject.get('visual_revision')==row['visual_target'])
        and (not row.get('topic_id') or (subject.get('motion_date')==row.get('date')
            and subject.get('motion_topic_id')==row['topic_id'])))

def all_days(first,last):
    day=max(date(first,1,1),FIRST)
    while day<=min(date(last,12,31),LAST):yield day;day+=timedelta(days=1)

def save_catalog_transaction(catalog,assignments,index_data,month_plan=None):
    # 저널을 먼저 완성합니다. 중간 중단 시 다음 실행이 세 사전을 같은 상태로 복구합니다.
    transaction=PROOF/'commit-pending.json'
    payload={'subjects.json':catalog,'assignments.json':assignments,'runtime-index.json':index_data}
    if month_plan is not None:payload['month-plan.json']=month_plan
    dump(transaction,payload)
    for filename,value in payload.items():dump(ASSETS/filename,value)
    transaction.unlink()

def recover():
    path=PROOF/'commit-pending.json'
    if path.exists():
        payload=json.loads(path.read_bytes())
        if set(payload) not in ({'subjects.json','assignments.json','runtime-index.json'}, {'subjects.json','assignments.json','runtime-index.json','month-plan.json'}):raise ValueError('제작 저널 파일 형식 오류')
        for filename,value in payload.items():dump(ASSETS/filename,value)
        path.rename(PROOF/('commit-recovered-'+datetime.now().strftime('%Y%m%d%H%M%S')+'.json'))

def progress(catalog,assignment_data,index_data,first,last,failures):
    rows=index_data['dates'];chunks=[]
    # One directory snapshot replaces thousands of repeated filesystem probes.
    with os.scandir(ASSETS/'motions') as entries:
        motion_names={entry.name for entry in entries if entry.name.endswith('.gif') and entry.is_file(follow_symlinks=False)}
    topic_validation=None
    if index_data.get('monthly_topics_required'):
        from month_topics46 import load_groups,validate_topic_assignments
        topic_validation=validate_topic_assignments(load_groups(),json.loads((ASSETS/'month-plan.json').read_bytes()),rows)
    for low,high in year_chunks(2026,2099):
        days=list(all_days(low,high));prepared=[d for d in days if rows[d.isoformat()]['status']=='prepared']
        motion=[d for d in prepared if current_motion(rows[d.isoformat()],motion_names)]
        chunks.append({'first_year':low,'last_year':high,'required_days':len(days),'prepared_days':len(prepared),
            'motion_days':len(motion),'remaining_days':len(days)-len(prepared),
            'daily_art_complete':len(motion)==len(days),'regional_festivals_complete':False})
    requested=list(all_days(first,last))
    batch_complete=all(rows[d.isoformat()]['status']=='prepared' and current_motion(rows[d.isoformat()],motion_names) for d in requested)
    result={'updated_at':datetime.now(timezone.utc).isoformat(),'scope':[2026,2099],'requested_batch':[first,last],'batch_complete':batch_complete,
        'prepared_subjects':len(catalog['subjects']),'monthly_topics':topic_validation,'chunks':chunks,'failures':failures,
        'visual_redesign_target':VISUAL_REVISION,
        'prepared_motion_refresh_complete':all(row.get('subject',{}).get('visual_revision')==VISUAL_REVISION for row in rows.values() if row['status']=='prepared'),
        # Saved motion is not visual approval; remaining similar artwork is still being rebuilt.
        'visual_redesign_complete':False,
        'visual_review_status':'in_progress',
        'complete':all(c['daily_art_complete'] for c in chunks),'all_region_festivals_complete':False,
        'exe_built':False,'installer_built':False,'installed_revision':44,'github_published':False}
    dump(PROOF/'전체진행.json',result)
    return result

def caption_matches(report,rows,year,month):
    first=f'{year}-{month:02}-01'
    expected={day:(row['subject']['name'],row['subject']['render_key'],row['subject'].get('geometry_sha256'))
        for day,row in rows.items() if day.startswith(f'{year}-{month:02}-') and row['status']=='prepared'}
    actual={row['date']:(row['name'],row['render_key'],row.get('geometry_sha256')) for row in report.get('days',[])}
    return (report.get('theme')==rows[first].get('theme') and report.get('topic_id')==rows[first].get('topic_id')
        and len(report.get('days',[]))==len(expected) and actual==expected)


def render_month(renderer,year,month,rows,frames,reuse_current=False):
    from PIL import Image,ImageDraw,ImageFont
    import calendar_renderer as gpu
    folder=PROOF/f'{year}-{month:02}';folder.mkdir(parents=True,exist_ok=True)
    font=ImageFont.truetype(str(ROOT/'assets/NanumGothic-Bold.ttf'),13)
    small=ImageFont.truetype(str(ROOT/'assets/NanumGothic-Bold.ttf'),11)
    days=calendar.monthrange(year,month)[1];shots={};report=[]
    for d in range(1,days+1):
        key=f'{year}-{month:02}-{d:02}';row=rows[key]
        if row['status']!='prepared':continue
        day=date(year,month,d);country=(row.get('countries') or ['KR'])[0]
        design=design_for_date(day,country);images=[]
        reused=False
        if reuse_current and current_motion(row):
            from PIL import ImageSequence
            with Image.open(ASSETS/'motions'/(design.object_id+'.gif')) as stored:
                if stored.n_frames==frames:
                    images=[im.convert('RGBA').copy() for im in ImageSequence.Iterator(stored)];reused=True
        if not reused:
            for frame in range(frames):
                # 실제 QImage 픽셀을 PNG로 변환해 확인합니다. GIF 존재만으로 성공 처리하지 않습니다.
                from PySide6.QtCore import QBuffer,QByteArray,QIODevice
                buffer=QByteArray();device=QBuffer(buffer);device.open(QIODevice.WriteOnly)
                image=renderer.render(day,frame*gpu.PERIOD/frames,country)
                if not image.save(device,'PNG'):raise ValueError('모션 이미지 저장 실패: '+key)
                import io
                images.append(Image.open(io.BytesIO(bytes(buffer))).convert('RGBA'));device.close()
        digests={hashlib.sha256(im.tobytes()).hexdigest() for im in images}
        if not images[0].getchannel('A').getbbox() or images[0].getpixel((0,0))[3]!=0:raise ValueError('투명 배경·표시 영역 검사 실패: '+key)
        if len(digests)<2:raise ValueError('회전 프레임이 변하지 않음: '+key)
        motion=ASSETS/'motions'/(design.object_id+'.gif');motion.parent.mkdir(exist_ok=True)
        if not reused:
            pending=motion.with_suffix('.tmp.gif')
            images[0].save(pending,save_all=True,append_images=images[1:],duration=100,loop=0,disposal=2)
            preserve_artifact(motion)
            pending.replace(motion)
        row['subject']['motion_geometry_sha256']=row['subject'].get('geometry_sha256')
        row['subject']['motion_date']=key
        row['subject']['motion_topic_id']=row.get('topic_id')
        row['subject']['visual_revision']=VISUAL_REVISION
        shots[d]=images;report.append({'date':key,'name':design.title,'render_key':design.object_id,'frames':frames,
            'unique_frames':len(digests),'actual_runtime_path':True,'capture_kind':'stored_verified_runtime_frames' if reused else 'new_gpu_capture','country':country,'geometry_sha256':row['subject'].get('geometry_sha256')})
    sheets=[]
    for frame in range(frames):
        sheet=Image.new('RGB',(1200,1390),'#101817');draw=ImageDraw.Draw(sheet)
        title=rows[f'{year}-{month:02}-01'].get('theme','주제 준비 중')
        draw.text((20,12),f'{year}년 {month}월 · {title}',font=font,fill='#dff1e8')
        draw.text((20,38),f'그림·모션 {len(report)}/{days}일 · 소재 재사용 없음',font=small,fill='#a8c2b5')
        for d in range(1,days+1):
            x=(d-1)%5*240;y=(d-1)//5*188+64;key=f'{year}-{month:02}-{d:02}';row=rows[key]
            draw.text((x+14,y+163),f'{month:02}/{d:02} '+row.get('subject',{}).get('name','미준비')[:20],font=small,fill='#e0ece5')
            if d in shots:
                shot=shots[d][frame].resize((160,160),Image.Resampling.NEAREST);sheet.paste(shot,(x+36,y),shot)
            else:draw.text((x+70,y+70),'제작 예정',font=font,fill='#80958b')
        sheets.append(sheet)
    preserve_artifact(folder/'전체.png');preserve_artifact(folder/'모션.gif')
    sheets[0].save(folder/'전체.png')
    sheets[0].save(folder/'모션.gif',save_all=True,append_images=sheets[1:],duration=100,loop=0)
    result={'year':year,'month':month,'visual_revision':VISUAL_REVISION,'topic_id':rows[f'{year}-{month:02}-01'].get('topic_id'),
        'theme':title,'required_days':days,'rendered_days':len(report),'complete':len(report)==days,'days':report}
    dump(folder/'제작결과.json',result)
    return result

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--first-year',type=int,default=2026)
    parser.add_argument('--last-year',type=int,default=2099);parser.add_argument('--frames',type=int,default=24)
    parser.add_argument('--modules',nargs='+')
    parser.add_argument('--reuse-current-motions',action='store_true',help='현재 날짜·기하 해시가 일치하는 실제 저장 프레임은 재사용')
    parser.add_argument('--months',nargs='+',help='실제 수정한 월만 모션 재제작, 예: 2026-11')
    parser.add_argument('--extra-preview-keys',nargs='+',default=[],help='미배정 기존 재고 중 이번에 수정한 모형의 PNG도 갱신')
    parser.add_argument('--skip-months',nargs='+',default=[],help='시각 재작업 중인 월의 정식 모션 저장 보류')
    args=parser.parse_args()
    if not 2026<=args.first_year<=args.last_year<=2099 or not 8<=args.frames<=60:parser.error('지원 연도·프레임 범위 오류')
    selected_months=set(args.months or [])
    valid_months={f'{y}-{m:02}' for y in range(args.first_year,args.last_year+1) for m in range(1,13) if date(y,m,1)>=FIRST}
    if selected_months-valid_months:parser.error('선택한 월은 요청 연도 범위의 YYYY-MM 형식이어야 합니다')
    if set(args.skip_months)-valid_months:parser.error('보류한 월은 요청 연도 범위의 YYYY-MM 형식이어야 합니다')
    PROOF.mkdir(parents=True,exist_ok=True)
    recover()
    import shutil
    backup=ROOT/'work/10년단위제작_시작백업46';backup.mkdir(parents=True,exist_ok=True)
    for filename in ('subjects.json','assignments.json','runtime-index.json'):
        if not (backup/filename).exists():shutil.copy2(ASSETS/filename,backup/filename)
    catalog_data=json.loads((ASSETS/'subjects.json').read_bytes())
    assignment_data=json.loads((ASSETS/'assignments.json').read_bytes())
    index_data=json.loads((ASSETS/'runtime-index.json').read_bytes())
    for day_record in index_data['dates'].values():day_record['visual_target']=VISUAL_REVISION
    plan=json.loads((ASSETS/'month-plan.json').read_bytes())
    selected_keys={intent.get('render_key') for day,intent in plan['days'].items() if day[:7] in selected_months}
    selected_keys.update(args.extra_preview_keys)
    from month_topics46 import load_groups,validate_topic_assignments
    groups=load_groups()
    validate_topic_assignments(groups,plan,index_data['dates'])
    grouped=defaultdict(list)
    for row in catalog_data['subjects']:grouped[MATERIAL_GROUPS.get(row['render_key'],row['render_key'])].append(row)
    rejected_materials=[];drop=set()
    for canonical,group in grouped.items():
        if len(group)<2:continue
        keep=next((row for row in group if row['render_key']==canonical),group[0])
        for row in group:
            if row is not keep:
                drop.add(row['key']);rejected_materials.append({'key':row['key'],'name':row['name'],'canonical':canonical,'kept':keep['key']})
    if drop:
        catalog_data['subjects']=[r for r in catalog_data['subjects'] if r['key'] not in drop]
        assignment_data['assignments']=[r for r in assignment_data['assignments'] if r['subject'] not in drop]
        for day,row in list(index_data['dates'].items()):
            if row.get('subject',{}).get('key') in drop:index_data['dates'][day]={'status':'unprepared','theme':row['theme']}
        save_catalog_transaction(catalog_data,assignment_data,index_data)
        dump(PROOF/'의미중복제외.json',rejected_materials)
    catalog=SubjectCatalog(ASSETS,catalog_data['subjects']);DailyAssignments(catalog,assignment_data['assignments'])
    used={r['subject'] for r in assignment_data['assignments']};registered={r['render_key'] for r in catalog_data['subjects']}
    seen_aliases=set(catalog.aliases);pending={};rejected=[]
    for key,spec in subjects().items():
        if args.modules and metadata(key)['module'] not in args.modules:continue
        if key in registered:continue
        aliases={identity(key),identity(spec.name),identity(MATERIAL_GROUPS.get(key,key))}
        if aliases & seen_aliases:
            rejected.append({'key':key,'name':spec.name,'reason':'기존 소재 이름·동의어 중복'});continue
        seen_aliases.update(aliases);pending[key]=spec
    dump(PROOF/'중복제외.json',rejected)
    # 제작 전 정의 수를 완성품 수로 세지 않습니다.
    print(f'실제 기존 소재 {len(registered)}종 / 제작 후보 {len(pending)}종',flush=True)
    failures=[];result=progress(catalog_data,assignment_data,index_data,args.first_year,args.last_year,failures)
    from PySide6.QtWidgets import QApplication
    import numpy as np
    import calendar_renderer as gpu
    from calendar_specials import subject_for_id
    app=QApplication([]);renderer=gpu.CalendarRenderer(192);renderer.set_output_size(192)
    base=design_for_date(date(2026,12,2));original=gpu.design_for_date
    try:
        # 모형 보완 후 이전 PNG·GIF가 남아 있는 것을 새 결과로 세지 않습니다.
        registry=subjects();refreshed=False
        for row in catalog_data['subjects']:
            key=row['render_key']
            if selected_months and key not in selected_keys:continue
            if visual_owner(key) is None:continue
            if args.modules and (key not in registry or metadata(key)['module'] not in args.modules):continue
            spec=subject_for_id(key);design=replace(base,object_id=key,shape_recipe=spec.recipe,title=spec.name,accent=spec.color)
            parts=gpu.build_geometry(design)
            if not all(np.isfinite(v).all() for (v,indices),tint,metal,rough in parts):raise ValueError('보완 모형의 메시 오류: '+key)
            digest=geometry_hash(parts,key)
            if (digest==row.get('geometry_sha256') and row['name']==spec.name
                and row.get('review_scope')==spec.feature and row.get('preview_visual_revision')==VISUAL_REVISION):continue
            gpu.design_for_date=lambda *a,current=design,**kw:current
            path=ASSETS/'previews'/(key+'_'+digest[:12]+'.png')
            try:
                preserve_artifact(path)
                if not renderer.render(base.date,0).save(str(path)):raise ValueError('보완 PNG 저장 실패')
            finally:gpu.design_for_date=original
            row.update(name=spec.name,review_scope=spec.feature,preview='previews/'+path.name,preview_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),geometry_sha256=digest,preview_visual_revision=VISUAL_REVISION)
            for day_record in index_data['dates'].values():
                if day_record.get('subject',{}).get('key')==row['key']:day_record['subject']=row
            refreshed=True
        if refreshed:
            catalog=SubjectCatalog(ASSETS,catalog_data['subjects']);DailyAssignments(catalog,assignment_data['assignments'])
            save_catalog_transaction(catalog_data,assignment_data,index_data);clear()
        for year in range(args.first_year,args.last_year+1):
            for month in range(1,13):
                if date(year,month,1)<FIRST:continue
                if f'{year}-{month:02}' in args.skip_months:continue
                if selected_months and f'{year}-{month:02}' not in selected_months:continue
                days=calendar.monthrange(year,month)[1]
                if not plan['months'][f'{year}-{month:02}'].get('group_id'):continue
                month_intents=[plan['days'][f'{year}-{month:02}-{d:02}'] for d in range(1,days+1)]
                if any(intent.get('render_key') and visual_owner(intent['render_key']) is None for intent in month_intents):continue
                missing=[f'{year}-{month:02}-{d:02}' for d in range(1,days+1) if index_data['dates'][f'{year}-{month:02}-{d:02}']['status']!='prepared']
                prior=PROOF/f'{year}-{month:02}/제작결과.json'
                prior_report=json.loads(prior.read_bytes()) if prior.exists() else {}
                if (not missing and prior_report.get('complete') and caption_matches(prior_report,index_data['dates'],year,month)
                    and all(current_motion(index_data['dates'][f'{year}-{month:02}-{d:02}']) for d in range(1,days+1))):continue
                new_rows=[];new_assignments=[];new_index={}
                for day_key in missing:
                    intent=plan['days'][day_key]
                    wanted=intent.get('render_key')
                    # 그 달 주제에 명시적으로 배정한 소재만 제작합니다.
                    # 미준비·실패한 소재를 다른 분야 그림으로 메우지 않습니다.
                    if wanted not in pending:continue
                    kind=intent.get('event_kind');keys=[wanted]
                    accepted=False
                    for key in keys:
                        pending.pop(key);spec=subject_for_id(key);meta=metadata(key)
                        design=replace(base,object_id=key,shape_recipe=spec.recipe,title=spec.name,accent=spec.color)
                        try:
                            parts=gpu.build_geometry(design)
                            for (v,i),tint,metal,rough in parts:
                                if not np.isfinite(v).all() or len(v)==0 or len(i)==0 or i.max()>=len(v):raise ValueError('유효하지 않은 실제 메시')
                            gpu.design_for_date=lambda *a,current=design,**kw:current
                            path=ASSETS/'previews'/(key+'.png')
                            image=renderer.render(base.date,0)
                            preserve_artifact(path)
                            if not image.save(str(path)):raise ValueError('투명 PNG 저장 실패')
                            digest=hashlib.sha256(path.read_bytes()).hexdigest()
                            if digest in catalog.images or any(r['preview_sha256']==digest for r in new_rows):raise ValueError('동일 그림 중복')
                            row=dict(key='builtin:'+key,name=spec.name,aliases=[key],preview='previews/'+key+'.png',preview_sha256=digest,
                                renderer='builtin_object',render_key=key,event_kinds=meta['event_kinds'],material_key=key,
                                source=meta.get('source_info',{}).get('source','46차 자체 입체 모형'),
                                license=meta.get('source_info',{}).get('license','프로젝트 라이선스'),
                                review_scope=spec.feature,geometry_sha256=geometry_hash(parts,key),preview_visual_revision=VISUAL_REVISION)
                            if meta.get('source_info'):row['source_info']=meta['source_info']
                            SubjectCatalog(ASSETS,[row])
                        except Exception as error:
                            failures.append({'date':day_key,'key':key,'name':spec.name,'error':str(error),'traceback':traceback.format_exc(limit=4)})
                            print('제작 제외: '+spec.name+' / '+str(error),flush=True);continue
                        finally:gpu.design_for_date=original
                        new_rows.append(row)
                        assigned_kind=kind if kind in meta['event_kinds'] else None
                        if kind and not assigned_kind:raise ValueError('주제 계획의 행사 종류와 실제 소재가 다름: '+day_key)
                        new_assignments.append(dict(date=day_key,subject=row['key'],event_kind=assigned_kind,
                            countries=intent['countries'],topic_id=intent['topic_id']))
                        new_index[day_key]=dict(date=day_key,status='prepared',theme=intent['theme'],subject=row,
                            visual_target=VISUAL_REVISION,
                            topic_id=intent['topic_id'],planned_render_key=wanted,festival_exception=intent['festival_exception'],
                            countries=intent['countries'],event_kind=assigned_kind)
                        accepted=True;break
                    if not accepted:continue
                # 실제 날짜 선택 함수가 읽는 메모리 사전에 연결한 뒤 정상 렌더 경로로 촬영합니다.
                runtime_index().update(new_index)
                capture_rows={**index_data['dates'],**new_index}
                validate_topic_assignments(groups,plan,capture_rows)
                if not any(capture_rows[f'{year}-{month:02}-{d:02}']['status']=='prepared' for d in range(1,days+1)):
                    continue
                month_result=render_month(renderer,year,month,capture_rows,args.frames,args.reuse_current_motions)
                # 날짜를 재배정한 기존 그림도 새 모션의 날짜·주제를 재고 사전에 보존합니다.
                inventory={row['render_key']:row for row in catalog_data['subjects']}
                for d in range(1,days+1):
                    captured=capture_rows[f'{year}-{month:02}-{d:02}']
                    if captured['status']=='prepared' and captured['subject']['render_key'] in inventory:
                        inventory[captured['subject']['render_key']].update(captured['subject'])
                if new_rows:
                    combined={'schema_version':1,'subjects':catalog_data['subjects']+new_rows}
                    combined_assignments={**assignment_data,'assignments':sorted(assignment_data['assignments']+new_assignments,key=lambda row:row['date'])}
                    verified=SubjectCatalog(ASSETS,combined['subjects']);DailyAssignments(verified,combined_assignments['assignments'])
                    index_data['dates'].update(new_index)
                    save_catalog_transaction(combined,combined_assignments,index_data)
                    catalog_data=combined;assignment_data=combined_assignments;catalog=verified
                    registered.update(r['render_key'] for r in new_rows)
                else:
                    # 모형만 보완한 기존 날짜의 새 모션 연결도 저장합니다.
                    save_catalog_transaction(catalog_data,assignment_data,index_data)
                result=progress(catalog_data,assignment_data,index_data,args.first_year,args.last_year,failures)
                print(f'월별 저장: {year}-{month:02} / 실제 {month_result["rendered_days"]}/{days}일 / 후보 남음 {len(pending)}',flush=True)
    finally:gpu.design_for_date=original;renderer.close();clear()
    # 한 묶음이 덜 끝나도 전체 2099년 범위를 표시합니다. 모자란 자원을 반복으로 채우지 않습니다.
    result=progress(catalog_data,assignment_data,index_data,args.first_year,args.last_year,failures)
    with (ROOT/'docs/10년단위_날짜별제작46.csv').open('w',encoding='utf-8-sig',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['날짜','상태','소재','모션'])
        for day in all_days(2026,2099):
            row=index_data['dates'][day.isoformat()];subject=row.get('subject',{})
            writer.writerow([day.isoformat(),row['status'],subject.get('name',''),
                bool(subject.get('render_key')) and (ASSETS/'motions'/(subject['render_key']+'.gif')).is_file()])
    print(json.dumps({k:v for k,v in result.items() if k!='failures'}|{'failure_count':len(failures)},ensure_ascii=False),flush=True)

if __name__=='__main__':main()
