"""번들 나눔고딕 Bold 글꼴을 앱과 투명 렌더에서 동일하게 사용합니다."""
from pathlib import Path
import sys
from PySide6.QtGui import QFont,QFontDatabase

_family = None

def register_fonts():
    """필수 파일이나 Qt 등록 실패를 숨기지 않고 시작 오류로 전달합니다."""
    global _family
    if _family is None:
        root=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets'
        for style in ('Regular','Medium','SemiBold'):
            path=root/('SUIT-'+style+'.ttf')
            if not path.is_file():raise RuntimeError('필수 SUIT 글꼴 누락: '+str(path))
            identity=QFontDatabase.addApplicationFont(str(path))
            if identity<0 or 'SUIT' not in QFontDatabase.applicationFontFamilies(identity):
                raise RuntimeError('필수 SUIT 글꼴 등록 실패: '+str(path))
        families=[]
        for filename in ('NanumGothic-Regular.ttf','NanumGothic-Bold.ttf'):
            path=root/filename
            identity=QFontDatabase.addApplicationFont(str(path))
            found=QFontDatabase.applicationFontFamilies(identity) if identity>=0 else []
            if not found:raise RuntimeError('필수 나눔고딕 글꼴 등록 실패: '+str(path))
            families=found
        # 일반 한글은 나눔고딕을 유지하고 컬러 기호는 Windows 이모지 글꼴로 분리합니다.
        available=set(QFontDatabase.families())
        emoji=[name for name in ('Segoe UI Emoji','Noto Color Emoji','Apple Color Emoji') if name in available]
        if emoji:QFontDatabase.setApplicationEmojiFontFamilies(emoji)
        _family=families[0]
    return _family

def app_font(pixels=None,weight=QFont.Weight.Normal):
    family=register_fonts()
    font=QFont(family,10,weight)
    font.setFamilies([family,'Segoe UI Emoji','Segoe UI Symbol'])
    if pixels is not None:font.setPixelSize(pixels)
    font.setStyleStrategy(font.styleStrategy() | QFont.StyleStrategy.NoSubpixelAntialias)
    return font
