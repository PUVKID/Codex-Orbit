"""검증된 소스에서 단일 실행 파일과 현재 사용자용 설치본을 만듭니다."""
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading
import tempfile
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[1]


def distributable_catalogs(folder):
    """Leave authoring files intact; exclude explicitly held artwork in shipping data."""
    folder = Path(folder)
    names = ('subjects.json', 'assignments.json', 'runtime-index.json', 'regional-specials.json')
    values = {name: json.loads((folder / name).read_bytes()) for name in names}
    held = {row['render_key'] for row in values['subjects.json']['subjects']
            if row.get('source_info', {}).get('original_artwork_rights', {}).get('status')
            == 'not_cleared_by_this_record'}
    held_ids = {row['key'] for row in values['subjects.json']['subjects'] if row['render_key'] in held}
    values['subjects.json']['subjects'] = [row for row in values['subjects.json']['subjects']
                                          if row['render_key'] not in held]
    values['assignments.json']['assignments'] = [row for row in values['assignments.json']['assignments']
                                                if row['subject'] not in held_ids]
    withheld_dates = []
    for day, row in list(values['runtime-index.json']['dates'].items()):
        if row.get('subject', {}).get('render_key') in held:
            withheld_dates.append(day)
            values['runtime-index.json']['dates'][day] = {
                'date': day, 'status': 'unprepared', 'theme': row.get('theme', ''),
                'topic_id': row.get('topic_id'), 'planned_render_key': row['subject']['render_key'],
                'festival_exception': False}
    regional = values['regional-specials.json']['dates']
    for day, row in list(regional.items()):
        if row.get('subject', {}).get('render_key') in held:
            withheld_dates.append(day)
            del regional[day]
    report = {'held_render_keys': sorted(held), 'withheld_dates': sorted(set(withheld_dates)),
              'source_artwork_modified': False, 'all_artwork_complete': False}
    return values, report


def run(argv, name, timeout):
    """실제 인자와 종료 결과를 별도 파일에 보존합니다."""
    started = time.time()
    build_env = os.environ.copy()
    base_python = Path(sys.base_prefix)
    windows = Path(os.environ.get('SystemRoot', r'C:\Windows'))
    # 외부 PDF 도구 등의 동명 ICU DLL이 Qt 의존성으로 들어오지 않게 합니다.
    build_env['PATH'] = os.pathsep.join(map(str, [Path(sys.executable).parent, base_python,
                                                windows / 'System32', windows]))
    process = subprocess.Popen(argv, cwd=ROOT, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, shell=False, env=build_env)
    captured = bytearray()
    total_bytes = 0
    def collect():
        nonlocal total_bytes
        while True:
            chunk = process.stdout.read(65536)
            if not chunk:
                break
            total_bytes += len(chunk)
            captured.extend(chunk[:max(0, 524288 - len(captured))])
    reader = threading.Thread(target=collect, daemon=True)
    reader.start()
    timed_out = False
    try:
        exit_code = process.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15)
        exit_code = process.wait(timeout=15)
    reader.join(timeout=5)
    process.stdout.close()
    raw = bytes(captured)
    (ROOT / 'work' / (name + '.raw')).write_bytes(raw)
    try:
        decoded = raw.decode('utf-8')
        valid_utf8 = True
    except UnicodeDecodeError:
        decoded = raw.decode('utf-8', errors='replace')
        valid_utf8 = False
    output = decoded.encode('utf-8')
    (ROOT / 'work' / (name + '.log')).write_bytes(output)
    record = {'argv': argv, 'cwd': str(ROOT), 'exit_code': exit_code, 'timed_out': timed_out,
              'started_at': started, 'elapsed_seconds': time.time() - started,
              'output_bytes': total_bytes, 'captured_bytes': len(raw),
              'valid_utf8': valid_utf8, 'output_truncated': total_bytes > len(raw)}
    (ROOT / 'work' / (name + '.json')).write_text(
        json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(record, ensure_ascii=False), flush=True)
    if exit_code or timed_out:
        print(output[-7000:].decode('utf-8', errors='replace'))
        raise SystemExit(exit_code or 1)


def copy_runtime_assets(source, destination):
    """기존 실행 자산 범위를 유지하고 내부 생성 기록 두 개만 제외합니다."""
    source = Path(source)
    destination = Path(destination)
    excluded = {Path('atom3d/creation_report.json'), Path('icons3d/direct_validation.json')}

    def ignore(directory, names):
        relative = Path(directory).relative_to(source)
        return [name for name in names if relative / name in excluded]

    jobs=[]
    def tree(origin,target):
        for directory,_,names in os.walk(origin):
            relative=Path(directory).relative_to(source)
            output=destination/relative;output.mkdir(parents=True,exist_ok=True)
            for name in names:
                if relative/name not in excluded:jobs.append((Path(directory)/name,output/name))
    for item in source.iterdir():
        if item.name == 'elements3d':
            continue
        if item.name == 'daily-subjects':
            # 상속 원본·미검토 외부 후보는 납품하지 않고 확정 사전의 실제 참조만 복사합니다.
            target=destination/item.name;target.mkdir()
            catalogs, withholding = distributable_catalogs(item)
            catalog=catalogs['subjects.json']
            for name, value in catalogs.items():
                (target/name).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')
            (target/'release-artwork-state.json').write_text(
                json.dumps(withholding,ensure_ascii=False,indent=2),encoding='utf-8')
            for name in ('month-plan.json','production-batches.json','scope.json',
                         'monthly-editorial-reviews.json'):
                if not (item/name).is_file():raise ValueError('월별 주제·실제 제작 묶음 사전 누락: '+name)
                shutil.copy2(item/name,target/name)
            shutil.copytree(item/'topic-groups',target/'topic-groups')
            for row in catalog['subjects']:
                relative=Path(row['preview']);origin=(item/relative).resolve()
                if not origin.is_relative_to(item.resolve()):raise ValueError('그림 경로 범위 오류')
                output=target/relative;output.parent.mkdir(parents=True,exist_ok=True);jobs.append((origin,output))
            external_path=item/'external-models.json'
            if external_path.exists():
                external=json.loads(external_path.read_bytes())
                keys={row['render_key'] for row in catalog['subjects'] if row['renderer']=='mesh_npz'}
                selected={key:value for key,value in external['models'].items() if key in keys and value.get('subject_reviewed') is True}
                if keys!=set(selected):raise ValueError('확정하지 않은 외부 소재의 배포 참조')
                (target/'external-models.json').write_text(json.dumps({'schema_version':1,'models':selected},ensure_ascii=False),encoding='utf-8')
                for row in selected.values():
                    relative=Path(row['file']);origin=(item/relative).resolve()
                    if not origin.is_relative_to(item.resolve()):raise ValueError('메시 경로 범위 오류')
                    output=target/relative;output.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(origin,output)
            continue
        if item.is_dir():
            tree(item,destination/item.name)
        else:
            jobs.append((item,destination/item.name))
    # 서로 다른 출력 파일의 디스크 대기만 병렬 처리합니다. 실패는 빌드로 전달합니다.
    def copy(pair):shutil.copy2(*pair)
    with ThreadPoolExecutor(max_workers=12) as pool:
        for _ in pool.map(copy,jobs):pass

