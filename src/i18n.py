"""앱이 소유한 문구만 번역하며 이벤트 원문은 호출자가 그대로 보존합니다."""
import re

_language = 'ko'

# 이 사전의 키는 앱 표시 문구이며 사용자 기록을 검색·치환하지 않습니다.
_EN = {
'패스트 모드':'Fast mode',
'다크':'Dark',
'라이트':'Light',
'패스트 모드 첫 확인':'Fast mode first observed',
'패스트 모드 변경':'Fast mode changed',
'기존 작업자에게 작업을 이어 달라고 요청했어요.':'The existing worker was asked to continue.',
'새 작업자에게 작업을 맡겼어요.':'A task was assigned to a new worker.',
'모델을 바꿨어요.':'The model was changed.',
'생각하는 깊이를 바꿨어요.':'The reasoning effort was changed.',
'현재 모델과 생각하는 깊이를 확인했어요.':'The current model and reasoning effort were observed.',
'기존 작업을 이어 달라는 요청':'Request to continue the existing task',
'새 작업자에게 작업을 맡기는 요청':'Request to assign a task to a new worker',
'이 채팅의 모델과 생각하는 깊이 설정 확인':'Checking this chat’s model and reasoning effort',
'변경 내용: ':'Observed change: ',
'확인된 동작에 대한 설명입니다. 모델을 선택한 사람의 의도를 추측하지 않습니다.':'This describes the recorded action, without guessing the intent behind the model selection.',
'특집 그림은 행사 날짜·국가와 맞고 실제 제작된 경우에만 표시합니다. 도시 전용 그림이 없으면 월별 주제를 표시합니다.':'A special illustration appears only when its event date, country and prepared artwork match. Without city-specific artwork, the monthly theme is shown.',
'특집 표시':'Special editions','기념일 우선 · 자동':'Holidays first · automatic','일반 월별 주제 확인':'Inspect ordinary monthly artwork','기념일을 먼저 표시합니다. 새 특집 그림이 아직 없으면 기념일 이름과 제작 상태를 표시합니다.':'Holidays appear first. If a new holiday illustration is not ready, its name and preparation status are shown.','국가·도시 특집 자동':'Country and city editions automatically','국가 특집만':'Country editions only','도시 특집만':'City editions only','월별 주제만':'Monthly theme only',
'작업 설명이 비공개로 저장되어 읽을 수 없습니다.':'The task description is stored privately and cannot be read.',
'작업 설명이 기록되지 않았습니다.':'No task description was recorded.',
'이전 진단 기록이 있습니다. 자세히 보기를 눌러 확인할 수 있습니다.':'Earlier diagnostics are available. Open details to review them.',
'진단 접기':'Hide diagnostics',
'진단 자세히 보기':'View diagnostics',
'확인이 필요한 문제가 있습니다. 자세한 진단을 확인해 주세요.':'An issue needs attention. Open diagnostics for details.',
'이전 기록을 읽지 못한 내역이 있습니다. 현재 변경 감시는 계속됩니다.':'Some earlier records could not be read. Change monitoring is still running.',
'기록 열기':'Open record','변경 이유':'Why this changed','작업 설명':'Task description','⭐ 보관':'⭐ Save',
'고정':'Pin', '기록 보관':'Save record', '자세히 보기':'View details',
'축제 목록 {items}개 항목 · 발표 일정 {events}개':'Festival catalog: {items} items · {events} announced schedules',
'시리즈':'Series',
'개최 회차':'Edition',
'미분류 항목':'Unclassified item',

'행사 목록입니다. 개별 발표 일정은 위에서 확인합니다.':'This is a catalog series. Check the announced schedules above for exact dates.',
'수동':'Manual',
'자동':'Automatic',
'약 {value}':'About {value}',
'{percent} 남음':'{percent} remaining',
'백분율은 소수 첫째 자리 반올림 · 원값: ':'Percentages rounded to 1 decimal place · Original value: ',
'원비율: ':'Original fraction: ',
'기온·강수량은 소수 둘째 자리 아래 버림 · 백분율은 소수 첫째 자리 반올림 · 원값: ':'Temperature and rain truncated after 2 decimal places · Percentages rounded to 1 decimal place · Original values: ',
'현재 모드: 자동':'Current mode: Automatic',
'현재 모드: 수동':'Current mode: Manual',
'지역: ':'Location: ',
'도시 행사':'City events',
'도시·장소를 고르면 행사와 날씨를 함께 바꿉니다.':'Choose a city or place to update events and weather together.',
'자동 추정':'Automatic estimate',
'축제 목록·출처':'Festivals and sources',
'도시 행사: 식별자 미확인':'City events: city identity unavailable',
'도시 행사: 자료 미확인':'City events: data unavailable',
'추정 지역의 행사':'Events for the estimated city',
'선택 도시의 행사':'Events for the selected city',
'목록 {series}개 · 발표 일정 {events}개':'{series} series · {events} announced schedules',
'도시 축제·행사':'City festivals and events',
'일정 기준 연도':'Schedule year',
'수록 목록과 발표된 날짜를 구분합니다. 미발표 일정과 전 세계 모든 도시 행사를 보장하지 않습니다.':'The catalog and announced dates are separate. Unannounced schedules and all events in every city are not guaranteed.',
'도시 식별자가 없습니다. 도시 검색 결과를 적용하면 지원 범위를 확인할 수 있습니다.':'City identity is unavailable. Apply a city search result to check coverage.',
'발표된 날짜 {days}일':'{days} announced dates',
'원본 수록 범위: ':'Original coverage: ',
'발표된 일정: ':'Announced schedule: ',
'행사 목록 · 개별 날짜 확인 필요':'Catalog series · exact dates need confirmation',
'원본 자료 · 출처와 라이선스':'Original data, sources and licenses',
'개별 날짜 미발표·미수록':'Exact dates not announced or not included',
'라이선스: ':'License: ',
'일정 새로고침':'Refresh schedules',
'일정 갱신 실패 · 기존 자료 유지':'Schedule update failed · previous data kept',

'표시: 소수 둘째 자리 아래 버림 · 원값: ':'Display: truncated after 2 decimal places · Original values: ',
'위치 모드':'Location mode',
'자동 · 네트워크 추정':'Automatic · network estimate',
'수동 · 직접 선택':'Manual · choose a location',
'현재 날씨 모드: 수동 · 직접 선택':'Current weather mode: Manual · selected location',
'현재 날씨 모드: 자동 · 네트워크 추정':'Current weather mode: Automatic · network estimate',
'자동 모드 적용':'Use automatic mode',
'강수 ':'Rain ',
'이전 강수 ':'Earlier rain ',
'직전 {minutes:g}분':'last {minutes:g} min',
'직전 {seconds}초':'last {seconds} sec',

'회전 속도':'Rotation speed','{speed:g}배':'{speed:g}×','기본 1배 복원':'Reset to 1×',
'회전 속도 변경 실패: {error}':'Unable to change rotation speed: {error}',
'회전 속도만 변경합니다. 날짜와 시각은 그대로입니다.':'Changes rotation speed only. Date and time stay unchanged.',
'회전 속도는 GUI 메인 스레드에서만 변경할 수 있습니다.':'Rotation speed can only be changed on the GUI main thread.',
'회전 속도는 0.25~3배의 유한한 숫자여야 합니다.':'Rotation speed must be a finite number between 0.25× and 3×.',
'확인 불가':'Unavailable','미확인':'Unknown','없음':'None','최소':'Minimal','낮음':'Low','보통':'Medium','높음':'High','매우 높음':'Very high','최고':'Maximum',
'이전 기록 없음':'No previous record','기록 없음':'Not recorded','해당 없음':'Not applicable','모델·추론 확인 불가':'Model / reasoning unavailable','모델 확인 불가':'Model unavailable',
'모델':'Model','추론':'Reasoning','추론 강도':'Reasoning effort','이전 모델':'Previous model','이전 추론 강도':'Previous reasoning effort','이전':'Previous','새':'New','현재':'Current','변경 전':'Before','변경 후':'After',
'부모 조율':'Parent coordination','작업 분류':'Task triage','간단한 수정':'Quick changes','구현':'Implementation','심층 검토·구현':'In-depth implementation','독립 검증':'Independent verification','판단 재검토·수리':'Reassessment and repair','담당':'Assigned',
'새 작업 배정':'New task assigned','작업 재개':'Task resumed','작업 활동 관측':'Task activity observed','자식 작업자 첫 선택 설정 관측':'Initial child selection observed','채팅 선택 설정 첫 관측':'Initial chat selection observed','선택 설정':'Selected settings','새 작업자 배정 · 이전 작업자 교체':'New worker assigned · previous worker replaced','자식 작업자 첫 관측':'Initial child observation','첫 관측':'Initial observation','설정 관측 · 현재 값 확인 불가':'Settings observed · current value unavailable','모델 · 추론 강도 변경':'Model / reasoning effort changed','모델·추론 변경':'Model / reasoning changed','모델 변경':'Model changed','추론 강도 변경':'Reasoning effort changed','설정 유지':'Settings unchanged','설정 관측':'Settings observed',
'공개된 설명이 기록되지 않았습니다.':'No public explanation recorded.','공개된 작업 설명이 기록되지 않았습니다.':'No public task description recorded.','모델·추론 강도 선택 이유는 공개되지 않았습니다.':'No public model / reasoning selection rationale.','선택 이유: ':'Selection rationale: ',
'채팅 제목 확인 불가':'Chat title unavailable','채팅':'Chat','채팅 ID':'Chat ID','작업자 ID':'Worker ID','구분':'Type','자식 작업':'Child task','main 또는 부모 정보 미기록':'main / parent not recorded','역할':'Role','작업 이름':'Task name','부모 ID':'Parent ID','작업 경로':'Task path','제목 출처':'Title source','제목 확인 시각':'Title checked','호출 ID':'Call ID','활동 종류':'Activity type','맡긴 일':'Assigned task','작업 설명 출처':'Task source','활동 근거':'Activity evidence','요청 설정':'Requested settings','이유 호출 ID':'Rationale call ID','감지 시각':'Detected','원본 기록 시각':'Original record time','기록 종류':'Record type','공개 이유 원문':'Original public rationale','모델·추론 강도 선택 이유':'Model / reasoning selection rationale','근거 수준':'Evidence level','선택 설정 관측 근거':'Selection evidence','표시 기록':'Presentation record','앱 표시 요청; 사용자 수신 미확인':'Presentation requested; user receipt unconfirmed','로컬 기록과 공개 이유의 연결 근거입니다. 서버 모델 신원이나 비공개 추론을 증명하지 않습니다.':'Links local records to public explanations. Does not verify server model identity or private reasoning.',
'상세 이력 열기':'Open change history','종료':'Quit','언어':'Language','닫기':'Close','알림 닫기 · 이력은 유지됩니다':'Dismiss notification · history is preserved','이 변경 자세히 보기  ›':'View this change  ›','현재 설정 · ':'Current settings · ','→ 변경 후 · ':'→ After · ','확인되지 않음':'Unconfirmed','공개 설명: ':'Public explanation: ','변경 이유: ':'Change rationale: ','기록 다시 보기 · ':'History replay · ',
'Codex Orbit · 로컬 모델 변경 기록':'Codex Orbit · Local model change history','사용 한도 미확인':'Usage limit unknown','사용 한도':'Usage limits','계정 사용 한도':'Account usage limits','새로고침':'Refresh','계정 사용 한도 새로고침':'Refresh account usage limits','잔량 조회 준비 · 30초마다 자동 갱신':'Preparing usage lookup · refreshes every 30 seconds','계정 한도 미확인':'Account limit unknown','아직 조회하지 않음':'Not checked yet','조회 지연 · 이전 조회 값 · ':'Delayed lookup · previous value · ','  ·  최종 조회: ':'  ·  Last checked: ','  ·  30초 자동 갱신':'  ·  Refreshes every 30 seconds','잔량 미확인':'Usage unknown','초기화: ':'Resets: ',' · 이전 조회 값':' · Previous value','  ·  이전 조회 값':'  ·  Previous value',' · 이전 조회':' · Previous lookup','이전 조회 · ':'Previous lookup · ','계정 한도 미확인 · 남은 토큰 개수가 아닌 사용 한도 비율입니다.':'Account limit unknown · percentage of usage allowance, not a token count.',
'감시 준비 중':'Preparing monitor','알림 대기 0건':'No pending notifications','변경을 기다리고 있습니다':'Waiting for changes','변경 전  ·  —':'Before  ·  —','변경 후  ·  —':'After  ·  —','공개된 작업 설명을 기다립니다.':'Waiting for a public task description.','왜 맡겼나요? · 공개 설명':'Why this assignment? · Public explanation','첫 실행은 과거 기록을 기준선으로 읽으며 과거 알림을 만들지 않습니다.':'On first launch, existing records form the baseline without historical notifications.','변경 기록':'Change history','▸ 원문 · ID · 근거 펼치기':'▸ Expand original / IDs / evidence','▾ 원문 · ID · 근거 접기':'▾ Collapse original / IDs / evidence','변경을 감지하면 이곳에서 전후 값과 공개 이유를 확인할 수 있습니다.\n첫 실행은 과거 기록을 기준선으로 읽으며 과거 알림을 만들지 않습니다.':'Changes show before / after values and public explanations here.\nExisting records form the initial baseline without historical notifications.','모델·추론 강도가 바뀌었습니다':'Model and reasoning effort changed','모델이 바뀌었습니다':'Model changed','추론 강도가 바뀌었습니다':'Reasoning effort changed','감시 진단\n':'Monitor diagnostics\n',
'새 변경':'New change','감시 중':'Monitoring','확인 필요':'Check needed','잔량 ':'Remaining ','잔량 지연':'Usage delayed','위치 정보 없음':'Location unavailable','기온 미확인':'Temperature unknown','기온 조회 중':'Loading temperature','이전 {temperature:g}℃':'Previous {temperature:g}℃','네트워크 추정 지역: ':'Network-estimated region: ','\n지역 원문: ':'\nOriginal region: ','\n기온 출처: Open-Meteo · 위치: ipwho.is':'\nTemperature: Open-Meteo · Location: ipwho.is','\n제공 시각: ':'\nObservation time: ','\n조회 시각: ':'\nChecked: ','\n지명 출처: ':'\nPlace names: ','\n감시 상태: ':'\nMonitor status: ','Codex Orbit · 계정 한도 ':'Codex Orbit · Account allowance ','\n클릭: 기간별 잔량과 변경 이력 · 드래그: 이동':'\nClick: usage and history · Drag: move','Codex Orbit · 클릭: 상세 · 드래그: 이동 · 오른쪽/아래 가장자리: 크기 조절 · 우클릭: 기록/종료':'Codex Orbit · Click: details · Drag: move · Right/bottom edge: resize · Right-click: menu',
'조회 완료':'Lookup complete','잔량 조회 준비':'Preparing usage lookup','잔량 연결 중':'Connecting usage lookup','잔량 조회 중':'Loading usage','조회 지연 · 이전 조회 값':'Delayed lookup · previous value','초기화 미확인':'Reset time unknown','주간':'Weekly','5시간':'5 hours','기간 미확인':'Period unknown','제공된 계정 한도가 없습니다.':'No account limits provided.','계정 정보 갱신 · 잔량 다시 조회 중':'Account updated · reloading usage','기온 조회 준비':'Preparing weather lookup','기온 조회 완료':'Temperature updated','기온 정보 없음':'Temperature unavailable','위치 조회 중':'Loading location','위치 조회 실패':'Location lookup failed','네트워크 오류':'Network error','입체 이미지 준비 중':'Preparing 3D image','입체 이미지 표시 오류: ':'3D image display error: ','Codex Orbit 로고':'Codex Orbit logo','Codex Orbit · 실제3D 모션':'Codex Orbit · Real 3D motion','시각':'Time','공개 근거':'Public evidence',
'위치:':'Location:','파일 이름:':'File name:','파일 형식:':'File type:','취소':'Cancel','선택':'Choose','저장':'Save','열기':'Open','폴더:':'Folder:',
'감시 재시작 대기 · 이전 작업자 종료 후 최종 설정으로 자동 시작합니다.':'Monitor restart pending · starts after the previous worker stops.','감시 지연 · 이전 작업자가 종료 중입니다. 종료 후 다시 시작하세요.':'Monitor delayed · previous worker is stopping. Restart after it stops.','감시 준비 중 · 첫 진행 확인 대기':'Preparing monitor · waiting for first progress','감시 시작 실패 · 변경 기록의 진단을 확인하세요.':'Monitor startup failed · see history diagnostics.','감시 중단 · ':'Monitor stopped · ','자동 재시도 대기':'Waiting to retry','앱 다시 실행 필요':'Restart the app','감시 지연 · 20초 이상 진행 확인 없음. 작업자는 실행 중이며 강제 재시작하지 않습니다.':'Monitor delayed · no progress for over 20 seconds; worker remains running.','종료 중 · 감시 작업자의 안전한 종료를 기다리고 있습니다.':'Quitting · waiting for monitor worker to stop safely.',
'잔량 {percent}% ':'Remaining {percent}% ','{percent:g}% 남음':'{percent:g}% remaining','알림 표시 {count}건 · 새 변경은 즉시 표시':'{count} notifications · new changes appear immediately',' · 표시 상한으로 숨긴 {count}건은 변경 이력에서 확인하세요.':' · See history for {count} notifications hidden by the display limit.',
'기존 {role} 작업자에게 다시 맡겼어요.':'Resumed work with the existing {role} worker.','{role} 작업자에게 새 작업을 맡겼어요.':'Assigned new work to the {role} worker.'
}


# 기존 날짜 카탈로그의 124개 대상명에 대응하는 영어 표시입니다.
_EN.update({'장미': 'Rose', '튤립': 'Tulip', '수선화': 'Daffodil', '백합': 'Lily', '연꽃': 'Lotus', '벚꽃': 'Cherry blossom', '매화': 'Plum blossom', '동백꽃': 'Camellia', '목련': 'Magnolia', '무궁화': 'Hibiscus', '해바라기': 'Sunflower', '데이지': 'Daisy', '코스모스': 'Cosmos', '국화': 'Chrysanthemum', '거베라': 'Gerbera', '달리아': 'Dahlia', '백일홍': 'Zinnia', '금잔화': 'Marigold', '카네이션': 'Carnation', '모란': 'Peony', '양귀비': 'Poppy', '아네모네': 'Anemone', '라넌큘러스': 'Ranunculus', '도라지꽃': 'Bellflower', '나팔꽃': 'Morning glory', '페튜니아': 'Petunia', '디기탈리스': 'Foxglove', '라벤더': 'Lavender', '수국': 'Hydrangea', '라일락': 'Lilac', '구절초': 'Gujeolcho', '사과': 'Apple', '배': 'Pear', '모과': 'Quince', '복숭아': 'Peach', '살구': 'Apricot', '자두': 'Plum', '체리': 'Cherry', '포도': 'Grape', '청포도': 'Green grapes', '오렌지': 'Orange', '귤': 'Mandarin', '레몬': 'Lemon', '라임': 'Lime', '자몽': 'Grapefruit', '딸기': 'Strawberry', '라즈베리': 'Raspberry', '블랙베리': 'Blackberry', '블루베리': 'Blueberry', '바나나': 'Banana', '파인애플': 'Pineapple', '망고': 'Mango', '파파야': 'Papaya', '키위': 'Kiwi', '수박': 'Watermelon', '멜론': 'Melon', '감': 'Persimmon', '석류': 'Pomegranate', '무화과': 'Fig', '스타프루트': 'Starfruit', '용과': 'Dragonfruit', '코코넛': 'Coconut', '단풍나무 잎': 'Maple leaf', '은행나무 잎': 'Ginkgo leaf', '참나무 잎': 'Oak leaf', '자작나무 잎': 'Birch leaf', '너도밤나무 잎': 'Beech leaf', '느릅나무 잎': 'Elm leaf', '버드나무 잎': 'Willow leaf', '올리브 잎': 'Olive leaf', '유칼립투스 잎': 'Eucalyptus leaf', '포플러 잎': 'Poplar leaf', '보리수 잎': 'Linden leaf', '담쟁이 잎': 'Ivy leaf', '포도나무 잎': 'Grape leaf', '무화과 잎': 'Fig leaf', '몬스테라 잎': 'Monstera leaf', '필로덴드론 잎': 'Philodendron leaf', '연잎': 'Lotus leaf', '한련화 잎': 'Nasturtium leaf', '클로버': 'Clover', '괭이밥': 'Oxalis', '칠엽수 잎': 'Horse chestnut leaf', '물푸레나무 잎': 'Ash leaf', '마가목 잎': 'Rowan leaf', '고사리 잎': 'Fern leaf', '야자수 잎': 'Palm leaf', '대나무 잎': 'Bamboo leaf', '소나무 바늘잎': 'Pine needles', '전나무 가지': 'Fir branch', '로즈메리 가지': 'Rosemary sprig', '민트 잎': 'Mint leaf', '세이지 잎': 'Sage leaf', '바이올린': 'Violin', '비올라': 'Viola', '첼로': 'Cello', '콘트라베이스': 'Double bass', '기타': 'Guitar', '우쿨렐레': 'Ukulele', '만돌린': 'Mandolin', '류트': 'Lute', '하프': 'Harp', '리라': 'Lyre', '그랜드 피아노': 'Grand piano', '아코디언': 'Accordion', '실로폰': 'Xylophone', '마림바': 'Marimba', '칼림바': 'Kalimba', '플루트': 'Flute', '리코더': 'Recorder', '클라리넷': 'Clarinet', '오보에': 'Oboe', '바순': 'Bassoon', '색소폰': 'Saxophone', '트럼펫': 'Trumpet', '트롬본': 'Trombone', '호른': 'Horn', '튜바': 'Tuba', '스네어 드럼': 'Snare drum', '봉고': 'Bongo', '팀파니': 'Timpani', '탬버린': 'Tambourine', '트라이앵글': 'Triangle', '핸드벨': 'Handbell'})
_EN.update({'이전 모델': 'Previous model', '새 모델': 'New model', '이전 추론 강도': 'Previous reasoning effort', '새 추론 강도': 'New reasoning effort', ' (시간대 미기록)': ' (time zone not recorded)', 'Codex EXE를 찾지 못했습니다. 설정에서 설치된 codex.exe를 선택하세요.': 'Codex executable not found. Select the installed codex.exe in settings.', '잔량 요청을 전달하지 못했습니다.': 'Unable to send usage request.', '잔량 응답이 허용 크기를 넘었습니다.': 'Usage response exceeds the size limit.', '잔량 서버 진단이 허용 크기를 넘었습니다.': 'Usage server diagnostics exceed the size limit.', '잔량 응답 형식을 확인할 수 없습니다.': 'Unrecognized usage response format.', '설치된 Codex의 ChatGPT 로그인을 확인하세요.': 'Check the ChatGPT login in the installed Codex app.', '계정 한도 조회가 거부됐습니다. Codex 연결을 확인하세요.': 'Account limit lookup denied. Check the Codex connection.', '잔량 응답 결과를 확인할 수 없습니다.': 'Unrecognized usage result.', '잔량 조회 응답 시간이 초과됐습니다.': 'Usage lookup timed out.', 'Codex 잔량 연결을 실행할 수 없습니다. 설정의 EXE와 설치 상태를 확인하세요.': 'Unable to start the Codex usage connection. Check the executable and installation.', 'Codex 잔량 연결이 종료됐습니다.': 'Codex usage connection closed.', '위치 또는 기온 네트워크 조회 실패': 'Location / temperature network request failed', '기온 조회 응답이 너무 큽니다': 'Weather response exceeds the size limit', '위치 또는 기온 응답을 확인할 수 없습니다': 'Unrecognized location / weather response', '네트워크 위치를 확인할 수 없습니다': 'Network location unavailable', '기온 제공 자료 지연 · 이전 값': 'Weather data delayed · previous value', '기온 조회 지연 · 이전 값': 'Weather lookup delayed · previous value', '지역명 번역 조회 중': 'Looking up localized place name', '지역명 번역 실패 · 원문 표시': 'Place-name translation unavailable · original name shown', '앱 표시 요청; 사용자 수신 미확인': 'Presentation requested; user receipt unconfirmed', '감시 실패': 'Monitor failed', '감시 중단': 'Monitor stopped', '감시 지연': 'Monitor delayed', '과거 기록 읽는 중': 'Reading existing records', '감시 준비': 'Preparing monitor'})

_EN.update({'기준선 준비 중': 'Preparing baseline', '오류 · 진단 기록 실패 · 다음 주기 재시도': 'Error · diagnostics failed · retrying next cycle', '감시 중단 · 상태 점검 필요': 'Monitor stopped · check status', '오류 · 다음 주기 재시도': 'Error · retrying next cycle', '감시 중단 · 상태 점검 필요 · 진단 기록 실패': 'Monitor stopped · check status · diagnostics failed', '오류 · 다음 주기 재시도 · 진단 기록 실패': 'Error · retrying next cycle · diagnostics failed', 'ipwho.is · 원문': 'ipwho.is · original name', 'ipwho.is · 원문 또는 국내 사전': 'ipwho.is · original name / Korean fallback dictionary', 'ipwho.is · 지명 검색 미일치 · 원문 보존': 'ipwho.is · no matching place name · original retained', 'ipwho.is · 지역 번역 실패 · 원문 보존': 'ipwho.is · translation unavailable · original retained'})

_EN.update({'수소': 'Hydrogen', '헬륨': 'Helium', '리튬': 'Lithium', '베릴륨': 'Beryllium', '붕소': 'Boron', '탄소': 'Carbon', '질소': 'Nitrogen', '산소': 'Oxygen', '플루오린': 'Fluorine', '네온': 'Neon', '나트륨': 'Sodium', '마그네슘': 'Magnesium', '알루미늄': 'Aluminium', '규소': 'Silicon', '인': 'Phosphorus', '황': 'Sulfur', '염소': 'Chlorine', '아르곤': 'Argon', '칼륨': 'Potassium', '칼슘': 'Calcium', '스칸듐': 'Scandium', '타이타늄': 'Titanium', '바나듐': 'Vanadium', '크로뮴': 'Chromium', '망가니즈': 'Manganese', '철': 'Iron', '코발트': 'Cobalt', '니켈': 'Nickel', '구리': 'Copper', '아연': 'Zinc', '갈륨': 'Gallium'})


_EN.update({'현재 모델': 'Current model', '현재 추론 강도': 'Current reasoning effort', '💬 이유: ': '💬 Reason: ', '💬 이유': '💬 Reason', '이유가 기록되지 않았습니다.': 'No reason was recorded.', '맡긴 일: ': 'Assigned task: ', '✕ 닫기': '✕ Close', '🔎 자세히 보기': '🔎 View details', '채팅 제목': 'Chat title'})


# 이모지를 포함한 고정 헤더도 열린 창의 양방향 재번역 대상으로 등록합니다.
_EN.update({'⬅️ 이전': '⬅️ Previous', '이전 추론 강도 🧠': 'Previous reasoning effort 🧠'})


_EN.update({'대시보드': 'Dashboard', '최근 활동': 'Recent activity', '달력 모션 준비 중': 'Preparing calendar animation'})


def get_language():
    return _language


def available_languages():
    from locale_catalog48 import statuses
    return tuple((row['code'],row['name']) for row in statuses(_EN) if row['available'])


def normalize_language(language):
    if language in ('ko','en'):return language
    from locale_catalog48 import LANGUAGES,read_catalog,catalog_ready
    if language not in tuple(code for code,_ in LANGUAGES):return 'ko'
    try:
        catalog=read_catalog(language)
        return language if catalog_ready(catalog,_EN) else 'ko'
    except (OSError,ValueError,TypeError):return 'ko'


def provider_language(language=None):
    """Existing bilingual data providers are separate from the UI locale."""
    return 'ko' if (get_language() if language is None else normalize_language(language))=='ko' else 'en'


def set_language(language):
    global _language
    _language = normalize_language(language)
    return _language


def translate(text, **values):
    """명시한 앱 문구만 번역하고 전달된 값은 번역하지 않습니다."""
    return _translate(_language,text,values)


def translate_for_language(language,text,**values):
    return _translate(normalize_language(language),text,values)


def _translate(language,text,values):
    result = _EN.get(text, text) if language == 'en' else text
    if language not in ('ko','en'):
        from locale_catalog48 import read_catalog
        result = read_catalog(language)['strings'].get(text,text)
    if language == 'en' and result == text and isinstance(text, str):
        minutes = re.fullmatch(r'([0-9]+(?:\.[0-9]+)?)분', text)
        if minutes:
            result = minutes.group(1) + ' minutes'
    if values:
        return result.format(**values)
    return result


def translate_pair(ko,en):
    if _language=='ko':return ko
    if _language=='en':return en
    return translate(ko)


def remember_translations(root):
    """생성 당시 정적인 앱 문구만 기록하여 사용자 원문과 구분합니다."""
    from PySide6.QtWidgets import QWidget
    reverse = {value: key for key, value in _EN.items()}
    if _language not in ('ko','en'):
        from locale_catalog48 import read_catalog
        reverse.update({value:key for key,value in read_catalog(_language)['strings'].items()})
    for widget in [root, *root.findChildren(QWidget)]:
        for getter in ('text', 'toolTip', 'accessibleName', 'windowTitle'):
            method = getattr(widget, getter, None)
            if not callable(method):
                continue
            value = method()
            source = value if value in _EN else reverse.get(value)
            if source is not None:
                widget.setProperty('orbit_i18n_' + getter, source)


def retranslate_widgets(root):
    from PySide6.QtWidgets import QWidget
    for widget in [root, *root.findChildren(QWidget)]:
        for getter, setter in (('text','setText'), ('toolTip','setToolTip'),
                               ('accessibleName','setAccessibleName'), ('windowTitle','setWindowTitle')):
            source = widget.property('orbit_i18n_' + getter)
            if source is not None:
                getattr(widget, setter)(translate(source))

# 29차 알림 조작의 번역입니다.
_EN.update({'📌 고정':'📌 Pin','☆ 기록 보관':'☆ Bookmark','기록 보관':'Bookmark','화면 설정':'Display settings','진단 ZIP 저장':'Save diagnostics ZIP','프라이버시 모드':'Privacy mode','모션 축소':'Reduce motion','가장자리 도킹':'Edge docking','업데이트 확인':'Check for updates','입체 관측소':'3D observatory','날짜별 조형':'Daily sculpture'})

# 32차 짧은 알림과 원문 접근 문구입니다.
_EN.update({'공개된 선택 이유를 확인할 수 없습니다.':'The public reason for this choice is unavailable.', '이유 원문 펼치기':'Show original explanation', '이유 원문 접기':'Hide original explanation', '이유: ':'Reason: '})

_EN.update({'기온을 표시할 지역':'Weather location', '도시를 검색해 선택하거나 네트워크 추정으로 돌아갈 수 있습니다.':'Choose a city or return to the network estimate.', '도시 이름 · 예: 수원, Paris':'City name · e.g. Suwon, Paris', '도시 이름':'City name', '검색':'Search', '검색어는 검색 버튼을 누를 때 Open-Meteo로 전송됩니다.':'Your search is sent to Open-Meteo only when you press Search.', '네트워크 추정으로 복귀':'Use network estimate', '선택한 지역 적용':'Use selected city', '도시를 찾는 중입니다.':'Searching for cities…', '도시와 나라를 확인한 뒤 선택해 주세요.':'Check the city and country before choosing.', '검색 결과가 없습니다. 도시 이름을 바꿔 보세요.':'No cities found. Try another city name.', '지역을 저장하지 못했습니다. 다시 시도해 주세요.':'Could not save the location. Please try again.', '지정한 지역':'Selected city', '지정한 지역: ':'Selected city: ', '네트워크 추정':'Network estimate', '지정한 도시 좌표':'Selected city coordinates', '\n기온 출처: Open-Meteo · 위치: ':'\nWeather source: Open-Meteo · Location: '})

_EN.update({'설명이 길어 원문에서 전체 내용을 확인해 주세요.':'The explanation is long. Open the original to read it in full.', '작업 설명: ':'Task description: '})

_EN.update({'날씨 미확인':'Weather unavailable', '이전 정보: ':'Earlier: ', '습도 ':'Humidity ', '이전 습도 ':'Earlier humidity ', '현지 시각':'Local time', '일출 ':'Sunrise ', '일몰 ':'Sunset '})

_EN.update({'도시 이름을 두 글자 이상 입력해 주세요.':'Enter at least two characters for the city.', '도시 검색 응답이 너무 큽니다.':'The city search response is too large.', '도시를 찾지 못했습니다. 인터넷 연결과 이름을 확인해 주세요.':'Could not find cities. Check the connection and city name.', '도시 검색 시간이 초과됐습니다.':'City search timed out.'})

# 통합 지역 선택은 실제 검색 서비스와 행사 기준을 구분합니다.
_EN.update({'지역 선택':'Choose region', '도시·장소를 고르면 행사와 날씨를 함께 바꿉니다. 네트워크 추정은 실제 주소가 아닙니다.':'Choose a city or place to update events and weather together. A network estimate is not your actual address.', '도시·지역':'City / region', '주소·장소':'Address / place', '국가':'Country', '국가 이름 · 예: 대한민국, Japan':'Country name · e.g. Korea, Japan', '주소나 장소 이름':'Address or place name', '국가만 고르면 행사 기준만 바뀌고 날씨 지역은 유지됩니다.':'Choosing a country changes events only. Your weather location stays unchanged.', '검색할 때만 Photon / OpenStreetMap으로 장소 이름을 보냅니다.':'Place names are sent to Photon / OpenStreetMap only when you search.', '검색할 때만 Open-Meteo로 도시 이름을 보냅니다.':'City names are sent to Open-Meteo only when you search.', '나라를 고르면 그 나라의 행사 기준을 적용합니다. 날씨는 도시·장소를 따로 골라 주세요.':'Choose a country for its events. Choose a city or place separately for weather.', '지역을 찾는 중입니다.':'Searching for locations…', '국가 목록에서 선택해 주세요.':'Choose a country from the list.', '선택 지역의 날짜별 조형':'Daily sculpture for the selected region', '직접 선택':'Selected', '자동 추정 대기':'Waiting for network estimate', '날씨: ':'Weather: ', '행사: ':'Events: ', '행사는 국가 단위 자료이며 규칙과 법이 바뀔 수 있습니다.':'Events use country-level records. Rules and laws may change.', '일부 행사 자료는 지원되지 않거나 확인이 필요합니다.':'Some event records are unavailable or need confirmation.', '날짜·시각: 선택한 지역의 현지 기준':'Date and time: local to the selected location', '날짜·시각: 기본 한국 시각 · 도시나 장소를 고르면 현지 기준을 적용합니다.':'Date and time: default Korea time. Choose a city or place to use its local time.'})

_EN.update({'도시 검색이 늦어지고 있습니다. 다시 검색해 주세요.':'City search is taking longer than expected. Please search again.', '검색은 1초 뒤에 다시 해 주세요.':'Please wait one second before searching again.'})

_EN.update({'동명 지역이 있으니 도시·행정구역·나라를 확인한 뒤 골라 주세요.':'Places can share a name. Check the city, administrative region and country before choosing.', '검색 결과가 없습니다. 영문 도시 이름이나 주소·장소 검색을 이용해 보세요.':'No results found. Try the city name in English, or use address / place search.'})

# 날씨 시간 초과와 선택 지역의 고정 출처 안내만 번역합니다.
_EN.update({'위치 또는 기온 조회 시간 초과':'Location or temperature lookup timed out', '사용자 선택 지점 · Photon / OpenStreetMap':'Selected place · Photon / OpenStreetMap', '사용자 지정 도시 · Open-Meteo / GeoNames':'Selected city · Open-Meteo / GeoNames'})

_EN.update({'설명 더 보기':'Read full explanation','설명 접기':'Hide explanation'})

_EN.update({'시간 정보 충돌 · 날짜 조형 적용 제외':'Conflicting time information · excluded from the daily sculpture',
            '공식 페이지에서 날짜 확인 · 시간은 미확인':'Date checked on the official page · time remains unconfirmed'})

# The same release catalog also covers explicit bilingual settings/update UI.
from ui_catalog_sources48 import PAIRS as _UI_PAIRS
for _source, _english in _UI_PAIRS.items():
    _EN.setdefault(_source, _english)
_EN.update({'감시 시작 실패':'Monitor startup failed',
            '새 프로그램 버전이 있습니다.':'A new version of the program is available.',
            '이전 패스트 모드':'Previous fast mode','현재 패스트 모드':'Current fast mode',
            '켜짐 (빠른 응답)':'On (Fast)','꺼짐 (기본)':'Off (Standard)','확인된 값: ':'Observed value: '})
