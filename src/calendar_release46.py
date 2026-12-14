"""전체 그림이 준비된 뒤에도 이전 디자인·날짜의 모션을 배포하지 않습니다."""
from pathlib import Path
import json
from daily_subjects import SubjectNotPrepared,DAY_COUNT

def verify_motions(folder, *, require_complete=True):
    from PIL import Image
    folder=Path(folder);data=json.loads((folder/'runtime-index.json').read_bytes())
    rows=data['dates'];target=data.get('visual_redesign_target')
    if not target or (require_complete and len(rows)!=DAY_COUNT):raise SubjectNotPrepared('배포 보류: 전체 날짜의 새 디자인 기준이 없습니다.')
    if not require_complete:
        rows={day:row for day,row in rows.items() if row.get('status')=='prepared'}
        if not rows:raise SubjectNotPrepared('배포 보류: 사용할 수 있는 날짜 모션이 없습니다.')
    failures=[]
    for day,row in rows.items():
        s=row.get('subject',{});path=folder/'motions'/(s.get('render_key','')+'.gif')
        if not path.resolve().is_relative_to((folder/'motions').resolve()):
            raise SubjectNotPrepared('배포 보류: 모션 파일 경로 범위 오류')
        if (row.get('status')!='prepared' or s.get('visual_revision')!=target
            or s.get('motion_date')!=day or s.get('motion_topic_id')!=row.get('topic_id')
            or not s.get('geometry_sha256') or s.get('motion_geometry_sha256')!=s['geometry_sha256']
            or not path.is_file()):
            failures.append(day);continue
        try:
            with Image.open(path) as motion:
                if motion.n_frames<24:failures.append(day)
        except (OSError,ValueError):failures.append(day)
    if failures:raise SubjectNotPrepared(f'배포 보류: 새 디자인과 날짜가 일치하는 24프레임 모션 {len(failures):,}일 미완료. 첫 날짜: {failures[0]}')
    return {'verified_motion_days':len(rows),'visual_revision':target,'minimum_frames':24}
