"""완성된 단일 EXE의 필수 코드·자산을 실제 압축 목차와 내용으로 확인합니다."""
import argparse,hashlib,json,sys
from pathlib import Path
from PyInstaller.archive.readers import CArchiveReader
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from app_version import VERSION

def verify(path):
    archive=CArchiveReader(str(path))
    names={name.replace('\\','/'):name for name in archive.toc}
    required=['assets/NanumGothic-Regular.ttf','assets/NanumGothic-Bold.ttf',
              'assets/emoji17/index.json','assets/emoji17/LICENSE','assets/emoji17/LICENSE-GRAPHICS',
              'assets/daily-subjects/regional-specials.json','assets/daily-subjects/scope.json',
              'assets/daily-subjects/monthly-editorial-reviews.json','assets/design-channel47.json',
              'assets/orbit_weather_guard.dll','assets/astryx-theme.exe']
    missing=[name for name in required if name not in names]
    if missing:raise ValueError('EXE 필수 파일 누락: '+str(missing))
    def data(name):return json.loads(archive.extract(names[name]))
    emoji=data('assets/emoji17/index.json')
    specials=data('assets/daily-subjects/regional-specials.json')
    code=archive.open_embedded_archive(next(name for name in archive.toc if name.lower().endswith('.pyz')))
    for module in ('design_sync47','emoji_widgets47','daily_runtime46','notice_format','update_widgets','app_version'):
        if module not in code.toc:raise ValueError('EXE 필수 모듈 누락: '+module)
    version=code.extract('app_version')
    if VERSION not in version.co_consts:raise ValueError('EXE 프로그램 버전 불일치')
    return {'ok':True,'version':VERSION,'bytes':path.stat().st_size,
            'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'emoji_sequences':len(emoji['sequences']),
            'emoji_pngs':sum(name.startswith('assets/emoji17/') and name.endswith('.png') for name in names),
            'regional_specials':len(specials['dates']),'required_assets':required,
            'installed':False}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('exe',type=Path);parser.add_argument('--report',type=Path,required=True)
    args=parser.parse_args();report=verify(args.exe)
    args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
