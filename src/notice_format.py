"""Qt 화면과 Windows 알림이 공유하는 공개 정보 표시 함수입니다."""
import re
from i18n import translate as t, get_language
from effort_levels import canonical_effort

_REASON_MARKER = re.compile(
    r'(?:핵심 이유|모델(?:·추론 강도)? 선택 이유|선택 이유|이유|'
    r'\b(?:assignment reason|selection reason|reason|rationale))\s*[:：]\s*', re.I)
_ENGLISH_PURPOSE = re.compile(r'\b(?:because|due to|in order to)\b', re.I)

def display_model(value):
    raw=str(value or t('확인 불가'))
    match=re.fullmatch(r'gpt-(\d+(?:\.\d+)?)-(sol|astra|terra|luna)',raw,re.I)
    if match:return 'GPT-'+match.group(1)+'-'+match.group(2).title()
    return re.sub(r'^gpt-', 'GPT-', raw,flags=re.I)


def observed_action(event):
    """A verified action is a fallback description, never an invented motive."""
    if event.get('kind')=='activity':
        return t('기존 작업자에게 작업을 이어 달라고 요청했어요.') if event.get('activity_type')=='resumed' else t('새 작업자에게 작업을 맡겼어요.')
    if event.get('kind')=='speed':
        return t('패스트 모드')+': '+friendly_speed(event.get('speed_before'))+' → '+friendly_speed(event.get('speed_after'))
    before=event.get('before') or {};after=event.get('after') or {}
    changes=[]
    if before.get('model')!=after.get('model') and after.get('model'):
        changes.append(t('모델')+': '+display_model(before.get('model') or t('이전 기록 없음'))+' → '+display_model(after['model']))
    if before.get('effort')!=after.get('effort') and after.get('effort'):
        changes.append(t('추론 강도')+': '+friendly_effort(before.get('effort'))+' → '+friendly_effort(after['effort']))
    return '\n'.join(changes) or t('현재 모델과 생각하는 깊이를 확인했어요.')

def friendly_speed(value):
    if value in ('fast','priority'):return t('켜짐 (빠른 응답)')
    if value=='default':return t('꺼짐 (기본)')
    if value is None:return 'Not observed' if get_language()=='en' else t('이전 기록 없음')
    return t('확인된 값: ')+str(value)


def _task_identifier(event):
    name=public_text(event.get('task_name'),'',256) if event.get('kind')=='activity' else ''
    return name if name not in ('확인 불가','확인되지 않음','현재 채팅') else ''


def _same_public_text(left,right):
    return bool(left and right and ' '.join(left.split()).casefold()==' '.join(right.split()).casefold())


def task_display(event,limit=360):
    text=public_text(event.get('task_summary'),'',1000000)
    if text in ('','확인 불가','확인되지 않음'):
        name=_task_identifier(event)
        if name:text=t('작업 이름')+': '+name
    if text in ('','확인 불가','확인되지 않음'):
        # The public announcement can describe a task even when the tool's
        # message is encrypted. Do not decrypt or infer the protected message.
        text=public_text(event.get('reason'),'',1000000)
    if text in ('','확인 불가','확인되지 않음'):
        text=(t('기존 작업을 이어 달라는 요청') if event.get('activity_type')=='resumed' else t('새 작업자에게 작업을 맡기는 요청')) if event.get('kind')=='activity' else t('이 채팅의 모델과 생각하는 깊이 설정 확인')
    return text if len(text)<=limit else text[:limit-1].rstrip()+'…'


def notice_model_label(value):
    """확인된 모델 계열의 이모지만 붙이고 정확한 모델 ID를 보존합니다."""
    raw = str(value or t('확인 불가'))
    family = re.fullmatch(r'gpt-\d+(?:\.\d+)?-(sol|astra|terra|luna)', raw, re.I)
    emoji = {'sol': '☀️', 'astra': '✨', 'terra': '🌍', 'luna': '🌙'}.get(family.group(1).lower() if family else '', '🤖')
    return emoji + ' ' + display_model(raw)


def notice_previous_model(value):
    """전체 이전 기록이 없으면 모델 계열을 추정하지 않습니다."""
    if value is None or not isinstance(value, dict) or not value.get('model'):
        return previous_field(value, 'model')
    return notice_model_label(value['model'])


def notice_reason(event, limit=210, *, max_sentences=2):
    """공개 목적 문장만 한두 개 골라 보여 주며 원문과 선택 동기는 새로 만들지 않습니다."""
    raw = public_text(event.get('reason'), '', 1000000)
    missing = raw in ('', '확인 불가', '확인되지 않음')
    text = '' if missing else raw
    marked = _REASON_MARKER.search(text)
    if marked:
        text = text[marked.end():]
    # 실행 식별자와 운영 메타 행은 선택 이유로 해석하지 않습니다.
    text = re.sub(r'([\U0001f300-\U0001faff])\1{3,}', r'\1', text)
    text = re.sub(r'[\x00-\x08\x0b-\x1f]', ' ', text)
    sentences = re.split(r'(?<=[.!?。])\s+|\n+', text)
    # 실패나 명시 목적을 먼저 읽되 앞뒤 원문 자체는 별도로 보존합니다.
    observed_problem = [sentence for sentence in sentences if re.search(r'실패했|실패하였|오류가|겹쳐|잘렸', sentence)]
    if observed_problem:
        sentences = [sentence for sentence in sentences if sentence in observed_problem or not re.search(r'(?:\d+개|\d+건).*(?:직접 실행|회귀|검증|확인)', sentence)]
    important = [sentence for sentence in sentences if re.search(r'이유|때문|위해|겹쳐|실패했|실패하였|오류가', sentence)
                 or _ENGLISH_PURPOSE.search(sentence)]
    # The explicitly labelled purpose is stronger evidence than a later sentence
    # which merely mentions the word "reason" (for example a formatting request).
    labelled = sentences[:1] if marked else []
    sentences = labelled + [sentence for sentence in important if sentence not in labelled] + [sentence for sentence in sentences if sentence not in important and sentence not in labelled]
    selected = []
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence or re.search(r'(?:^|[ /·,])(?:role|task|session|target|repair_used|input_fix_used|argv|cwd)\s*[:=]', sentence, re.I):
            continue
        if re.fullmatch(r'(?:gpt-[\w.-]+|(?:main|build|verifier|deep|escalate)\s*[/·]\s*\w+)[.!]?', sentence):
            continue
        if sentence in selected:
            continue
        for original, plain in ((r'\bUI\b', '화면'), (r'\bfixture\b', '검사용 예시'), (r'\bassert\b', '검사 조건'), (r'회귀(?:\s*검사)?를', '기존 기능 확인을'), (r'회귀(?:\s*검사)?', '기존 기능 확인'), (r'파서', '기록 읽기'), (r'스키마', '자료 형식'), (r'\bIPC\b', '앱 내부 통신'), (r'\bverifier\b', '확인 작업')) if get_language() == 'ko' else ():
            sentence = re.sub(original, plain, sentence)
        if len(' '.join(selected + [sentence])) <= limit:
            selected.append(sentence)
        elif not selected:
            excerpt=sentence[:max(1,limit-1)]
            if ' ' in excerpt:excerpt=excerpt.rsplit(' ',1)[0]
            selected.append(excerpt.rstrip()+'…')
        if len(selected) == max_sentences:
            break
    result = ' '.join(selected)
    if not result:
        result = (observed_action(event) if missing else t('설명이 길어 원문에서 전체 내용을 확인해 주세요.') if any(len(x.strip()) > limit for x in sentences) else observed_action(event))
    if event.get('kind') == 'activity':
        explicit_task=public_text(event.get('task_summary'),'',1000000)
        identifier=_task_identifier(event)
        task = task_display(event,100)
        if task and (explicit_task or identifier) and not _same_public_text(explicit_task,raw):
            short_task = next((x.strip() for x in re.split(r'(?<=[.!?。])\s+|\n+', task) if x.strip() and len(x.strip()) <= 100), '')
            if not short_task:short_task=task[:99].rstrip()+'…' if len(task)>100 else task
            if short_task and not _same_public_text(short_task,result):
                label = '' if short_task.startswith(t('작업 이름') + ': ') else t('맡긴 일: ')
                result += '\n\n' + label + short_task
    return result


def notice_reason_original(event):
    """공개로 판정된 전체 문장만 툴팁에 보존하고 보호된 본문은 제외합니다."""
    parts = [public_reason_original(event)]
    task = public_text(event.get('task_summary'), '', 1000000)
    if event.get('kind') == 'activity' and task and not _same_public_text(task,parts[0]):
        parts.append(t('맡긴 일: ') + task)
    return '\n\n'.join(parts)


def friendly_effort(value, *, with_icon=True):
    value = canonical_effort(value)
    key = value if isinstance(value, str) else None
    labels = {'none': '없음', 'minimal': '최소', 'low': '낮음', 'medium': '보통',
              'high': '높음', 'xhigh': '매우 높음', 'max': 'Max', 'ultra': 'Ultra'}
    icons = {'none': '⚪', 'minimal': '💧', 'low': '🌱', 'medium': '⚖️',
             'high': '🔥', 'xhigh': '🚀', 'max': '💎', 'ultra': '⚡'}
    label = t(labels.get(key, key or '미확인'))
    if get_language() == 'ko':
        label = {'max': '최대', 'ultra': '울트라'}.get(key, label)
    code = ('XHigh' if key == 'xhigh' else key.title()) if key in labels else ''
    if code and label.casefold() != code.casefold():
        label += f' ({code})'
    return label + ' ' + icons.get(key, '❔') if with_icon else label


def previous_field(value, key, *, with_icon=True):
    """이전 기록 전체 부재와 개별 필드 미기록을 구분하고 관측값만 표시합니다."""
    marker = ' ❔' if key == 'effort' and with_icon else ''
    if value is None:
        return t('이전 기록 없음') + marker
    raw = value.get(key) if isinstance(value, dict) else None
    if not isinstance(raw, str) or not raw:
        return t('확인 불가') + marker
    return friendly_effort(raw, with_icon=with_icon) if key == 'effort' else display_model(raw)


def short_reason(event, limit=180):
    """명시 이유와 배정·선택 목적 문장을 우선 발췌하며 추정 요약은 만들지 않습니다."""
    text = str(event.get('short_reason') or event.get('reason') or '확인 불가').strip()
    marked = re.search(r'(?:핵심 이유|선택 이유|이유)\s*[:：]\s*([^\n]+)', text)
    if marked:
        text = marked.group(1)
    else:
        sentences = [sentence for sentence in re.split(r'(?<=[.!?。])\s+|\n', text) if sentence.strip()]
        purpose = None if event.get('short_reason') else next((sentence for sentence in sentences if re.search(
            r'위한\s+(?:배정|선택|변경|교체)|(?:배정|선택|변경|교체)(?:의|한)?\s*(?:이유|목적)'
            r'|(?:때문|확인돼|확인되어).*(?:배정|선택|변경|교체)', sentence)), None)
        if not purpose and not event.get('short_reason'):
            for index, sentence in enumerate(sentences[:-1]):
                if re.search(r'(?:배정합니다|배정하겠습니다|맡기겠습니다)[.!]?$', sentence.replace('**', '').strip()):
                    candidate = sentences[index + 1].strip()
                    if re.search(r'(?:대조|검사|확인|검토|검증|구현|수정)', candidate):
                        purpose = candidate
                        break
        text = purpose or (sentences[0] if sentences else '확인 불가')
        if not purpose and len(sentences) > 1 and len(text) < 70 and re.search(r'(?:맡기겠습니다|배정하겠습니다)[.!]?$', text):
            text = sentences[1]
    text = text.replace('**', '')
    return text if len(text) <= limit else text[:limit - 1] + '…'


def public_text(value, fallback='공개된 설명이 기록되지 않았습니다.', limit=600):
    """공개 문장만 표시하며 보호된 도구 페이로드를 해석하거나 노출하지 않습니다."""
    if not isinstance(value, str) or not value.strip():
        return t(fallback)
    text = value.strip()
    if text in {'확인 불가','확인되지 않음','이유가 기록되지 않았습니다.',
                '공개된 설명이 기록되지 않았습니다.','작업 설명이 기록되지 않았습니다.',
                '공개된 작업 설명이 기록되지 않았습니다.','모델·추론 강도 선택 이유는 공개되지 않았습니다.',
                '작업 설명이 비공개로 저장되어 읽을 수 없습니다.',
                'No reason was recorded.','No public explanation recorded.',
                'No task description was recorded.','No public task description recorded.',
                'No public model / reasoning selection rationale.',
                'The task description is stored privately and cannot be read.'}:
        return t(fallback)
    if (re.search(r'gAAAA[A-Za-z0-9_=-]{40,}|[A-Za-z0-9_+/=-]{160,}', text)
            or re.search(r'encrypted_content\s*[:=]|BEGIN ENCRYPTED|<analysis>|<private>', text, re.I)):
        return t(fallback)
    text = text.replace('**', '').replace('`', '')
    return text if len(text) <= limit else text[:limit-1].rstrip()+'…'


def public_reason_original(event):
    value = event.get('reason')
    return str(value) if public_text(value, '', 1) else observed_action(event)+'\n'+t('확인된 동작에 대한 설명입니다. 모델을 선택한 사람의 의도를 추측하지 않습니다.')


def notice_reason_caption(event):
    """공개 선택 이유와 단순 작업 설명을 같은 의미로 표시하지 않습니다."""
    if event.get('kind')=='speed':return t('변경 내용: ')
    raw = public_text(event.get('reason'), '', 1000000)
    explained = (re.search(r'이유|때문|위해|겹쳐|확인해|발견해', raw)
                 or _REASON_MARKER.search(raw) or _ENGLISH_PURPOSE.search(raw))
    if raw in ('','확인 불가','확인되지 않음'):return t('변경 내용: ')
    return t('이유: ') if explained else t('작업 설명: ')
