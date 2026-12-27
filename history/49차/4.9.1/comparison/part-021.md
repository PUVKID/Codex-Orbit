# Full comparison

[Index](README.md) · [Previous](part-020.md) · [Next](part-022.md)

```diff
+     above shall be interpreted in a manner that, to the extent
+     possible, most closely approximates an absolute disclaimer and
+     waiver of all liability.
+
+
+Section 6 -- Term and Termination.
+
+  a. This Public License applies for the term of the Copyright and
+     Similar Rights licensed here. However, if You fail to comply with
+     this Public License, then Your rights under this Public License
+     terminate automatically.
+
+  b. Where Your right to use the Licensed Material has terminated under
+     Section 6(a), it reinstates:
+
+       1. automatically as of the date the violation is cured, provided
+          it is cured within 30 days of Your discovery of the
+          violation; or
+
+       2. upon express reinstatement by the Licensor.
+
+     For the avoidance of doubt, this Section 6(b) does not affect any
+     right the Licensor may have to seek remedies for Your violations
+     of this Public License.
+
+  c. For the avoidance of doubt, the Licensor may also offer the
+     Licensed Material under separate terms or conditions or stop
+     distributing the Licensed Material at any time; however, doing so
+     will not terminate this Public License.
+
+  d. Sections 1, 5, 6, 7, and 8 survive termination of this Public
+     License.
+
+
+Section 7 -- Other Terms and Conditions.
+
+  a. The Licensor shall not be bound by any additional or different
+     terms or conditions communicated by You unless expressly agreed.
+
+  b. Any arrangements, understandings, or agreements regarding the
+     Licensed Material not stated herein are separate from and
+     independent of the terms and conditions of this Public License.
+
+
+Section 8 -- Interpretation.
+
+  a. For the avoidance of doubt, this Public License does not, and
+     shall not be interpreted to, reduce, limit, restrict, or impose
+     conditions on any use of the Licensed Material that could lawfully
+     be made without permission under this Public License.
+
+  b. To the extent possible, if any provision of this Public License is
+     deemed unenforceable, it shall be automatically reformed to the
+     minimum extent necessary to make it enforceable. If the provision
+     cannot be reformed, it shall be severed from this Public License
+     without affecting the enforceability of the remaining terms and
+     conditions.
+
+  c. No term or condition of this Public License will be waived and no
+     failure to comply consented to unless expressly agreed to by the
+     Licensor.
+
+  d. Nothing in this Public License constitutes or may be interpreted
+     as a limitation upon, or waiver of, any privileges and immunities
+     that apply to the Licensor or You, including from the legal
+     processes of any jurisdiction or authority.
+
+
+=======================================================================
+
+Creative Commons is not a party to its public licenses.
+Notwithstanding, Creative Commons may elect to apply one of its public
+licenses to material it publishes and in those instances will be
+considered the "Licensor." Except for the limited purpose of indicating
+that material is shared under a Creative Commons public license or as
+otherwise permitted by the Creative Commons policies published at
+creativecommons.org/policies, Creative Commons does not authorize the
+use of the trademark "Creative Commons" or any other trademark or logo
+of Creative Commons without its prior written consent including,
+without limitation, in connection with any unauthorized modifications
+to any of its public licenses or any other arrangements,
+understandings, or agreements concerning use of licensed material. For
+the avoidance of doubt, this paragraph does not form part of the public
+licenses.
+
+Creative Commons may be contacted at creativecommons.org.
--- before/history/49차/4.9.1/assets/fonts/NOTICE.md
+++ after/history/49차/4.9.1/assets/fonts/NOTICE.md
@@ -0,0 +1,14 @@
+# Bundled fallback fonts
+
+Noto Sans, Noto Sans Arabic, Noto Sans Devanagari, Noto Sans Thai, Noto Sans JP,
+Noto Sans SC and Noto Sans TC are bundled from the public `google/fonts` repository.
+Each is distributed under SIL Open Font License 1.1. The unmodified license and
+copyright notices are in the corresponding `notosans*-OFL.txt` files.
+
+`manifest48.json` records the downloaded source URLs, Git blob identifiers, sizes
+and SHA-256 hashes. The font binaries are unmodified. Font installation on the
+operating system is not required; the application registers its bundled fonts
+with Qt for its own process. The Korean UI retains Nanum Gothic.
+
+The font files may be redistributed with the application under their licenses.
+Their authors do not endorse Codex Orbit.
--- before/history/49차/4.9.1/author-README.en.md
+++ after/history/49차/4.9.1/author-README.en.md
@@ -0,0 +1,22 @@
+# Codex Orbit · Revision 49 · 4.9.1
+
+A Windows companion for local Codex model, reasoning-effort, Fast mode, worker-assignment and resume events, with daily pixel motion, account allowance and regional weather.
+
+| Feature | Behavior |
+| --- | --- |
+| Notifications | Chat title, previous/current settings and publicly recorded task context |
+| Interface | Concise history, separate detail cards, scalable text, dark/light and custom colors |
+| Allowance | Whole-number percentage labels; bars retain the actual underlying fraction |
+| Weather | One-second state checks, 15-second weather requests, 120-second automatic location, Retry-After handling |
+| Motion | 30/60/120 FPS targets, speed control, pause and reduced motion |
+| Localization | Twenty UI languages, bundled fonts and emoji images |
+| Designs | Verified public Drive manifests and regional packs with an offline cache |
+| Updates | GitHub release source, version, size and hash verification |
+
+The installer creates a desktop shortcut and reinstallation preserves personal settings and history. Allowance is a percentage, not a token count. Private reasoning is never invented. IP-based location does not guarantee GPS precision; actual frame rate depends on the environment.
+
+[Revision changes and five reading levels](docs/49차_기능과디자인_마감.md) · [English guide](docs/Usage.en.md)
+
+The date range has 26,694 days from 2026-12-01 through 2099-12-31: 3,196 prepared and 23,498 unprepared. Thirty artwork days held for rights review are excluded from distribution. Complete future artwork, all regional events and all artwork-name translations are not claimed.
+
+Source tests, executable checks, installation and GitHub publication are tracked separately.
--- before/history/49차/4.9.1/author-README.md
+++ after/history/49차/4.9.1/author-README.md
@@ -0,0 +1,26 @@
+# Codex Orbit · 49차 · 4.9.1
+
+Windows 바탕화면에서 Codex 채팅의 모델·추론·패스트 선택, 작업자 배정·재개를 확인하는 앱입니다. 날짜별 픽셀 모션, 사용 한도, 지역 날씨를 함께 표시합니다.
+
+| 기능 | 동작 |
+| --- | --- |
+| 알림 | 채팅 제목, 이전·현재 설정, 확인된 변경 내용과 공개 작업 설명 |
+| 내부 화면 | 간결한 목록·상세 카드, 확대 글자, 다크·라이트·사용자 색상 |
+| 위젯 | 날짜 그림·시간·지역·날씨, 정수 잔량과 실제 비율 막대 |
+| 날씨 | 매초 상태 점검, 날씨 15초·자동 위치 120초 서버 조회, 요청 제한 대기 |
+| 모션 | 낮음 30·기본 60·고성능 120 FPS 목표, 속도 조절·일시정지·모션 축소 |
+| 언어 | 한국어·영어 포함 UI 20언어, 번들 글꼴과 이모지 그림 |
+| 원격 디자인 | 공개 Drive 목록·해시 확인 후 날짜·국가·도시 팩 적용과 정상 캐시 재사용 |
+| 업데이트 | GitHub 릴리스 버전·출처·크기·해시 확인 후 설치 파일 실행 |
+
+설치형과 단일 EXE를 제공합니다. 설치형은 바탕화면 바로가기를 만들며 재설치할 때 개인 설정과 기록을 보존합니다. 사용 한도는 계정이 제공한 비율이며 남은 토큰 개수가 아닙니다.
+
+[49차 변경과 LEVEL 1~5](docs/49차_기능과디자인_마감.md) · [사용법](docs/사용법.md) · [English](README.en.md)
+
+공개되지 않은 이유나 작업 설명을 만들어내지 않습니다. 네트워크 위치는 GPS급 정확성을 보장하지 않으며 실제 FPS는 환경에 따라 다릅니다. UI 언어 지원과 그림 이름 전체 번역 완료를 구분합니다.
+
+범위는 2026-12-01부터 2099-12-31까지 26,694일입니다. 원본 준비 3,196일·미준비 23,498일이며 권리 보류 그림 30일은 배포에서 제외합니다. 모든 미래 날짜·국가·도시의 그림 제작이 완료된 상태는 아닙니다.
+
+소스 검사·실제 EXE 검사·설치·GitHub 게시의 결과를 각각 확인합니다.
+
+[4.9.1 화면·시작 로딩 수정](docs/4.9.1_수정계획.md)
--- before/history/49차/4.9.1/docs/4.9.1_수정계획.md
+++ after/history/49차/4.9.1/docs/4.9.1_수정계획.md
@@ -0,0 +1,33 @@
+# 4.9.1 화면·시작 로딩 수정
+
+사용자가 지정한 5개 수정의 구현 계획과 검증 범위입니다. 기존 49차와 동결 공개 후보를 보존하고 이 폴더에서만 수정합니다.
+
+| 요청 | 수정 경로 | 확인 |
+|---|---|---|
+| 작은 위젯과 글자 | visuals.py, app.py | 220px·300px, 100%·150%, 한영 배치와 넘침 |
+| 다색 잔량 바 | appearance35.py, gradient491.py, usage_meter48.py | 3색 HEX 저장·복원, 원비율 끝점 보존, 움직임·모션 축소 |
+| 모델 버전 | notice_format.py, app.py | 6·6.1·6.2 원문 표시, 과거 번호 보존 |
+| 이모지 | emoji_widgets47.py, app.py | PNG 기반 모델·강도·패스트 그림, 복합 이모지와 캐시 |
+| 시작 화면·성능 | startup_overlay48.py, calendar_motion.py | 마지막 색상 전달, 별도 프로세스 시작·종료, 정적 HUD 캐시 재사용 |
+
+기존 그림 제작 목표는 유지합니다. 이번 앱 패치는 전체 그림 완성이나 무오류·120 FPS 보장을 뜻하지 않습니다.
+
+## LEVEL 1 - Beginner
+
+위젯 글자와 정보판을 작게 정리했습니다. 앱의 색상 꾸미기에서 시작·중간·끝 세 색을 고르면 잔량 바와 시작 로딩 화면에 함께 적용됩니다.
+
+## LEVEL 2 - Explorer
+
+모델 이름은 기록된 버전까지 표시합니다. 과거의 GPT-6 기록을 GPT-6.2로 바꾸지 않습니다. 모델·추론·패스트 그림은 번들 컬러 이모지를 사용합니다.
+
+## LEVEL 3 - Practitioner
+
+색을 적용한 뒤 앱을 다시 시작해도 세 색이 유지됩니다. 기존 포인트색과 다크·라이트 배경을 보존하고 새 중간색·끝색을 더합니다. 사용자 크기 조절은 유지하며 기본 높이는 432px에서 350px로 줄였습니다.
+
+## LEVEL 4 - Advanced
+
+정보판의 정적 이미지 캐시는 유지하고 작은 잔량 바만 별도로 움직입니다. 실제 비율 끝점은 고정하며 이전 조회 값·미확인 값의 막대를 최신 값처럼 채우지 않습니다. 모션 축소에서는 정지된 그라데이션을 사용하고 숨긴 사용 한도 막대의 타이머를 멈춥니다.
+
+## LEVEL 5 - Expert
+
+설정 스키마 정규화·20언어 색상 라벨·원본 모델 ID·번들 PNG·작은 레이아웃·캐시 재사용 검사를 수행했습니다. 시작 별도 프로세스에 색상 설정만 전달하며 대화·계정·인증정보는 전달하지 않습니다. HUD 합성 시간은 전체 앱 FPS·GPU 장면 성능과 구분합니다. 소스, 배포 EXE, 설치본 확인과 GitHub 실제 게시의 상태도 구분합니다.
--- before/history/49차/4.9.1/docs/49차_기능과디자인_마감.md
+++ after/history/49차/4.9.1/docs/49차_기능과디자인_마감.md
@@ -0,0 +1,40 @@
+# 49차 · Codex Orbit 4.9.0
+
+48차 설치 후 확인한 알림·위젯·날씨 문제를 고치는 후속 차수입니다. 전체 미래 그림 제작과 기능 설치 검증을 구분합니다.
+
+| 영역 | 확인한 문제 | 변경 |
+| --- | --- | --- |
+| 설정 감지 | 과거 기록을 읽는 동안 새 패스트 설정이 대기 | 별도 제한된 최신 설정 읽기, 중복 방지, 이전 기록으로 최신 값이 덮이지 않도록 시각 비교 |
+| 패스트 모드 | 상태 글자에 전용 그림이 없음 | 켜짐 번개·꺼짐 속도계·미확인 그림, 이전·현재 상태 함께 표시 |
+| 내부 화면 | 긴 작업 설명이 목록을 차지하고 화면 구획이 불명확 | 목록은 채팅 제목과 변경 종류로 축약, 상세 설명은 선택 카드, 탐색·목록·상세 영역 구분 |
+| 사용 한도 | 오늘의 날짜 그림 누락 | 공유 모션 서비스를 사용하는 날짜별 그림 복원, 숨긴 화면은 갱신 중지 |
+| 위젯 | 정보판이 크고 의미를 알 수 없는 상태 점 표시 | 굵은 글자는 유지하며 간격 축소, 점 제거, 실제 상태는 앱 안에 표시 |
+| 잔량 | 불필요한 소수 퍼센트 | 표시 숫자는 정수로 반올림, 막대는 실제 원비율 유지 |
+| 날씨 | 한 번의 연결 실패도 즉시 이전 정보로 표시 | 최근 유효값과 만료값 구분, 만료 시 마지막 확인 시각 안내 |
+| 갱신 | 제공 한도와 화면 점검 주기 혼동 | 1초 상태 점검, 날씨 15초·위치 120초 서버 조회, HTTP 429 대기 처리 |
+| 배포 HTTPS | Python 런타임의 필수 인증서 파일이 EXE에 빠짐 | 런타임 인증서 검증 정책 파일을 함께 배포하고 실제 EXE에서 Drive 다운로드 확인 |
+
+<a id="reading-level-1"></a>
+## LEVEL 1 - Beginner
+
+위젯을 눌러 변경 기록을 엽니다. 목록에서 채팅을 선택하면 이전 설정과 현재 설정을 함께 봅니다. 번개 그림은 빠른 응답 설정이 켜졌다는 뜻입니다. 남은 사용 한도는 정수 퍼센트와 막대로 표시합니다. 위치를 직접 고르거나 자동으로 받을 수 있습니다.
+
+<a id="reading-level-2"></a>
+## LEVEL 2 - Explorer
+
+이 앱은 로컬 Codex가 남긴 기록을 관측합니다. 선택 설정과 실제 실행 관측, 작업 재개를 구분합니다. 이전 설정이 없으면 임의로 추정하지 않습니다. 이유나 작업 설명은 공개된 기록만 표시하며 비공개 생각을 만들어내지 않습니다. 날씨 서버의 관측 시각과 앱의 조회 시각도 서로 다릅니다.
+
+<a id="reading-level-3"></a>
+## LEVEL 3 - Practitioner
+
+설치형 EXE를 사용하면 현재 사용자에게 설치하고 바탕화면 바로가기를 만듭니다. 기존 설치본을 교체할 때 설정과 기록을 보존합니다. 바뀐 모델·추론·패스트 설정은 메시지를 보내지 않아도 Codex가 로컬 선택 기록을 남기면 감지할 수 있습니다. 네트워크 단절 시 마지막 확인 시각을 확인합니다. 그래픽 목표는 낮음 30·기본 60·고성능 120 FPS이며 실제 속도는 환경에 따라 달라집니다.
+
+<a id="reading-level-4"></a>
+## LEVEL 4 - Advanced
+
+큰 기준선과 별개로 새 설정을 제한된 양만 먼저 읽습니다. 파일 소유 채팅 ID와 완전한 LF 레코드만 수락하고, 파일 교체·잘림과 중복 기록을 처리합니다. 화면의 장식 아이콘은 직접 그리고, 지원하는 Unicode 이모지는 번들 이미지로 표시합니다. 날짜 그림은 기존 렌더 작업자를 공유합니다. 상태 점검 타이머와 서버 요청 간격을 분리해 불필요한 네트워크 요청을 줄입니다.
+
+<a id="reading-level-5"></a>
+## LEVEL 5 - Expert
+
+실제 EXE의 모듈·자산·화면 검사와 설치 파일 해시를 별도 근거에 남깁니다. 합성 기록 검사, 실제 네트워크 검사, 실제 설치 확인의 범위를 구분합니다. 완벽한 무오류·모든 화면 조합 검증을 주장하지 않습니다. 그림 전체 범위는 2026-12-01부터 2099-12-31까지이지만 모든 날짜·국가의 그림 제작이 완료된 상태는 아닙니다. 공개되지 않은 이유, 네트워크만으로 확인할 수 없는 정확한 물리적 위치, 표시 목표 이상의 실제 FPS를 보장하지 않습니다.
--- before/history/49차/4.9.1/docs/Usage.en.md
+++ after/history/49차/4.9.1/docs/Usage.en.md
@@ -0,0 +1,59 @@
+# Codex Orbit 4.9.1 · User guide
+
+This guide describes **4.9.1**. Run the standalone EXE, or use the setup EXE for a per-user installation with a desktop shortcut. Application features and the ongoing daily-art production are separate: unprepared future dates and missing artwork-name translations are not presented as completed artwork.
+
+## Open the app and widget
+
+Use the navy header’s **Display and widget** button for settings. The left navigation opens **Change history**, **Usage limits** and **Notification center**. Select a history entry to compare previous and current model or reasoning settings and inspect the available public explanation. History replay shows saved activity without changing Codex settings.
+
+The transparent desktop widget displays a single rotating daily pixel artwork subject without rings. Click it for details, drag to move, and drag the right or bottom edge to resize. A compact 2×2 HUD groups usage, weather and time information with weather icons. Unavailable values and earlier observations are marked explicitly.
+
+## Display and motion
+
+Choose System, Light or Dark, a UI language and text size. All 20 app UI languages are ready and have passed actual Controller language-switch checks. This covers app-owned labels; original chat titles, task descriptions and other event text keep their original language. Artwork-name translation into all 20 languages is unfinished.
+
+Rotation speed changes the artwork’s movement without changing date or time. Pause and reduced motion control animation while monitoring and notifications continue. Quality options target **30 / 60 / 120 fps**; the selected target does not guarantee the display’s actual frame rate.
+
+Open **Customize colors** to choose one of six palettes, enter accent and dark/light background HEX values, or use a color picker. Ambient light ranges from 0 to 100; 0 turns it off. Preview changes apply only within the settings dialog. **Apply** saves; **Cancel** keeps the previous settings. Restore defaults requires Apply. Invalid input prevents saving, and a save failure restores the saved settings. Original chosen colors are retained; display colors adapt for readable contrast, while daily-art colors stay unchanged.
+
+## Notifications and task information
+
+Choose any of the four screen corners; **bottom right** is the default. Cards form an aligned vertical stack. Entrance takes 1 second and exit takes 850 ms. Hover pauses dismissal, pin keeps a card open, and bookmark saves it in history. Changes hidden by the visible-card limit remain in history. Optional short sounds are off by default.
+
+Cards distinguish model/reasoning changes, new assignments and resumed work. Exact model IDs and previous/current values remain visible. A public explanation and the assigned task are separated by a blank line. If no public task prose is available, an actually recorded native task name can be shown as **Task name**; it is an identifier, not a reconstruction of protected instructions. Missing values or motives are not invented. An observed-action fallback describes what was recorded, without claiming to explain the person’s intent.
+
+On first launch, existing records establish a baseline without generating notifications for past events. Monitoring status and recovery are reported separately from model changes. Local evidence does not prove server model identity or private reasoning.
+
+## Account limits, weather and location
+
+Usage is the actual account-limit percentage returned through the signed-in Codex installation, **not an exact number of tokens remaining**. It refreshes automatically every 30 seconds. Unknown and stale values are distinguished from a genuine zero.
+
+Status is checked every second. Weather is requested every **15 seconds** and automatic location every **120 seconds**, subject to provider Retry-After limits. Automatic mode estimates a location from the network/IP; VPNs and routing may select the wrong city. The current location link opens location correction: explicitly choose a city or address/place to update weather and event context, or return to Automatic mode. This is not GPS and does not promise address-level accuracy. Choosing only a country changes event context while retaining the weather location.
+
+Search queries are sent to the named provider only when you search. Searching or cancelling does not save a manual choice. Check the city, administrative region and country before applying a result. Weather, humidity, precipitation, sunrise/sunset and local time use the selected location and provider data. Earlier or unavailable observations are labelled; precipitation includes the available backward-looking interval.
+
+**Festivals and sources** distinguishes the event catalog from announced schedules. Exact announced dates can influence prepared special artwork; coverage does not guarantee every city festival or future schedule. Country-level rules and dates may change. When a matching special illustration is unprepared, the UI retains its preparation status or monthly fallback rather than claiming completed artwork.
+
+## Daily artwork and downloads
+
+The planned range is **2026-12-01 through 2099-12-31**: **877 months / 26,694 dates**. Currently **3,196 dates are prepared**, **23,498 remain**, and the inventory contains **3,508 subjects**. English labels cover **3,190 inventory subjects / 3,188 assigned dates**. These counts do not mean the whole range or all language names are finished.
+
+The 4.9.1 source app’s Drive channel provides image/artwork data only, organized by **year / month / day**. Manifest revision **10** lists **103 monthly packages**. Public download, native-pixel rendering and offline-cache checks cover **578 dated models and English names**. These checks were made in source runtime; the packaged executable is checked separately for anonymous downloads; an installed background refresh is tracked separately. Hash checks validate downloaded content, and the cache supports already validated content offline. Missing or unverified assets remain unavailable rather than being counted as prepared.
+
+Emoji use bundled **Unicode 17 / Twemoji 17.0.3** coverage: **5,225 sequences / 3,953 PNGs**, with vector UI controls and bundled text-font fallbacks. No OS emoji-font installation is required. Daily pixel artwork and emoji/UI icons are separate assets.
+
+## Privacy, Markdown and updates
+
+**Privacy mode** masks chat titles and task descriptions on screen, including open details and notifications. Saved originals remain unchanged. Keep private conversations, account details, live readings and personal paths out of shared screenshots or documents.
+
+The optional basic Markdown starter is a starting point you choose to use. Review it for your project, remove private material, and explicitly place applicable instructions in that project’s supported `AGENTS.md`. The app does not automatically inject the starter into chats or expose protected instructions.
+
+**Save diagnostics ZIP** exports whitelisted diagnostics locally. It excludes conversation/event originals, credentials and personal paths and does not upload the archive automatically.
+
+**Check for updates** uses official `PUVKID/Codex-Orbit` GitHub HTTPS releases. The source update flow validates download size, SHA-256 and EXE format before offering installation and restart. It backs up the existing executable; on startup/restart failure it attempts to restore and start the previous one, preserving settings and Markdown. This verified source flow is **not evidence of a completed 4.9.1 release or actual upgrade**. A source run does not install itself as a distributed EXE.
+
+## Sources and requirements
+
+Windows 10/11 x64 and an OpenGL 3.3-capable graphics driver are required. App data are stored in the per-user data folder; uninstall does not silently erase saved personal data.
+
+Weather: Open-Meteo. City-name data: Open-Meteo / GeoNames. Address/place search: Photon / OpenStreetMap, © OpenStreetMap contributors. Provider coverage and accuracy are limited; attribution and licenses remain available in the app and bundled notices. See [OpenStreetMap notice](../assets/OpenStreetMap-NOTICE.txt), [GeoNames license information](../assets/GeoNames-LICENSE.txt), [city-event sources](../assets/City-Festivals-NOTICE.txt), [emoji graphics license](../assets/emoji17/LICENSE-GRAPHICS) and [bundled font notices](../assets/fonts/NOTICE.md). Keep these notices with redistributed assets.
--- before/history/49차/4.9.1/docs/사용법.md
+++ after/history/49차/4.9.1/docs/사용법.md
@@ -0,0 +1,88 @@
+# Codex Orbit 4.9.1 사용법
+
+이 안내는 **4.9.1** 기준입니다. 단일 실행 파일은 설치 없이 실행하고, 설치 프로그램은 현재 사용자 계정에 설치하며 바탕화면 바로가기를 만듭니다. 날짜별 추가 그림은 프로그램 업데이트와 별개로 갱신됩니다. 아직 제작되지 않은 미래 날짜와 그림 이름 번역은 완성된 것으로 표시하지 않습니다.
+
+## 처음 사용할 때
+
+1. 프로그램을 실행하면 투명 배경의 날짜별 픽셀 입체 그림과 정보 위젯이 나타납니다. 같은 데이터 폴더를 사용하는 프로그램을 두 개 동시에 실행하지 마세요.
+2. 위젯을 클릭하면 기록창을 엽니다. 위젯을 드래그해 옮기고 오른쪽·아래 가장자리를 끌어 크기를 조절합니다. 우클릭 메뉴에서도 설정과 종료를 찾을 수 있습니다.
+3. 첫 감시는 이전 기록을 기준선으로 읽으며 과거 알림을 한꺼번에 만들지 않습니다. 이후 새로 확인한 변경을 알립니다.
+
+기록창은 남색 머리글과 왼쪽 탐색 메뉴로 구성됩니다.
+
+| 메뉴 | 할 수 있는 일 |
+| --- | --- |
+| 변경 기록 | 채팅별로 모델·추론 강도의 이전 값과 현재 값, 설명을 확인합니다. |
+| 사용 한도 | 계정의 기간별 남은 한도 비율과 조회 상태를 봅니다. |
+| 알림 센터 | 기록을 검색·필터링하고 알림 표시 시간·개수·집중 시간·음소거를 설정합니다. |
+| 보관한 기록 / 전체 기록 | 북마크한 기록만 보거나 전체 기록으로 돌아갑니다. |
+
+위쪽 **화면·위젯 설정**을 열면 언어·테마·글자 크기·움직임·지역을 바꿀 수 있습니다. 설정이 화면보다 길면 설정 영역을 스크롤하세요.
+
+## 위젯과 화면 꾸미기
+
+당일 그림 하나가 투명 배경에서 회전합니다. 날짜·시각·지역과 사용 한도를 함께 표시하며, 습도·강수량·일출·일몰은 아이콘과 값으로 **2×2 배치**합니다. 작은 폭에서는 줄바꿈이나 아이콘 배치가 달라질 수 있습니다.
+
+- **글자 크기**는 위젯 크기와 별도로 조절합니다. 화면 테마는 시스템·라이트·다크 중에서 고르며, 시스템 모드는 운영체제의 테마를 따릅니다.
+- **색상 꾸미기**에서는 여섯 가지 색 조합을 고르거나 포인트색·다크 배경·라이트 배경의 6자리 HEX 값을 입력합니다. 색 선택 버튼도 사용할 수 있습니다.
+- 조명 강도는 0~100이며 0은 조명 끄기입니다. 미리보기는 해당 창에만 적용됩니다. **적용**해야 저장되고 **취소**하면 기존 설정을 유지합니다. 기본값 복원도 적용 전에는 저장하지 않습니다.
+- 입력한 원색은 보존하고 읽기용 색은 대비에 맞춰 보정합니다. 날짜별 그림의 색은 바꾸지 않습니다. 잘못된 색상은 적용을 막고, 저장에 실패하면 기존 설정을 복원합니다.
+- **회전 속도**는 0.25~3배로 조절하고 **기본 1배 복원**으로 되돌립니다. 그림의 회전 속도만 바뀌며 날짜·시각은 그대로입니다.
+- **그래픽 옵션**의 낮음·기본·고성능은 각각 30·60·120 FPS를 목표로 합니다. 실제 속도는 기기·원본 모션·표시 환경에 따라 달라지며 모니터에서 그 FPS가 나온다는 보장은 아닙니다.
+- 일시정지나 모션 축소를 사용해 움직임을 줄일 수 있습니다. 감시·알림·시계는 계속 동작합니다. 가장자리 도킹을 켜면 화면 끝에서 접히고 마우스를 올릴 때 펼쳐집니다.
+
+앱 소유 UI는 한국어·영어를 포함해 **20개 언어**를 선택할 수 있습니다. 현재 작업본에서 20개 언어 전환과 설정 저장을 검증했습니다. 채팅 제목·공개 원문 등 사용자 자료는 원래 언어로 보존합니다. **그림 이름의 20개 언어 번역은 아직 완료되지 않았습니다.**
+
+## 변경 알림 읽기
+
+**채팅 제목 → 바뀐 항목 → 이전·현재 비교 → 설명** 순서로 읽습니다. 실제로 바뀐 현재 값만 강조합니다. 모델 옆의 태양·별·지구·달 그림은 계열 표시이며 정확한 모델은 옆의 ID로 확인합니다. 추론 막대는 강도를 나타내며 쉬운 이름과 원래 값을 함께 표시합니다.
+
+이유는 기록된 **공개 설명 원문**에서 가져옵니다. 공개 이유가 없으면 확인한 모델 변경·작업 배정·재개 같은 **관측 동작**을 설명하며 선택 동기를 만들어 내지 않습니다. 작업 설명을 읽을 수 없을 때는 공개 배정 설명이나 기록에 있는 작업 이름(`task_name`)을 구분해 표시할 수 있습니다. 비공개 사고 과정을 복원하거나 서버 모델의 신원을 증명하는 기능은 아닙니다.
+
+**설명 더 보기**는 전체 공개 설명, **자세히 보기**는 해당 기록의 상세 화면을 엽니다. 기록창의 펼치기 버튼에서는 공개 원문·ID·근거를 확인합니다. 기록이 없는 이전 값과 작업 상태는 추정하지 않습니다. 기록 재생은 저장된 변경을 다시 보는 기능이며 Codex 설정을 되돌리지 않습니다.
+
+새 알림은 기본적으로 위젯이 있는 모니터의 **오른쪽 아래**에 나타납니다. **화면 설정 → 알림 위치**에서 네 모서리 중 하나를 선택하면 저장됩니다. 여러 알림은 같은 시작선에 세로로 쌓이며, 나타날 때 약 1초, 사라질 때 약 850ms 동안 부드럽게 이동합니다. **움직임 줄이기**를 켜면 이동 없이 표시합니다.
+
+마우스를 올리면 자동 닫힘이 멈추고 **고정**하면 계속 남습니다. **기록 보관**은 북마크이며 닫아도 이력은 남습니다. 표시 상한을 넘겨 숨긴 알림도 기록에서 확인할 수 있습니다. 집중 시간이나 채팅별 음소거 중에도 기록 수집은 계속하며, 가상 알림 미리보기는 실제 변경 기록에 저장하지 않습니다. 알림음은 기본 꺼짐입니다.
+
+문장 속 이모지는 **Unicode 17 / Twemoji 17.0.3 번들**로 표시합니다. 현재 번들은 5,225개 시퀀스에 대응하는 3,953개 PNG를 사용합니다. UI 기호에는 벡터 그림도 사용하므로 운영체제 이모지 글꼴에만 의존하는 방식이 아닙니다.
+
+## 사용 한도와 날씨
+
+**사용 한도**는 설치된 Codex의 로그인 상태로 조회한 계정 한도 비율이며, 정확한 남은 토큰 개수가 아닙니다. 숫자·막대·기간·조회 상태를 함께 확인하세요. 약 30초마다 갱신하며 **새로고침**으로 다시 조회할 수 있습니다. 미확인과 0%는 다르고 오래된 값은 이전 조회 값으로 표시합니다.
+
+매초 상태를 확인하고, 날씨는 **15초**, 자동 위치는 **120초** 간격으로 서버에서 갱신합니다. 제공 서버의 요청 제한이 있으면 지정 시간까지 기다린 뒤 재시도합니다. 위젯의 지역 표시나 설정의 **지역 변경**에서 자동·수동을 고릅니다.
+
+- 자동 위치는 IP·네트워크 추정입니다. VPN이나 통신망 때문에 다른 도시로 표시될 수 있으며 GPS나 실제 건물 주소가 아닙니다. Windows 위치 서비스를 켤 필요는 없습니다.
+- 확인된 도시 자료로 현재 네트워크 연결의 위치를 보정할 수 있지만 동·건물 단위 정확도를 보장하지 않습니다. 다른 도시가 나오면 수동으로 도시·행정구역·국가를 확인해 선택하세요.
+- 도시·장소를 고르면 날씨와 행사 기준을 함께 바꿉니다. 국가만 고르면 행사 기준만 바뀌고 날씨 지역은 유지됩니다. 검색하거나 취소한 것만으로 위치를 저장하지 않습니다.
+- 도시 이름은 검색할 때 Open-Meteo로, 주소·장소 이름은 검색할 때 Photon / OpenStreetMap으로 보냅니다. 위치 조회는 네트워크를 사용합니다.
+- 기온·습도·강수량·일출·일몰은 선택 좌표 주변의 제공 자료입니다. 실제 0과 미확인(—), 현재 값과 오래된 값을 구분합니다. 강수 집계 간격과 일출·일몰의 현지 시간대도 확인하세요.
+
+기온·강수량 표시는 소수 둘째 자리 뒤를 버리고 백분율은 소수 첫째 자리로 반올림합니다. 원값은 툴팁에서 확인할 수 있습니다.
+
+## 날짜별 그림과 자료 범위
+
+현재 대상 기간은 **2026-12-01~2099-12-31**, 총 **877개월·26,694일**입니다. 날짜별 모션은 **3,196일 준비 / 23,498일 미준비** 상태이며 전체 기간의 제작이 끝난 것은 아닙니다. 날짜 수가 곧 독립적인 수작업 모형 파일 수를 뜻하지는 않습니다.
+
+선택 지역의 시간대가 확인되면 현지 날짜를 사용하며, 국가만 골라 시간대를 정하지 못한 경우에는 기본 한국 시각을 안내합니다. 지원 공휴일·기념일·도시 행사 자료와 준비된 그림이 일치할 때 특집을 표시합니다. 도시 전용 그림이 없으면 월별 주제를 표시합니다.
+
+지역 설정의 **축제 목록·출처**에서는 수록된 행사와 실제 발표된 날짜를 구분합니다. 정확한 날짜가 확인된 지원 행사만 적용하며, 모든 도시 행사나 미발표 미래 일정·법 개정을 보장하지 않습니다. 도시 식별자가 없으면 지원 범위가 미확인일 수 있습니다. 일정 새로고침이 실패하면 기존 자료를 유지합니다.
+
+원격 그림은 Drive의 **이미지 전용 공유 루트**와 별도 공개 모형 자료로 관리합니다. 현재 공개 자료는 **월별 묶음 103개 / 실제 공개 모형 303개**입니다. 현재 소스는 원격 자료의 크기·해시 확인과 검증된 오프라인 캐시 재사용을 지원하지만, **4.8 설치본에서의 연동은 아직 확인하지 않았습니다.** 이 수치는 전체 날짜 그림의 제작 완료를 뜻하지 않습니다.
+
+## 개인정보·지침 파일·문제 확인
+
+개인 기록은 이 컴퓨터의 사용자 데이터 영역에 저장합니다. **프라이버시 모드**는 화면·복사·내보내기의 채팅 제목과 작업 설명을 가리며 저장된 원문을 삭제하지 않습니다. Codex의 원래 채팅 제목이나 대화를 바꾸지 않습니다.
+
+`기본_지침.md`는 공개 설명을 남기는 방법을 정리한 선택 자료입니다. 적용하려면 내용을 검토한 뒤 **사용자가 원하는 프로젝트의 `AGENTS.md` 등에 직접 선택해 반영**하세요. 파일을 저장하는 것만으로 모든 채팅에 자동 주입하거나 다른 기기와 동기화하지 않으며, 보호된 설명을 복구하거나 권한을 늘리지 않습니다. 개인 MD를 공유할 때는 대화·연락처·인증 정보 등을 먼저 제외하세요.
+
+감시가 멈추거나 지연되면 위쪽 상태띠와 **진단 자세히 보기**를 확인하고 필요하면 **감시 다시 연결**을 누르세요. **문제 확인용 파일 저장 / 진단 ZIP 저장**은 허용된 항목을 로컬에 저장하며 자동 전송하지 않습니다. 대화·이벤트 원문·인증 정보·개인 경로는 진단 내보내기 대상에서 제외합니다. 공유 전에는 저장 파일을 직접 확인하세요.
+
+## 업데이트와 라이선스
+
+**새 버전 확인**은 공식 GitHub 저장소 `PUVKID/Codex-Orbit`의 HTTPS 릴리스만 확인합니다. 소스의 업데이트 흐름은 공식 파일을 내려받아 크기·SHA-256·EXE 형식을 검증한 뒤 설치·재시작하도록 되어 있습니다. 설치 직전에 기존 실행 파일 하나를 백업하고 개인 설정·MD를 유지하며, 시작 검사나 재시작이 실패하면 이전 실행 파일 복구와 재시작을 시도합니다. 설치 파일로 재설치한 결과와 GitHub 새 릴리스에서 앱 내부 업데이트를 완료한 결과는 별도로 확인합니다. 온라인 업그레이드 완료 여부는 해당 배포 검증 기록을 따릅니다.
+
+필요 환경은 Windows 10/11 x64와 OpenGL 3.3 지원 그래픽 드라이버입니다. 제거 프로그램은 개인 기록을 임의로 지우지 않습니다. 프로그램·라이브러리·글꼴·이모지·그림의 출처와 이용 조건은 배포에 포함된 라이선스 안내를 확인하세요. Twemoji 그래픽과 코드의 라이선스도 함께 제공합니다.
+
+주소·장소 자료는 **© OpenStreetMap contributors**입니다. [OpenStreetMap 저작권·ODbL 안내](https://www.openstreetmap.org/copyright)를 확인하세요. 공개 검색 서버가 모든 장소를 수록하거나 건물 단위 정확도를 보장하는 것은 아닙니다.
--- before/src/app.py
+++ after/src/app.py
@@ -540,9 +540,10 @@
         self.language_changed = lambda language: None
         self.motion_speed_changed = lambda value: None
         self.special_mode_changed = lambda value: None
-        size = settings.values.get('size', [220, 432])
+        size = settings.values.get('size', [220, 350])
+        if size == [220,432]:size=[220,350]
         if not isinstance(size, (list, tuple)) or len(size) != 2 or any(type(v) is not int for v in size):
-            size = [220, 432]
+            size = [220, 350]
         self.resize(max(180, min(size[0], 4096)), max(250, min(size[1], 4096)))
         self.quit_app = quit_app
         self.origin_time = brand_clock().origin
@@ -686,7 +687,7 @@
             if hasattr(self,'experience') and self.settings.values.get('scene_mode','calendar')=='observatory':
                 from dataclasses import replace
                 model=self.experience.scene.get('model')
-                name={'gpt-6.1-sol':'Sol','gpt-6-sol':'Sol','gpt-6-astra':'Astra','gpt-6.1-terra':'Terra','gpt-6-luna':'Luna'}.get(model,t('모델 확인 불가'))
+                name=display_model(model) if model else t('모델 확인 불가')
                 design=replace(design,title=name,accent='#77c9aa')
             source=get_calendar_frame(elapsed)
             from visuals import DesktopOverlayCache
@@ -697,7 +698,7 @@
                 painter.translate(0,-self.desktop_scroll48.value())
                 draw_desktop_orbit(painter, self._desktop_canvas_width48, max(self.height(),self._desktop_content_height48), source, design,
                                    self.usage_fraction, self.usage_state, self.clock_text(), self.weather_text, self.location_text,
-                                   cache=self._desktop_overlay_cache,text_scale=self.settings.values.get('text_scale',100)/100,weather_extras=self.weather_extras,weather_metrics=self.weather_metrics)
+                                   cache=self._desktop_overlay_cache,text_scale=self.settings.values.get('text_scale',100)/100,weather_extras=self.weather_extras,weather_metrics=self.weather_metrics,reduced_motion=bool(self.settings.values.get('reduced_motion',False)))
             finally:painter.restore()
             record_calendar_presentation(self,source)
             from theme import colors
@@ -823,6 +824,14 @@
 
 def notice_symbol(kind, size=20):
     """글꼴 설치 여부와 관계없이 동일하게 보이는 고해상도 알림 아이콘입니다."""
+    from emoji_widgets47 import emoji_pixmap
+    sequence={'sol':'☀️','astra':'✨','terra':'🌍','luna':'🌙','model':'🤖',
+              'fast_on':'⚡','fast_off':'🐢','fast_unknown':'❔',
+              'effort:none':'⚪','effort:minimal':'💧','effort:low':'🌱',
+              'effort:medium':'⚖️','effort:high':'🔥','effort:xhigh':'🚀','effort:ultra':'⚡'}.get(kind)
+    if sequence:
+        picture=emoji_pixmap(sequence,size)
+        if not picture.isNull():return picture
     image=QPixmap(size*3,size*3);image.fill(Qt.GlobalColor.transparent)
     painter=QPainter(image);painter.setRenderHint(QPainter.RenderHint.Antialiasing)
     painter.scale(size*3/24,size*3/24)
@@ -876,7 +885,7 @@
 class NoticeValue(QLabel):
     """값과 독립된 그림을 함께 그려 글자 누락과 아이콘 겹침을 방지합니다."""
     def __init__(self, text=''):
-        super().__init__(text);self.symbol_kind='';self.setContentsMargins(26,0,0,0);self.setMinimumHeight(24)
+        super().__init__(text);self.symbol_kind='';self.setContentsMargins(24,0,0,0);self.setMinimumHeight(22)
 
     def set_symbol(self, kind):
         self.symbol_kind=kind
@@ -887,7 +896,7 @@
         self.sync_icon_margin();self.update()
 
     def sync_icon_margin(self):
-        margin=round(26*float(self.property('orbit_text_scale31') or 1))
+        margin=round(24*float(self.property('orbit_text_scale31') or 1))
         rtl=self.layoutDirection()==Qt.LayoutDirection.RightToLeft
         self.setContentsMargins(0 if rtl else margin,0,margin if rtl else 0,0)
 
@@ -904,7 +913,7 @@
     def paintEvent(self, event):
         super().paintEvent(event)
         if self.symbol_kind:
-            side=round(20*float(self.property('orbit_text_scale31') or 1))
+            side=round(18*float(self.property('orbit_text_scale31') or 1))
             x=self.width()-side-2 if self.layoutDirection()==Qt.LayoutDirection.RightToLeft else 2
             painter=QPainter(self);painter.drawPixmap(x,max(0,(self.height()-side)//2),notice_symbol(self.symbol_kind,side));painter.end()
 
@@ -963,7 +972,7 @@
     for key, labels in (('model', (owner.model_previous, owner.model_current)), ('effort', (owner.effort_previous, owner.effort_current))):
         changed = event.get('kind') != 'activity' and before is not None and before.get(key) and after_map.get(key) and before.get(key) != after_map.get(key)
         for index,label in enumerate(labels):
-            size=16 if key=='model' else 14
+            size=14 if key=='model' else 13
             set_ui_style(label,f'font-size:{size}px;font-weight:700;color:#193c36;padding:5px;' + ('background:#d4f3e7;border-radius:6px;' if changed and index==1 else ''))
     fit_comparison_captions(owner)
 
@@ -1984,7 +1993,7 @@
         card_layout.setContentsMargins(18, 16, 18, 16)
         card_layout.setSpacing(8)
         self.chat_title = QLabel(t('변경을 기다리고 있습니다'))
-        set_ui_style(self.chat_title,'font-size:20px;font-weight:700;color:#193c36;padding:0;')
+        set_ui_style(self.chat_title,'font-size:18px;font-weight:700;color:#193c36;padding:0;')
         self.change_heading = QLabel(t('변경을 기다리고 있습니다'))
         set_ui_style(self.change_heading,'font-size:13px;color:#14785d;padding:5px 8px;')
         self.model_previous = NoticeValue()
@@ -3128,7 +3137,7 @@
             from startup_overlay48 import StartupSession
             startup=StartupSession(args.data_dir,t('감시 준비 중'),
                 theme=settings.values.get('ui_theme','system'),reduced=bool(settings.values.get('reduced_motion',False)),
-                quality=settings.values.get('render_quality','balanced'))
+                quality=settings.values.get('render_quality','balanced'),appearance=settings.values.get('appearance35'))
         if not (args.smoke_test or args.usage_smoke_test):
             # 필수 캐시 오류를 UI 구성보다 먼저 알리고 준비 중 변경은 start_monitor에서 다시 검사합니다.
             stage = 'monitor-preflight'
--- before/src/app_version.py
+++ after/src/app_version.py
@@ -1,3 +1,3 @@
 """Revision and application version."""
 REVISION = 49
-VERSION = '4.9.0'
+VERSION = '4.9.1'
--- before/src/appearance35.py
+++ after/src/appearance35.py
@@ -18,8 +18,9 @@
 
 
 _DEFAULT_VALUES = (
-    ('accent', '#73F936'), ('dark_bg', '#0B0D0C'),
-    ('light_bg', '#F7F8F7'), ('glow', 25),
+    ('accent', '#53D7FF'), ('dark_bg', '#0C111D'),
+    ('light_bg', '#F4F7FD'), ('glow', 25),
+    ('gradient_mid', '#9380FF'), ('gradient_end', '#FF7EBD'),
 )
 DEFAULTS = dict(_DEFAULT_VALUES)
 
@@ -61,7 +62,7 @@
         raise ValueError('지원하지 않는 색상 설정 키가 있습니다.')
     result = dict(_DEFAULT_VALUES)
     result.update(value)
-    for key in ('accent', 'dark_bg', 'light_bg'):
+    for key in ('accent', 'dark_bg', 'light_bg', 'gradient_mid', 'gradient_end'):
         result[key] = _hex(result[key])
     if type(result['glow']) is not int or not 0 <= result['glow'] <= 100:
         raise ValueError('조명 강도는 0부터 100까지의 정수여야 합니다.')
@@ -133,6 +134,7 @@
         border=_mix(background, text, .32), accent=accent,
         selected=selected, focus=accent, track=raised,
         accent_raw=value['accent'], accent_text=_best_text(accent),
+        gradient_mid=value['gradient_mid'], gradient_end=value['gradient_end'],
         glow=value['glow'],
         error=_readable('#D93C4B', surfaces, text),
         warning=_readable('#B66A00', surfaces, text),
@@ -228,7 +230,9 @@
         self.fields = {}
         self.field_errors = {}
         self.color_buttons = {}
-        self._labels = dict(accent=self.tr_text('포인트색', 'Accent'),
+        self._labels = dict(accent=self.tr_text('그라데이션 시작', 'Gradient start'),
+                            gradient_mid=self.tr_text('그라데이션 중간', 'Gradient middle'),
+                            gradient_end=self.tr_text('그라데이션 끝', 'Gradient end'),
                             dark_bg=self.tr_text('다크 배경', 'Dark background'),
                             light_bg=self.tr_text('라이트 배경', 'Light background'))
         for key, title in self._labels.items():
@@ -300,6 +304,8 @@
         self.preview_error.setWordWrap(True)
         card.addWidget(self.preview_error)
         preview_layout.addWidget(self.preview_card)
+        from gradient491 import GradientPreview
+        self.gradient_preview=GradientPreview();preview_layout.addWidget(self.gradient_preview)
         body.addWidget(self.preview)
         note = QLabel(self.tr_text(
             '입력한 원색은 그대로 저장합니다. 읽기용 색은 대비에 맞춰 보정합니다. 날짜 조형의 색은 바꾸지 않습니다.',
@@ -327,9 +333,13 @@
         self.load_values(self.original_config)
 
     def tr_text(self, ko, en):
+        from gradient_labels491 import translated_label
+        label=translated_label(self.language,ko)
+        if label is not None:return label
         if self.language=='ko':return ko
         if self.language=='en':return en
-        return translate_for_language(self.language,ko)
+        translated=translate_for_language(self.language,ko)
+        return en if translated==ko else translated
 
     def load_values(self, value):
         value = normalize_config(value)
@@ -387,6 +397,7 @@
         if not valid:
             return
         colors = palette_for(self.preview_mode.currentData(), self.candidate())
+        self.gradient_preview.set_colors(colors)
         self.preview.setStyleSheet(
             '#appearancePreview {background:' + colors['bg'] + ';border:1px solid ' + colors['border'] + ';border-radius:12px;}'
             '#appearanceCard {background:' + colors['surface'] + ';border:1px solid ' + colors['focus'] + ';border-radius:9px;}'
--- before/src/calendar_motion.py
+++ after/src/calendar_motion.py
@@ -509,6 +509,10 @@
 def set_calendar_motion_options(paused=False,reduced_motion=False,quality='balanced'):
     """달력과 관측소에 공통 자원 옵션을 적용하며 paused=None은 기존 기본값을 복원합니다."""
     _main_thread()
+    from PySide6.QtWidgets import QApplication
+    application=QApplication.instance()
+    if application:
+        application.setProperty('orbit_motion_static491',bool(paused or reduced_motion))
     if paused is None:
         options=None
     else:
--- before/src/emoji_widgets47.py
+++ after/src/emoji_widgets47.py
@@ -2,9 +2,22 @@
 from pathlib import Path
 from functools import lru_cache
 import json,sys,html,re
-from PySide6.QtCore import Qt,QEvent
+from PySide6.QtCore import Qt,QEvent,QUrl
 from PySide6.QtWidgets import QLabel,QTextEdit,QApplication
-from PySide6.QtGui import QTextCursor,QTextImageFormat,QTextFormat
+from PySide6.QtGui import QTextCursor,QTextImageFormat,QTextFormat,QPixmap
+
+@lru_cache(maxsize=256)
+def emoji_pixmap(sequence,size=20):
+    node=catalog()
+    for character in sequence:
+        node=node.get(character,{})
+    url=node.get(None)
+    if not url:return QPixmap()
+    picture=QPixmap(QUrl(url).toLocalFile())
+    if picture.isNull():return picture
+    picture=picture.scaled(size*3,size*3,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation)
+    picture.setDevicePixelRatio(3)
+    return picture
 
 @lru_cache(maxsize=1)
 def catalog():
--- before/src/gradient491.py
+++ after/src/gradient491.py
@@ -0,0 +1,35 @@
+"""Three saved colors shared by the HUD, meters and startup indicator."""
+from PySide6.QtGui import QColor,QLinearGradient
+from PySide6.QtWidgets import QWidget
+from PySide6.QtCore import Qt,QRectF
+
+class GradientPreview(QWidget):
+    def __init__(self,parent=None):
+        super().__init__(parent);self.palette_value=None;self.setFixedHeight(18)
+    def set_colors(self,palette):
+        self.palette_value=dict(palette);self.update()
+    def paintEvent(self,event):
+        if self.palette_value is None:return
+        from PySide6.QtGui import QPainter
+        painter=QPainter(self)
+        try:
+            painter.setRenderHint(QPainter.RenderHint.Antialiasing);painter.setPen(Qt.PenStyle.NoPen)
+            painter.setBrush(make_gradient(QRectF(self.rect()),self.palette_value))
+            painter.drawRoundedRect(QRectF(self.rect()),9,9)
+        finally:painter.end()
+
+def make_gradient(rect,palette,phase=0.,muted=False):
+    gradient=QLinearGradient(rect.topLeft(),rect.topRight())
+    if muted:
+        color=QColor(palette['muted']);gradient.setColorAt(0,color.darker(120));gradient.setColorAt(1,color)
+        return gradient
+    stops=[QColor(palette.get('accent_raw',palette['accent'])),
+           QColor(palette.get('gradient_mid','#9380FF')),QColor(palette.get('gradient_end','#FF7EBD'))]
+    # The cyclic color field moves without moving the measured fill endpoint.
+    position=(float(phase)%1)*3
+    def sample(x):
+        value=(x*2+position)%3;index=int(value);mix=value-index
+        a,b=stops[index],stops[(index+1)%3]
+        return QColor(*(round(a.getRgb()[j]*(1-mix)+b.getRgb()[j]*mix) for j in range(3)))
+    for n in range(13):gradient.setColorAt(n/12,sample(n/12))
+    return gradient
--- before/src/gradient_labels491.py
+++ after/src/gradient_labels491.py
@@ -0,0 +1,26 @@
+"""Small, explicit addition to the existing twenty-language UI catalogs."""
+KEYS=('그라데이션 시작','그라데이션 중간','그라데이션 끝')
+LABELS={
+ 'ko':KEYS,'en':('Gradient start','Gradient middle','Gradient end'),
+ 'ja':('グラデーションの開始色','グラデーションの中間色','グラデーションの終了色'),
+ 'zh-Hans':('渐变起始色','渐变中间色','渐变结束色'),
+ 'zh-Hant':('漸層起始色','漸層中間色','漸層結束色'),
+ 'es':('Inicio del degradado','Centro del degradado','Final del degradado'),
+ 'fr':('Début du dégradé','Milieu du dégradé','Fin du dégradé'),
+ 'de':('Verlauf: Anfang','Verlauf: Mitte','Verlauf: Ende'),
+ 'pt-BR':('Início do gradiente','Meio do gradiente','Fim do gradiente'),
+ 'it':('Inizio sfumatura','Centro sfumatura','Fine sfumatura'),
+ 'ru':('Начало градиента','Середина градиента','Конец градиента'),
+ 'uk':('Початок градієнта','Середина градієнта','Кінець градієнта'),
+ 'tr':('Gradyan başlangıcı','Gradyan ortası','Gradyan sonu'),
+ 'pl':('Początek gradientu','Środek gradientu','Koniec gradientu'),
+ 'nl':('Begin kleurverloop','Midden kleurverloop','Einde kleurverloop'),
+ 'id':('Awal gradasi','Tengah gradasi','Akhir gradasi'),
+ 'vi':('Màu đầu dải chuyển','Màu giữa dải chuyển','Màu cuối dải chuyển'),
+ 'th':('สีเริ่มต้นของการไล่ระดับ','สีกลางของการไล่ระดับ','สีสิ้นสุดของการไล่ระดับ'),
+ 'ar':('بداية التدرج','وسط التدرج','نهاية التدرج'),
+ 'hi':('ग्रेडिएंट की शुरुआत','ग्रेडिएंट का मध्य','ग्रेडिएंट का अंत'),
+}
+
+def translated_label(language,key):
+    return LABELS[language][KEYS.index(key)] if key in KEYS and language in LABELS else None
--- before/src/motion_widgets48.py
+++ after/src/motion_widgets48.py
@@ -36,10 +36,9 @@
                     ([(8,19),(22,27),(22,42),(8,34)],.65),
                     ([(26,27),(40,19),(40,34),(26,42)],1.0)]
             for points,strength in facets:
-                gradient=QLinearGradient(0,7,40,42)
-                gradient.setColorAt(0,accent.lighter(round(110+30*strength)))
-                gradient.setColorAt(1,accent.darker(round(100/strength)))
-                p.setBrush(gradient);p.drawPolygon(QPolygonF([QPointF(*v) for v in points]))
+                from gradient491 import make_gradient
+                gradient=make_gradient(QRectF(0,7,40,35),colors(),phase/12)
+                p.setOpacity(.6+.3*strength);p.setBrush(gradient);p.drawPolygon(QPolygonF([QPointF(*v) for v in points]))
         finally:p.end()
 
 def navigation_icon(kind,color):
--- before/src/startup_overlay48.py
+++ after/src/startup_overlay48.py
@@ -6,7 +6,8 @@
 from PySide6.QtWidgets import QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel
 from typography import app_font
 from motion_widgets48 import MotionLogo
-from theme import colors,apply_theme,set_ui_style
+from theme import colors,apply_theme,set_ui_style,configure_appearance
+from appearance35 import normalize_config
 from motion_timing48 import frame_interval
 
 class LoadingBar(QWidget):
@@ -25,8 +26,8 @@
                 phase=(time.monotonic()-self.started)%2.4/2.4
                 eased=.5-.5*math.cos(phase*2*math.pi)
                 segment=QRectF(eased*self.width()*.65,0,self.width()*.35,self.height())
-            gradient=QLinearGradient(segment.topLeft(),segment.topRight())
-            gradient.setColorAt(0,QColor(colors()['accent']).darker(130));gradient.setColorAt(1,QColor(colors()['accent']).lighter(135))
+            from gradient491 import make_gradient
+            gradient=make_gradient(rect,colors(),0 if self.reduced else (time.monotonic()-self.started)/8)
             p.setBrush(gradient);p.drawRoundedRect(segment,6,6)
         finally:p.end()
 
@@ -36,14 +37,14 @@
         super().__init__(parent,Qt.WindowType.Tool|Qt.WindowType.FramelessWindowHint|Qt.WindowType.WindowStaysOnTopHint)
         self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
         self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
-        self.setFixedWidth(380);self.path=Path(state_path) if state_path else None
+        self.setFixedWidth(320);self.path=Path(state_path) if state_path else None
         self.last_poll=0.;self.finishing=False
-        box=QVBoxLayout(self);box.setContentsMargins(24,20,24,22);box.setSpacing(12)
-        heading=QHBoxLayout();heading.setSpacing(14);self.logo=MotionLogo(56);heading.addWidget(self.logo)
+        box=QVBoxLayout(self);box.setContentsMargins(18,16,18,16);box.setSpacing(10)
+        heading=QHBoxLayout();heading.setSpacing(10);self.logo=MotionLogo(40);heading.addWidget(self.logo)
         text=QVBoxLayout();brand=QLabel('Codex Orbit');brand.setFont(app_font(21,QFont.Weight.Bold));text.addWidget(brand)
         self.status=QLabel();self.status.setWordWrap(True);self.status.setFont(app_font(15,QFont.Weight.Bold));text.addWidget(self.status)
-        set_ui_style(brand,'font-size:22px;font-weight:700;background:transparent;')
-        set_ui_style(self.status,'font-size:17px;font-weight:700;background:transparent;')
+        set_ui_style(brand,'font-size:17px;font-weight:700;background:transparent;')
+        set_ui_style(self.status,'font-size:12px;font-weight:700;background:transparent;')
         heading.addLayout(text,1);box.addLayout(heading);self.bar=LoadingBar();box.addWidget(self.bar)
         self.timer=QTimer(self);self.timer.setTimerType(Qt.TimerType.PreciseTimer);self.timer.setInterval(frame_interval('balanced'));self.timer.timeout.connect(self.tick)
         self.fade=QPropertyAnimation(self,b'windowOpacity',self);self.fade.setDuration(420)
@@ -81,10 +82,11 @@
         self.timer.stop();self.logo.timer.stop();super().closeEvent(event);self.finished.emit()
 
 class StartupSession:
-    def __init__(self,directory,label,theme='system',reduced=False,probe_output=None,quality='balanced'):
+    def __init__(self,directory,label,theme='system',reduced=False,probe_output=None,quality='balanced',appearance=None):
         from windows_job import WindowsJob
         self.temp=tempfile.TemporaryDirectory(prefix='startup-',dir=directory)
         self.path=Path(self.temp.name)/'state.json';self.reduced=reduced;self.quality=quality;self.job=None;self.process=None
+        self.appearance=normalize_config(appearance)
         self.stage(label)
         command=([sys.executable] if getattr(sys,'frozen',False) else
             [sys.executable,'-B','-X','utf8',str(Path(__file__).resolve())])
@@ -97,7 +99,7 @@
         except Exception:self.close();raise
     def stage(self,label,done=False):
         candidate=self.path.with_suffix('.tmp')
-        candidate.write_text(json.dumps({'label':label,'done':done,'reduced_motion':self.reduced,'quality':self.quality},ensure_ascii=False),encoding='utf8')
+        candidate.write_text(json.dumps({'label':label,'done':done,'reduced_motion':self.reduced,'quality':self.quality,'appearance35':self.appearance},ensure_ascii=False),encoding='utf8')
         for attempt in range(4):
             try:candidate.replace(self.path);break
             except PermissionError:
@@ -119,9 +121,11 @@
     parser=argparse.ArgumentParser();parser.add_argument('--startup-overlay48',type=Path,required=True)
     parser.add_argument('--theme',default='system');parser.add_argument('--probe-output',type=Path);args=parser.parse_args(argv)
     try:
-        if json.loads(args.startup_overlay48.read_bytes()).get('done'):return 0
-    except (OSError,ValueError):pass
+        state=json.loads(args.startup_overlay48.read_bytes())
+        if state.get('done'):return 0
+    except (OSError,ValueError):state={}
     app=QApplication.instance() or QApplication([]);app.setQuitOnLastWindowClosed(True)
+    configure_appearance(state.get('appearance35'),refresh=False)
     apply_theme(args.theme);app.setFont(app_font())
     overlay=StartupOverlay(args.startup_overlay48);overlay.tick()
     overlay.finished.connect(app.quit)
@@ -131,7 +135,9 @@
         def report():
             candidate=args.probe_output.with_suffix('.tmp')
             candidate.write_text(json.dumps({'pid':os.getpid(),'paint_count':overlay.bar.paint_count,
-                'finishing':overlay.finishing,'monotonic':time.monotonic()}),encoding='utf8')
+                'finishing':overlay.finishing,'monotonic':time.monotonic(),
+                'accent':colors()['accent_raw'],'gradient_mid':colors()['gradient_mid'],
+                'gradient_end':colors()['gradient_end']}),encoding='utf8')
             try:candidate.replace(args.probe_output)
             except PermissionError:pass
         probe_timer.timeout.connect(report);probe_timer.start()
--- before/src/ui_smoke32.py
+++ after/src/ui_smoke32.py
@@ -146,7 +146,7 @@
                     else:assert visible_layout['art'].bottom()<visible_layout['dock'].top()
                     assert visible_layout['dock'].bottom()<visible_layout['location'].top()
                     assert visible_layout['weather'].bottom()<visible_layout['usage'].top()
-                    assert visible_layout['date_font'].pixelSize()==round(20*scale/100)
+                    assert visible_layout['date_font'].pixelSize()==round(15*scale/100)
 
                     assert controller.orbit.grab().save(str(directory / f'{number}-widget-small.png'))
                     controller.orbit.resize(220,432)
@@ -302,7 +302,7 @@
                     assert notice.grab().save(str(directory / f'{number}-notice.png'))
                     notice.model_current.ensurePolished()
                     pixels = QFontInfo(notice.model_current.font()).pixelSize()
-                    assert pixels == round(16 * scale / 100), (pixels, scale)
+                    assert pixels == round(14 * scale / 100), (pixels, scale)
                     report['cases'].append({'theme': theme, 'language': language, 'scale': scale, 'appearance':appearance_checks,
                                             'size': list(controller.window.size().toTuple()), 'notice_model_pixels': pixels,
                                             'hover': True, 'keyboard': True, 'popup': True, 'popup_ready_ms':popup_ready_ms, 'disabled': True,
--- before/src/usage_limit48.py
+++ after/src/usage_limit48.py
@@ -1,8 +1,8 @@
 """Compact account-limit presentation; stale readings never become false zeroes."""
 import math
-from PySide6.QtCore import Qt,QRectF
+from PySide6.QtCore import Qt,QRectF,QTimer
 from PySide6.QtGui import QPainter
-from PySide6.QtWidgets import QFrame,QHBoxLayout,QVBoxLayout,QProgressBar,QSizePolicy
+from PySide6.QtWidgets import QFrame,QHBoxLayout,QVBoxLayout,QProgressBar,QSizePolicy,QApplication
 from emoji_widgets47 import EmojiLabel as QLabel
 from i18n import translate as t
 from percentage_display import usage_percentage as percentage_text,percentage_tooltip
@@ -11,6 +11,14 @@
 class UsageProgressBar(QProgressBar):
     def __init__(self,stale=False,parent=None):
         super().__init__(parent);self.stale=stale
+        self.motion=QTimer(self);self.motion.setInterval(33);self.motion.timeout.connect(self.motion_tick)
+    def motion_tick(self):
+        if not QApplication.instance().property('orbit_motion_static491'):self.update()
+    def showEvent(self,event):
+        super().showEvent(event)
+        if not self.stale:self.motion.start()
+    def hideEvent(self,event):
+        self.motion.stop();super().hideEvent(event)
     def paintEvent(self,event):
         from usage_meter48 import paint_usage_meter
         painter=QPainter(self)
@@ -19,7 +27,8 @@
                 painter.translate(self.width(),0);painter.scale(-1,1)
             span=self.maximum()-self.minimum()
             fraction=(self.value()-self.minimum())/span if self.isEnabled() and span>0 else None
-            paint_usage_meter(painter,QRectF(self.rect()),fraction,colors(),stale=self.stale)
+            paint_usage_meter(painter,QRectF(self.rect()),fraction,colors(),stale=self.stale,
+                              phase=0 if QApplication.instance().property('orbit_motion_static491') else None)
         finally:painter.end()
 
 class UsageLimitRow(QFrame):
--- before/src/usage_meter48.py
+++ after/src/usage_meter48.py
@@ -1,9 +1,9 @@
 """Shared capacity meter for the desktop HUD and the account usage screen."""
-import math
+import math,time
 from PySide6.QtCore import Qt,QRectF,QPointF
 from PySide6.QtGui import QColor,QLinearGradient,QPen
 
-def paint_usage_meter(painter,track,fraction,palette,stale=False,stroke_scale=1.):
+def paint_usage_meter(painter,track,fraction,palette,stale=False,stroke_scale=1.,phase=None):
     known=type(fraction) in (int,float) and math.isfinite(fraction) and 0<=fraction<=1
     painter.save()
     try:
@@ -11,11 +11,18 @@
         painter.setPen(Qt.PenStyle.NoPen);painter.setBrush(QColor(palette['track']))
         radius=track.height()/2;painter.drawRoundedRect(track,radius,radius)
         fill=QRectF(track.left(),track.top(),track.width()*(fraction if known else 0),track.height())
-        accent=QColor(palette['muted'] if stale else palette['accent'])
-        gradient=QLinearGradient(track.topLeft(),track.topRight())
-        gradient.setColorAt(0,accent.darker(135));gradient.setColorAt(.55,accent);gradient.setColorAt(1,accent.lighter(140))
+        from gradient491 import make_gradient
+        gradient=make_gradient(track,palette,(time.monotonic()/8 if phase is None else phase),muted=stale)
         painter.setBrush(gradient)
         if fill.width()>0:painter.drawRoundedRect(fill,min(radius,fill.width()/2),radius)
+        if known and not stale and fill.width()>3:
+            painter.save()
+            from PySide6.QtGui import QPainterPath
+            clip=QPainterPath();clip.addRoundedRect(fill,min(radius,fill.width()/2),radius)
+            painter.setClipPath(clip)
+            shine=QLinearGradient(track.topLeft(),track.bottomLeft())
+            shine.setColorAt(0,QColor(255,255,255,90));shine.setColorAt(.5,QColor(255,255,255,0));shine.setColorAt(1,QColor(0,0,0,24))
+            painter.setBrush(shine);painter.drawRect(fill);painter.restore()
         tick=QColor(palette['bg']);tick.setAlpha(145)
         painter.setPen(QPen(tick,max(1,stroke_scale)))
         for part in (1,2,3):
--- before/src/visuals.py
+++ after/src/visuals.py
@@ -197,11 +197,11 @@
     """실제 글자 폭과 조형 최소 영역으로 안정된 읽기 높이를 계산합니다."""
     if type(text_scale) not in (int,float) or not math.isfinite(text_scale) or not .9 <= text_scale <= 1.5:
         raise ValueError('위젯 글자 배율은 0.9~1.5 범위여야 합니다.')
-    name_font = app_font(round(22*text_scale), weight=QFont.Weight.Bold)
+    name_font = app_font(round(17*text_scale), weight=QFont.Weight.Bold)
     compact = weather_metrics is not None
-    date_font = app_font(round(20*text_scale), weight=QFont.Weight.Bold)
-    weather_font = app_font(round(18*text_scale), weight=QFont.Weight.Bold)
-    usage_font = app_font(round(22*text_scale), weight=QFont.Weight.Bold)
+    date_font = app_font(round(15*text_scale), weight=QFont.Weight.Bold)
+    weather_font = app_font(round(14*text_scale), weight=QFont.Weight.Bold)
+    usage_font = app_font(round(18*text_scale), weight=QFont.Weight.Bold)
     text_width = max(1, width-32)
     lines = _wrapped_lines(title, name_font, text_width)
     line_height = math.ceil(QFontMetricsF(name_font).height())
@@ -221,10 +221,10 @@
     metric_lines = []
     metric_gap = 8*text_scale
     metric_width = (text_width-metric_gap)/2
-    stack_icons = width < 260*text_scale
+    stack_icons = width < 200*text_scale
     metric_height = 0
     metric_columns = 2
-    icon_side = 24*text_scale
+    icon_side = 18*text_scale
     icon_step = icon_side+6*text_scale
     if compact and show_weather:
         metric_values=[(key,str(weather_metrics.get(key,'—'))) for key in ('humidity','precipitation','sunrise','sunset')]
@@ -309,11 +309,11 @@
     return result
 
 
-def draw_desktop_orbit(painter, width, height, source, design, fraction, state, clock_text=None, weather_text=None, location_text=None, cache=None, text_scale=1.0, weather_extras=(), weather_metrics=None):
+def draw_desktop_orbit(painter, width, height, source, design, fraction, state, clock_text=None, weather_text=None, location_text=None, cache=None, text_scale=1.0, weather_extras=(), weather_metrics=None,reduced_motion=False):
     """위젯의 조형과 글자를 별개 영역에 그려 작은 글자 축소를 막습니다."""
     if cache is not None:
         return cache.draw(painter, width, height, source, design, fraction, state,
-                          clock_text, weather_text, location_text, text_scale=text_scale, weather_extras=weather_extras,weather_metrics=weather_metrics)
+                          clock_text, weather_text, location_text, text_scale=text_scale, weather_extras=weather_extras,weather_metrics=weather_metrics,reduced_motion=reduced_motion)
     from design_names48 import display_design_name
     layout = desktop_widget_layout(width, height, display_design_name(design), weather_text is not None, location_text is not None,text_scale=text_scale,weather_extras=weather_extras,clock_text=clock_text,weather_text=weather_text,fraction=fraction,state=state,calendar_date=design.date.strftime('%Y/%m/%d'),weather_metrics=weather_metrics,location_text=location_text)
     painter.save()
@@ -416,7 +416,7 @@
         self.image = None
 
     def draw(self, painter, width, height, source, design, fraction, state,

```
