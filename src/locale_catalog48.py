"""Bundled UI translation catalogs; user conversation data never enters a catalog."""
from pathlib import Path
from functools import lru_cache
from string import Formatter
import json,sys,hashlib

LANGUAGES=(('ko','한국어'),('en','English'),('ja','日本語'),('zh-Hans','简体中文'),
    ('zh-Hant','繁體中文'),('es','Español'),('fr','Français'),('de','Deutsch'),
    ('pt-BR','Português (Brasil)'),('it','Italiano'),('ru','Русский'),('uk','Українська'),
    ('tr','Türkçe'),('pl','Polski'),('nl','Nederlands'),('id','Bahasa Indonesia'),
    ('vi','Tiếng Việt'),('th','ไทย'),('ar','العربية'),('hi','हिन्दी'))
RTL_LANGUAGES=frozenset(('ar',))

def root():return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/locales'

def fields(text):
    return sorted((name,spec,conversion) for _,name,spec,conversion in Formatter().parse(text) if name is not None)

def unique_object(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise ValueError('Duplicate translation key')
        result[key]=value
    return result


def review_fingerprints(source, strings):
    """Bind a review receipt to both source meanings and translated text."""
    def digest(value):
        body=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        return hashlib.sha256(body).hexdigest()
    return {'source_sha256':digest(source),'strings_sha256':digest(strings)}


def catalog_ready(catalog, source):
    strings=catalog.get('strings',{})
    review=catalog.get('review')
    if (catalog.get('review_state')!='ready' or set(strings)!=set(source)
            or not isinstance(review,dict) or type(review.get('reviewed_entries')) is not int
            or review['reviewed_entries']!=len(source)):
        return False
    return all(review.get(key)==value for key,value in review_fingerprints(source,strings).items())

@lru_cache(maxsize=20)
def read_catalog(language,directory=None):
    if language not in dict(LANGUAGES) or language in ('ko','en'):raise ValueError('Invalid translation language')
    path=(Path(directory) if directory is not None else root())/(language+'.json')
    if path.stat().st_size>512*1024:raise ValueError('Translation catalog too large')
    value=json.loads(path.read_bytes(),object_pairs_hook=unique_object)
    if (not isinstance(value,dict) or type(value.get('schema_version')) is not int
            or value.get('schema_version')!=1 or value.get('language')!=language
            or value.get('review_state') not in ('draft','ready')):
        raise ValueError('Translation catalog identity or review state mismatch')
    entries=value.get('strings')
    if not isinstance(entries,dict) or len(entries)>2000:raise ValueError('Translation entries invalid')
    for key,text in entries.items():
        if not isinstance(key,str) or not isinstance(text,str) or not key or not text or len(text)>8000:
            raise ValueError('Translation text invalid')
        if fields(key)!=fields(text):raise ValueError('Translation format fields mismatch')
    return value

def statuses(source,directory=None):
    result=[]
    for code,name in LANGUAGES:
        if code in ('ko','en'):
            result.append({'code':code,'name':name,'translated':len(source),'required':len(source),'available':True,'state':'built_in'})
            continue
        try:
            catalog=read_catalog(code,str(directory) if directory is not None else None)
            keys=set(catalog['strings']);matched=len(keys&set(source))
            available=catalog_ready(catalog,source)
            result.append({'code':code,'name':name,'translated':matched,'required':len(source),
                'available':available,'state':('review_stale' if catalog['review_state']=='ready' and not available else catalog['review_state']),'unknown_keys':len(keys-set(source))})
        except (OSError,ValueError,TypeError):
            result.append({'code':code,'name':name,'translated':0,'required':len(source),'available':False,'state':'missing_or_invalid'})
    return result

def require_release_catalogs(source,directory=None):
    report=statuses(source,directory)
    missing=[row['code'] for row in report if not row['available']]
    if missing:raise ValueError('20개 언어의 번역·검토가 필요합니다: '+', '.join(missing))
    return report
