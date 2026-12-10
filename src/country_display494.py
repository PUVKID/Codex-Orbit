"""Locale-aware labels for confirmed territories and known locality names."""
from functools import lru_cache
import json
from pathlib import Path
import sys
import unicodedata


@lru_cache(maxsize=1)
def _names():
    base = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parents[1]))
    file = base / 'assets/locales/territory-names494.json'
    try:
        return json.loads(file.read_bytes())['names']
    except (OSError, ValueError, KeyError):
        return {}


def territory_name(code, language, fallback=''):
    return _names().get(language, {}).get(code, fallback)


# Keep location identities and coordinates untouched. Aliases below are scoped to
# the confirmed Korean territory, so a similarly named foreign city is unaffected.
_SUWON = {
    'ko': ('경기도', '수원시'),
    'en': ('Gyeonggi-do', 'Suwon'),
    'ja': ('京畿道', '水原市'),
    'zh-Hans': ('京畿道', '水原市'),
    'zh-Hant': ('京畿道', '水原市'),
    'es': ('Gyeonggi', 'Suwon'),
    'fr': ('Gyeonggi', 'Suwon'),
    'de': ('Gyeonggi-do', 'Suwon'),
    'pt-BR': ('Gyeonggi', 'Suwon'),
    'it': ('Gyeonggi', 'Suwon'),
    'ru': ('Кёнгидо', 'Сувон'),
    'uk': ('Кьонґідо', 'Сувон'),
    'tr': ('Gyeonggi', 'Suwon'),
    'pl': ('Gyeonggi', 'Suwon'),
    'nl': ('Gyeonggi', 'Suwon'),
    'id': ('Gyeonggi', 'Suwon'),
    'vi': ('Gyeonggi', 'Suwon'),
    'th': ('คย็องกี', 'ซูว็อน'),
    'ar': ('غيونغي', 'سوون'),
    'hi': ('ग्योंग्गी', 'सुवोन'),
}
_GYEONGGI_ALIASES = ('경기도', 'Gyeonggi', 'Gyeonggi-do', 'Gyeonggi Province', '京畿道')
_SUWON_ALIASES = ('수원', '수원시', 'Suwon', 'Suwon-si', '水原市')


def _canonical(value):
    return unicodedata.normalize('NFKC', value).strip().casefold()


def _matches_suwon(prefix):
    parts = tuple(_canonical(part) for part in prefix.split(' · '))
    aliases = (
        frozenset(map(_canonical, _GYEONGGI_ALIASES)),
        frozenset(map(_canonical, _SUWON_ALIASES)),
    )
    return len(parts) == 2 and all(group.intersection(parts) for group in aliases)


def localized_place_label(label, code, language, aliases=()):
    """Localize known parts of a displayed location without changing its identity."""
    target = territory_name(code, language)
    if not label or not target:
        return label
    prefix, separator, country = label.rpartition(' · ')
    if not separator:
        prefix, country = '', label
    recognized = {_canonical(row[code]) for row in _names().values() if code in row}
    recognized.update(_canonical(value) for value in aliases if value)
    if _canonical(country) not in recognized:
        return label
    if code == 'KR' and language in _SUWON and _matches_suwon(prefix):
        province, city = _SUWON[language]
        prefix = ' · '.join((province, city) if language == 'ko' else (city, province))
    return prefix + separator + target
