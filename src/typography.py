"""번들 나눔고딕 Bold 글꼴을 앱과 투명 렌더에서 동일하게 사용합니다."""
from pathlib import Path
import sys
from PySide6.QtGui import QFont,QFontDatabase

_family = None
_fallbacks = []
FONT_FILES=('NotoSans.ttf','NotoSansArabic.ttf','NotoSansDevanagari.ttf','NotoSansThai.ttf',
            'NotoSansJP.ttf','NotoSansSC.ttf','NotoSansTC.ttf')

def register_fonts():
    """필수 파일이나 Qt 등록 실패를 숨기지 않고 시작 오류로 전달합니다."""
    global _family,_fallbacks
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
        fallbacks=[]
        for filename in FONT_FILES:
            path=root/'fonts'/filename
            identity=QFontDatabase.addApplicationFont(str(path))
            found=QFontDatabase.applicationFontFamilies(identity) if identity>=0 else []
            if not found:raise RuntimeError('Required bundled font could not be loaded: '+str(path))
            fallbacks.append(found[0])
        _fallbacks=fallbacks
        # General text has bundled fallback fonts; emoji stays on its own path.
        available=set(QFontDatabase.families())
        emoji=[name for name in ('Segoe UI Emoji','Noto Color Emoji','Apple Color Emoji') if name in available]
        if emoji:QFontDatabase.setApplicationEmojiFontFamilies(emoji)
        _family=families[0]
    return _family

def app_font(pixels=None,weight=QFont.Weight.Normal):
    family=register_fonts()
    font=QFont(family,10,weight)
    from i18n import get_language
    language=get_language()
    preferred={'ja':'Noto Sans JP','zh-Hans':'Noto Sans SC','zh-Hant':'Noto Sans TC',
        'ar':'Noto Sans Arabic','hi':'Noto Sans Devanagari','th':'Noto Sans Thai'}.get(language,'Noto Sans')
    names=([family] if language=='ko' else [preferred,family])+_fallbacks+['Segoe UI Emoji','Segoe UI Symbol']
    font.setFamilies(list(dict.fromkeys(names)))
    if pixels is not None:font.setPixelSize(pixels)
    font.setStyleStrategy(font.styleStrategy() | QFont.StyleStrategy.NoSubpixelAntialias)
    return font
