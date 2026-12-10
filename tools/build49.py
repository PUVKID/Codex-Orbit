"""49차 기능 업데이트를 배포합니다. 전체 그림 제작 완료와 구분합니다."""
from pathlib import Path
import tempfile
import argparse,os,shutil,sys,json,hashlib,zipfile,re
from build_common49 import ROOT,copy_runtime_assets,distributable_catalogs,run

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--compiler',type=Path,required=True)
    parser.add_argument('--runtime-assets',type=Path,help='이번 차수에서 이미 복사·검증한 자산 재사용')
    parser.add_argument('--output-subdirectory',help='잠긴 이전 산출물을 건드리지 않고 새 폴더에 제작')
    args=parser.parse_args()
    if not args.compiler.is_file():raise ValueError('확인한 설치 컴파일러가 필요합니다.')
    for name in ('orbit_weather_guard.dll','astryx-theme.exe'):
        path=ROOT/'assets'/name
        if not path.is_file() or path.stat().st_size==0:raise ValueError('기존 검증 네이티브 자원 누락: '+name)
    sys.path.insert(0,str(ROOT/'src'))
    from daily_subjects import DailyAssignments
    from app_version import VERSION,REVISION
    from i18n import _EN
    from locale_catalog48 import require_release_catalogs
    # The user requested twenty languages before this formal functional release.
    # Draft catalogs must not be shipped as completed language support.
    locale_report=require_release_catalogs(_EN)
    from design_names48 import name_coverage
    name_source=json.loads((ROOT/'assets/daily-subjects/subjects.json').read_bytes())['subjects']
    # UI language readiness is mandatory above. Artwork translations are a
    # separately delivered catalog: keep the verified original name when a
    # translation is absent, and record that coverage without claiming it done.
    name_report=name_coverage(name_source)
    # Numbered local revisions must agree; ordinary downloaded checkout names are valid.
    if ROOT.name.endswith('차') and ROOT.name[:-1].isdigit() and ROOT.name!=str(REVISION)+'차':
        raise ValueError('작업 차수와 프로그램 버전이 다릅니다.')
    if 'AppVersion='+VERSION not in (ROOT/'tools/installer49.iss').read_text(encoding='utf-8'):
        raise ValueError('설치본 버전이 프로그램과 다릅니다.')
    # 제작기와 동시에 실행하더라도 검증 뒤 다른 사전을 묶지 않습니다.
    tracked=[*sorted((ROOT/'src').glob('*.py')),
             *sorted((ROOT/'assets/daily-subjects').glob('*.json')),
             *sorted((ROOT/'assets/locales').glob('*.json')),
             *sorted((ROOT/'assets/design-names').glob('*.json')),
             *sorted(path for path in (ROOT/'assets/fonts').glob('*') if path.is_file()),
             *sorted((ROOT/'assets/daily-subjects/topic-groups').glob('*.json'))]
    frozen={path:hashlib.sha256(path.read_bytes()).hexdigest() for path in tracked}
    (ROOT/'evidence').mkdir(exist_ok=True)
    (ROOT/'work').mkdir(exist_ok=True)
    (ROOT/'evidence/기능배포_그림이름현황49.json').write_text(
        json.dumps(name_report,ensure_ascii=False,indent=2),encoding='utf-8')
    readiness=DailyAssignments.load(ROOT/'assets/daily-subjects').require_app_release_ready()
    (ROOT/'evidence/기능배포_그림현황49.json').write_text(json.dumps(readiness,ensure_ascii=False,indent=2),encoding='utf-8')
    release=ROOT/'배포';release.mkdir(exist_ok=True)
    versioned=release/VERSION;versioned.mkdir(exist_ok=True)
    if args.output_subdirectory:
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,64}',args.output_subdirectory):
            raise ValueError('배포 하위 폴더 이름이 올바르지 않습니다.')
        versioned=versioned/args.output_subdirectory;versioned.mkdir(exist_ok=True)
    runtime=args.runtime_assets
    if runtime is None:
        runtime=Path(tempfile.mkdtemp(prefix='runtime-assets49-',dir=ROOT/'work'))
        print(json.dumps({'stage':'copy_runtime','runtime':str(runtime)},ensure_ascii=False),flush=True)
        copy_runtime_assets(ROOT/'assets',runtime)
    else:
        runtime=runtime.resolve()
        if not runtime.is_dir() or not runtime.is_relative_to((ROOT/'work').resolve()):
            raise ValueError('이번 차수 작업 폴더의 자산만 재사용할 수 있습니다.')
        expected, withholding = distributable_catalogs(ROOT/'assets/daily-subjects')
        for name, value in expected.items():
            if json.loads((runtime/'daily-subjects'/name).read_bytes()) != value:
                raise ValueError('재사용 배포 사전이 다릅니다: '+name)
        required=('month-plan.json','production-batches.json','scope.json','monthly-editorial-reviews.json')
        for name in required:
            if (runtime/'daily-subjects'/name).read_bytes()!=(ROOT/'assets/daily-subjects'/name).read_bytes():
                raise ValueError('재사용 자산의 달력 사전이 다릅니다: '+name)
        for directory,pattern in (('locales','*.json'),('design-names','*.json'),('fonts','*')):
            for source in (ROOT/'assets'/directory).glob(pattern):
                if not source.is_file():continue
                candidate=runtime/directory/source.name
                if not candidate.is_file() or candidate.read_bytes()!=source.read_bytes():
                    raise ValueError('Reused language/font asset differs: '+directory+'/'+source.name)
        print(json.dumps({'stage':'reuse_verified_runtime','version':VERSION},ensure_ascii=False),flush=True)
    if any(hashlib.sha256(path.read_bytes()).hexdigest()!=digest for path,digest in frozen.items()):
        raise ValueError('검증 중 소스 또는 날짜 사전이 변경됐습니다. 기능 빌드를 다시 시작해 주세요.')
    os.environ['ORBIT_RUNTIME_ASSETS']=str(runtime)
    os.environ['PYINSTALLER_CONFIG_DIR']=str(ROOT/'work/pyinstaller-cache49')
    os.environ['PYTHONUTF8']='1';os.environ['PYTHONIOENCODING']='utf-8'
    run([sys.executable,'-m','PyInstaller','--noconfirm','--distpath',str(versioned),'--workpath',str(ROOT/'work/pyinstaller49'),str(ROOT/'tools/orbit49.spec')],'build-exe49-'+VERSION,1800)
    for source,name in [('assets/사용법.md','사용법.md'),('assets/기본_지침.md','기본_지침.md'),('README.md','배포안내.md'),
                        ('README.en.md','Usage.en.md'),('assets/calendar-art/themes.md','연도별_월_테마.md'),
                        ('assets/calendar-art/themes.csv','연도별_월_테마.csv'),('docs/연도별_월별_테마_전체.md','연도별_월별_테마_전체.md'),
                        ('docs/연도별_월별_테마_전체.csv','연도별_월별_테마_전체.csv')]:
        shutil.copy2(ROOT/source,release/name)
    with zipfile.ZipFile(ROOT/'assets/라이선스.zip') as archive:
        target=(release/'라이선스').resolve()
        for entry in archive.infolist():
            if not (target/entry.filename).resolve().is_relative_to(target):raise ValueError('라이선스 압축 경로 범위 오류')
        archive.extractall(target)
    run([str(args.compiler),'/DOrbitBinaryFile='+str(versioned/'CodexOrbit.exe'),'/O'+str(versioned),str(ROOT/'tools/installer49.iss')],'build-installer49-'+VERSION,300)
    rows=[]
    for name in ('CodexOrbit.exe','CodexOrbit-Setup.exe'):
        path=versioned/name
        rows.append({'name':name,'path':str(path.relative_to(ROOT)),'version':VERSION,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    (ROOT/'evidence/배포49_메타.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(rows,ensure_ascii=False))

if __name__=='__main__':main()
