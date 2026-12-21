"""Reviewed artwork names, independent of UI labels and stable material IDs."""
from pathlib import Path
from functools import lru_cache
import json,re,sys
from locale_catalog48 import LANGUAGES,unique_object
from i18n import get_language,translate as t

LANGUAGE_CODES=frozenset(code for code,_ in LANGUAGES)
MAX_BYTES=16*1024*1024

def root():
    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/design-names'

def _text(value):
    return isinstance(value,str) and 1<=len(value)<=200 and bool(value.strip()) and not any(ord(c)<32 for c in value)

def validate_localizations(value):
    if (not isinstance(value,dict) or len(value)>len(LANGUAGE_CODES)
            or any(code not in LANGUAGE_CODES or not _text(text) for code,text in value.items())):
        raise ValueError('Invalid artwork name localizations')
    return dict(value)

@lru_cache(maxsize=20)
def load_names(language,directory=None):
    if language not in LANGUAGE_CODES:raise ValueError('Invalid artwork name language')
    path=(Path(directory) if directory is not None else root())/(language+'.json')
    try:
        with path.open('rb') as source:raw=source.read(MAX_BYTES+1)
        if len(raw)>MAX_BYTES:raise ValueError('Artwork name catalog too large')
        value=json.loads(raw,object_pairs_hook=unique_object)
        if (not isinstance(value,dict) or type(value.get('schema_version')) is not int
                or value['schema_version']!=1 or value.get('language')!=language
                or not isinstance(value.get('names'),dict) or len(value['names'])>60000):
            raise ValueError('Artwork name catalog identity or structure mismatch')
        for key,row in value['names'].items():
            if (not re.fullmatch(r'[A-Za-z0-9_-]{1,200}',key) or not isinstance(row,dict)
                    or not _text(row.get('source_name')) or not _text(row.get('text'))
                    or row.get('review_state') not in ('draft','ready')):
                raise ValueError('Artwork name entry invalid')
        return value
    except (OSError,ValueError,TypeError) as error:
        # A missing/bad optional name never removes an otherwise valid drawing.
        # Cache the failure too, rather than rereading a broken file every frame.
        return {'names':{},'error':str(error)}

def _reviewed_name(language,key,source_name,directory=None):
    catalog=load_names(language,str(directory) if directory is not None else None)
    row=catalog['names'].get(key)
    if row and row['review_state']=='ready' and row['source_name']==source_name:return row['text']
    return None

def localizations_for(key,source_name,directory=None):
    result={}
    for language,_ in LANGUAGES:
        if language=='ko':continue
        translated=_reviewed_name(language,key,source_name,directory)
        if translated:result[language]=translated
    corrected=_reviewed_name('ko',key,source_name,directory)
    if result or corrected:result['ko']=corrected or source_name
    return result

def display_subject_name(key,source_name,localizations=None):
    language=get_language()
    if localizations is not None:
        provided=validate_localizations(localizations)
        if language in provided:
            # Only repair the exact archived source form. An independently
            # supplied public title remains authoritative for that package.
            if language!='ko' or provided[language]!=source_name:return provided[language]
    if language=='ko':return _reviewed_name('ko',key,source_name) or source_name
    translated=_reviewed_name(language,key,source_name)
    if translated is not None:
        return translated
    fallback = (provided.get('en') if localizations is not None else None) or _reviewed_name('en',key,source_name)
    return fallback or t(source_name)

def display_design_name(design):
    return display_subject_name(getattr(design,'object_id',''),design.title)

def name_coverage(subjects,languages=None,directory=None):
    languages=tuple(languages) if languages is not None else tuple(code for code,_ in LANGUAGES)
    if len(set(languages))!=len(languages) or any(code not in LANGUAGE_CODES for code in languages):
        raise ValueError('Artwork name coverage languages invalid')
    rows=list(subjects);keys=[row['render_key'] for row in rows]
    if len(keys)!=len(set(keys)):raise ValueError('Duplicate artwork identity in name coverage')
    result={'required_subjects':len(rows),'by_language':{},'complete':True}
    for language in languages:
        missing=[] if language=='ko' else [row['render_key'] for row in rows
            if _reviewed_name(language,row['render_key'],row['name'],directory) is None]
        result['by_language'][language]={'ready':len(rows)-len(missing),'required':len(rows),'missing':missing}
        if missing:result['complete']=False
    return result

def require_name_coverage(subjects,languages=None,directory=None):
    report=name_coverage(subjects,languages,directory)
    if not report['complete']:raise ValueError('Artwork name translations are incomplete')
    return report
