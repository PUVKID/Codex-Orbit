# Full comparison

[Index](README.md) · [Next](part-002.md)

```diff
--- before/CHANGELOG.md
+++ after/CHANGELOG.md
@@ -1,3 +1,7 @@
+## 4.9.1
+
+[Changes](history/49차/4.9.1/README.en.md)
+
 ## 4.9.0 · Revision 49
 
 [Detailed behavior and comparison](history/49차/README.en.md)
--- before/README.en.md
+++ after/README.en.md
@@ -1,3 +1,7 @@
+## 4.9.1 · Revision 49 follow-up
+
+[English details](history/49차/4.9.1/README.en.md)
+
 ## Revision 49 · 4.9.0
 
 [English details and LEVEL 1–5](history/49차/README.en.md)
--- before/README.md
+++ after/README.md
@@ -1,3 +1,13 @@
+## 49차 후속 · 4.9.1
+
+세 색 그라데이션·작은 위젯·원문 모델 버전·시작 화면을 정리했습니다.
+
+[기능·LEVEL 1~5](history/49차/4.9.1/README.md) · [전체 비교](history/49차/4.9.1/comparison/README.md)
+
+| 차수 | 자료 | 상세 | 직전 비교 |
+|---|---|---|---|
+| 49차 후속 · 4.9.1 | [자료](history/49차/4.9.1/) | [LEVEL 1~5](history/49차/4.9.1/README.md) | [전체 비교](history/49차/4.9.1/comparison/README.md) |
+
 ## 49차 · 설정 감지와 화면·날씨 정리
 
 새 패스트 설정을 먼저 읽고 이전 기록으로 되돌아가지 않게 보완했습니다. 기록 목록·사용 한도 그림·작은 위젯·정수 잔량 표시를 정리하고, 날씨와 위치 조회 주기를 구분합니다.
--- before/VERSIONS.md
+++ after/VERSIONS.md
@@ -1,3 +1,7 @@
+# 4.9.1 · 49차 후속
+
+[변경 내용](history/49차/4.9.1/README.md)
+
 # 4.9.0 · 49차
 
 [기능·동작·검증 범위](history/49차/README.md)
--- before/assets/사용법.md
+++ after/assets/사용법.md
@@ -1,6 +1,6 @@
-# Codex Orbit 4.9.0 사용법
+# Codex Orbit 4.9.1 사용법
 
-이 안내는 **4.9.0** 기준입니다. 단일 실행 파일은 설치 없이 실행하고, 설치 프로그램은 현재 사용자 계정에 설치하며 바탕화면 바로가기를 만듭니다. 날짜별 추가 그림은 프로그램 업데이트와 별개로 갱신됩니다. 아직 제작되지 않은 미래 날짜와 그림 이름 번역은 완성된 것으로 표시하지 않습니다.
+이 안내는 **4.9.1** 기준입니다. 단일 실행 파일은 설치 없이 실행하고, 설치 프로그램은 현재 사용자 계정에 설치하며 바탕화면 바로가기를 만듭니다. 날짜별 추가 그림은 프로그램 업데이트와 별개로 갱신됩니다. 아직 제작되지 않은 미래 날짜와 그림 이름 번역은 완성된 것으로 표시하지 않습니다.
 
 ## 처음 사용할 때
 
--- before/docs/4.9.1_수정계획.md
+++ after/docs/4.9.1_수정계획.md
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
--- before/docs/REVISION_INDEX.md
+++ after/docs/REVISION_INDEX.md
@@ -56,3 +56,4 @@
 | 차수 | 자료 | 상세 | 직전 비교 |
 |---|---|---|---|
 | 49차 · 4.9.0 | [자료](../history/49차/) | [상세](../history/49차/README.md) | [비교](../history/49차/comparison/code/README.md) |
+| 49차 후속 · 4.9.1 | [자료](../history/49차/4.9.1/) | [상세](../history/49차/4.9.1/README.md) | [비교](../history/49차/4.9.1/comparison/README.md) |
--- before/docs/Usage.en.md
+++ after/docs/Usage.en.md
@@ -1,6 +1,6 @@
-# Codex Orbit 4.9.0 · User guide
+# Codex Orbit 4.9.1 · User guide
 
-This guide describes **4.9.0**. Run the standalone EXE, or use the setup EXE for a per-user installation with a desktop shortcut. Application features and the ongoing daily-art production are separate: unprepared future dates and missing artwork-name translations are not presented as completed artwork.
+This guide describes **4.9.1**. Run the standalone EXE, or use the setup EXE for a per-user installation with a desktop shortcut. Application features and the ongoing daily-art production are separate: unprepared future dates and missing artwork-name translations are not presented as completed artwork.
 
 ## Open the app and widget
 
@@ -38,7 +38,7 @@
 
 The planned range is **2026-12-01 through 2099-12-31**: **877 months / 26,694 dates**. Currently **3,196 dates are prepared**, **23,498 remain**, and the inventory contains **3,508 subjects**. English labels cover **3,190 inventory subjects / 3,188 assigned dates**. These counts do not mean the whole range or all language names are finished.
 
-The 4.9.0 source app’s Drive channel provides image/artwork data only, organized by **year / month / day**. Manifest revision **10** lists **103 monthly packages**. Public download, native-pixel rendering and offline-cache checks cover **578 dated models and English names**. These checks were made in source runtime; the packaged executable is checked separately for anonymous downloads; an installed background refresh is tracked separately. Hash checks validate downloaded content, and the cache supports already validated content offline. Missing or unverified assets remain unavailable rather than being counted as prepared.
+The 4.9.1 source app’s Drive channel provides image/artwork data only, organized by **year / month / day**. Manifest revision **10** lists **103 monthly packages**. Public download, native-pixel rendering and offline-cache checks cover **578 dated models and English names**. These checks were made in source runtime; the packaged executable is checked separately for anonymous downloads; an installed background refresh is tracked separately. Hash checks validate downloaded content, and the cache supports already validated content offline. Missing or unverified assets remain unavailable rather than being counted as prepared.
 
 Emoji use bundled **Unicode 17 / Twemoji 17.0.3** coverage: **5,225 sequences / 3,953 PNGs**, with vector UI controls and bundled text-font fallbacks. No OS emoji-font installation is required. Daily pixel artwork and emoji/UI icons are separate assets.
 
@@ -50,7 +50,7 @@
 
 **Save diagnostics ZIP** exports whitelisted diagnostics locally. It excludes conversation/event originals, credentials and personal paths and does not upload the archive automatically.
 
-**Check for updates** uses official `PUVKID/Codex-Orbit` GitHub HTTPS releases. The source update flow validates download size, SHA-256 and EXE format before offering installation and restart. It backs up the existing executable; on startup/restart failure it attempts to restore and start the previous one, preserving settings and Markdown. This verified source flow is **not evidence of a completed 4.9.0 release or actual upgrade**. A source run does not install itself as a distributed EXE.
+**Check for updates** uses official `PUVKID/Codex-Orbit` GitHub HTTPS releases. The source update flow validates download size, SHA-256 and EXE format before offering installation and restart. It backs up the existing executable; on startup/restart failure it attempts to restore and start the previous one, preserving settings and Markdown. This verified source flow is **not evidence of a completed 4.9.1 release or actual upgrade**. A source run does not install itself as a distributed EXE.
 
 ## Sources and requirements
 
--- before/docs/사용법.md
+++ after/docs/사용법.md
@@ -1,6 +1,6 @@
-# Codex Orbit 4.9.0 사용법
+# Codex Orbit 4.9.1 사용법
 
-이 안내는 **4.9.0** 기준입니다. 단일 실행 파일은 설치 없이 실행하고, 설치 프로그램은 현재 사용자 계정에 설치하며 바탕화면 바로가기를 만듭니다. 날짜별 추가 그림은 프로그램 업데이트와 별개로 갱신됩니다. 아직 제작되지 않은 미래 날짜와 그림 이름 번역은 완성된 것으로 표시하지 않습니다.
+이 안내는 **4.9.1** 기준입니다. 단일 실행 파일은 설치 없이 실행하고, 설치 프로그램은 현재 사용자 계정에 설치하며 바탕화면 바로가기를 만듭니다. 날짜별 추가 그림은 프로그램 업데이트와 별개로 갱신됩니다. 아직 제작되지 않은 미래 날짜와 그림 이름 번역은 완성된 것으로 표시하지 않습니다.
 
 ## 처음 사용할 때
 
--- before/docs/읽기안내/레벨1.md
+++ after/docs/읽기안내/레벨1.md
@@ -1,1513 +1,1517 @@
-| 차수 | 같은 수준 설명 |
-|---|---|
-| 49차 | [LEVEL 1](../../history/49차/README.md#reading-level-1) |
-
-# LEVEL 1 - Beginner
-
-| 차수 | 같은 수준 설명 |
-|---|---|
-| 47차 | [LEVEL 1](../../history/47차/docs/차수설명.md#reading-level-1) |
-
-| 새 차수 | 같은 수준 상세 |
-|---|---|
-| 42차 | [설명](../../history/42차/docs/차수설명.md#reading-level-1) |
-
-<!-- language-choice:start -->
-🔵 **한국어** · [English overview](../../en/README.md)
-<!-- language-choice:end -->
-
-
-[40차 · 이모지와 알림](#level-1--40차-안내) · [40차 같은 수준 상세](../../history/40차/README.md#user-content-reading-level-1)
-
-[39차 · 그림 알림](#level-1--39차-그림-알림) · [39차 같은 수준 상세](../../history/39차/README.md#user-content-reading-level-1)
-
-
-
-[**38차 · 알림 가독성과 연도 포함 날짜**](#level-1--38차-알림-가독성) · [38차 같은 수준 상세](../../history/38차/README.md#user-content-reading-level-1)
-
-<details>
-<summary>다른 읽기 수준 선택</summary>
-
-| 읽기 수준 | 설명의 초점 |
-| --- | --- |
-| [LEVEL 1 · Beginner](%EB%A0%88%EB%B2%A81.md) 현재 | 목적과 동작부터 |
-| [LEVEL 2 · Explorer](%EB%A0%88%EB%B2%A82.md) | 구성과 연결 원리 |
-| [LEVEL 3 · Practitioner](%EB%A0%88%EB%B2%A83.md) | 준비·실행·결과 확인 |
-| [LEVEL 4 · Advanced](%EB%A0%88%EB%B2%A84.md) | 구현·설계·실패 처리 |
-| [LEVEL 5 · Expert](%EB%A0%88%EB%B2%A85.md) | 근거·프로토콜·한계 검토 |
-
-</details>
-
-[같은 수준의 프로필](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨1.md) · [프로젝트 첫 화면](../../README.md)
-
-<a id="level-1--기능과-확인-조건"></a>
-
-## 기능과 확인 조건
-
-| 기능 | 입력·조건 | 확인할 내용 |
-| --- | --- | --- |
-| 알림 | 기록에 있는 모델·추론 강도 변화 | 이전 값과 현재 값, 공개된 이유를 구분합니다. |
-| 날짜별 모형 | 날짜·국가와 확인된 행사 날짜 | 그날의 입체 대상을 보여 주며 글자는 또렷하게 유지합니다. |
-| 지역과 날씨 | 자동 추정 또는 직접 고른 검색 결과 | 기온·강수량과 집계 간격을 읽고 미확인 값을 구분합니다. |
-| 사용 한도 | 로그인된 Codex가 제공하는 계정 비율 | 남은 토큰 개수가 아니며 원값을 툴팁에서 확인합니다. |
-
-<a id="level-1--프로젝트-소개와-읽는-방법"></a>
-
-## 프로젝트 소개와 읽는 방법
-
-날짜에 맞는 입체 모형을 바탕화면에 보여 주고 로컬 Codex 기록에서 바뀐 모델·추론 강도·작업 상태를 알려 주는 Windows 앱입니다. 실제 사용 한도 비율·시계·날씨도 확인할 수 있습니다. **화면의 모형과 기록에 남은 관측값은 다른 종류의 정보**입니다.
-
-<a id="level-1--실제-기능과-동작-범위"></a>
-
-## 실제 기능과 동작 범위
-
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 위젯과 날짜 조형 | 위젯을 열어 변경 기록·현재 한도를 보고 설정에서 언어·테마·크기·속도를 바꿉니다. |
-| 위젯과 날짜 조형 | 날짜별 모형을 모델 아이콘으로 자동 교체하는 것이 아니며 관측소는 명시 선택입니다. |
-
-<a id="level-1--입력에서-처리와-출력까지"></a>
-
-## 입력에서 처리와 출력까지
-
-| 확인 지점 | 설명·조건·해석 |
-| --- | --- |
-| 로컬 기록·날짜·설정 | 입력은 이 컴퓨터의 새 기록과 날짜·선택 설정입니다. |
-| 날씨·한도 조회 | 날씨와 한도는 별도 조회로 받습니다. |
-| 위젯·알림·이력 출력 | 출력은 입체 위젯·알림·상세 이력이며 없는 이유나 과거값은 만들어 넣지 않습니다. |
-
-<a id="level-1--사용실험-순서와-확인-방법"></a>
-
-## 사용·실험 순서와 확인 방법
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 실행과 빌드 준비 | 단일 EXE 또는 설치본으로 실행하고 위젯을 눌러 기록을 엽니다. |
-| 설정 확인 | 드래그로 옮기고 설정에서 테마·글자·모션을 조절합니다. |
-| 지역과 날씨 | 지역 표시를 누르면 날씨 위치를 검색할 수 있습니다. |
-
-<a id="level-1--결과와-한계를-해석하는-기준"></a>
-
-## 결과와 한계를 해석하는 기준
-
-| 확인 지점 | 설명·조건·해석 |
-| --- | --- |
-| 합성 예시와 실측 | 배포 본 화면의 기온·습도·한도·모델 값이 합성 예시인 경우 실제 계정·날씨 결과가 아닙니다. |
-| 모형·잔량과 서버 신원 | 그림이 움직이거나 한도가 0%로 보인다고 서버 모델이나 정확한 토큰 수를 확인한 것은 아닙니다. |
-
-<a id="level-1--구현과-핵심-파일을-연결해-읽기"></a>
-
-## 구현과 핵심 파일을 연결해 읽기
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 준비와 시작 | 처음에는 사용법·다운로드·검증 범위를 읽고 기능이 궁금한 차수로 이동합니다. |
-| 로컬 기록 읽기 | 감시 파일은 기록 읽기,화면 파일은 표시,렌더 파일은 그림,조회 파일은 한도·날씨를 맡습니다. |
-
-<a id="level-1--용어와-실수하기-쉬운-구분"></a>
-
-## 용어와 실수하기 쉬운 구분
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 위젯과 날짜 조형 | 위젯은 바탕 화면에 작게 띄우는 화면입니다. |
-| JSONL 기록 형식 | JSONL은 기록 한 건을 한 줄씩 저장하는 형식이고 감시는 그 파일의 새 기록을 읽는 일입니다. |
-| 모델 확인 | 모델·추론 강도는 기록에 담긴 설정·실행 관측 값이며 로컬 표시가 서버 신원을 증명하지는 않습니다. |
-| 렌더·GPU | 렌더는 입체 모형을 화면 그림으로 만드는 계산이고 GPU는 그 그림 계산 장치입니다. |
-| 합성 화면의 의미 | 합성 화면은 검사용 예시 자료를 넣어 만든 화면입니다. |
-
-**설정 관측·실행 관측·기록된 공개 이유를 구분합니다.** 기록되지 않은 과거값·동기·작업 상태를 만들지 않습니다.
-
-실제 계정 한도는 남은 비율이며 토큰 개수가 아닙니다.
-
-합성 예시·목표 프레임·과거 렌더를 실제 계정 상태·서버 모델 신원·실측 성능으로 읽지 않습니다.
-
-<a id="level-1--전체-차수와-같은-수준의-상세-설명"></a>
-
-## 전체 차수와 같은 수준의 상세 설명
-
-차수 이름은 실제 보관 단위를 따릅니다. 부분본·시험 도구·최종 안내는 제품 버전과 구분하며, 폴더와 직전 비교를 함께 연결합니다.
-
-| 차수 | 핵심 변경 | 자료 |
-| --- | --- | --- |
-| 1차 | Codex Orbit·1차 | 자료 폴더: [자료](../../history/01%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/01%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/01%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 2차 | Codex Orbit·2차 | 자료 폴더: [자료](../../history/02%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/02%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/02%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 3차 | Codex Orbit·3차 | 자료 폴더: [자료](../../history/03%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/03%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/03%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 4차 | Codex Orbit·4차 | 자료 폴더: [자료](../../history/04%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/04%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/04%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 5차 | Codex Orbit·5차 | 자료 폴더: [자료](../../history/05%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/05%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/05%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 6차 | Codex Orbit·6차 | 자료 폴더: [자료](../../history/06%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/06%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/06%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 7차 | Codex Orbit·7차 | 자료 폴더: [자료](../../history/07%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/07%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/07%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 8차 | Codex Orbit·8차 | 자료 폴더: [자료](../../history/08%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/08%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/08%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 9차 | Codex Orbit·9차 | 자료 폴더: [자료](../../history/09%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/09%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/09%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 10차 | Codex Orbit·10차 | 자료 폴더: [자료](../../history/10%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/10%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/10%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 11차 | Codex Orbit·11차 | 자료 폴더: [자료](../../history/11%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/11%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/11%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 12차 | Codex Orbit·12차 | 자료 폴더: [자료](../../history/12%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/12%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/12%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 13차 | Codex Orbit·13차 | 자료 폴더: [자료](../../history/13%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/13%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/13%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 14차 | Codex Orbit·14차 | 자료 폴더: [자료](../../history/14%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/14%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/14%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 15차 | Codex Orbit·15차 | 자료 폴더: [자료](../../history/15%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/15%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/15%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 16차 | Codex Orbit·16차 | 자료 폴더: [자료](../../history/16%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/16%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/16%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 17차 | Codex Orbit·17차 | 자료 폴더: [자료](../../history/17%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/17%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/17%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 18차 | Codex Orbit·18차 | 자료 폴더: [자료](../../history/18%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/18%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/18%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 19차 | Codex Orbit·19차 | 자료 폴더: [자료](../../history/19%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/19%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/19%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 20차 | Codex Orbit·20차 | 자료 폴더: [자료](../20%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../20%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../20%EC%B0%A8/README.md) |
-| 21차 | Codex Orbit·21차 | 자료 폴더: [자료](../../history/21%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/21%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/21%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 22차 | Codex Orbit·22차 | 자료 폴더: [자료](../../history/22%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/22%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/22%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 23차 | Codex Orbit·23차 | 자료 폴더: [자료](../../history/23%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/23%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/23%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 24차 | Codex Orbit·24차 | 자료 폴더: [자료](../../history/24%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/24%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/24%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 25차 | Codex Orbit·25차 | 자료 폴더: [자료](../../history/25) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/25/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/25/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 26차 | Codex Orbit·26차 | 자료 폴더: [자료](../../history/26) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/26/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/26/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 27차 | Codex Orbit·27차 | 자료 폴더: [자료](../../history/27) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/27/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../27%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD.diff) |
-| 28차 | Codex Orbit·28차 | 자료 폴더: [자료](../../history/28) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/28/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../28%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 최종 | Codex Orbit · 최종 | 자료 폴더: [자료](../%EC%B5%9C%EC%A2%85) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../%EC%B5%9C%EC%A2%85/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../%EC%B5%9C%EC%A2%85/README.md) |
-| 29차 | Codex Orbit·29차 | 자료 폴더: [자료](../../history/29%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/29%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../29%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 30차 | Codex Orbit·30차 | 자료 폴더: [자료](../../history/30%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/30%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/30%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 31차 | 화면 마감과 테마 선택 | 자료 폴더: [자료](../../history/31%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/31%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../../history/31%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 32차 | 지역 검색과 날짜별 입체 조형 | 자료 폴더: [자료](../../history/32%EC%B0%A8) · 이 수준의 차수 설명: [LEVEL 1 - Beginner](../../history/32%EC%B0%A8/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교](../32%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 33차 | 자동 위치·강수량·도시 행사 진행 자료 | 자료 폴더: [자료 폴더](../../history/33차) · 상세 설명: [상세 설명](../../history/33차/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교·범위](../../history/33%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 34차 | 픽셀 입체 조형과 도시 행사 | 자료 폴더: [자료 폴더](../../history/34차) · 상세 설명: [상세 설명](../../history/34차/README.md#user-content-reading-level-1) · 직전 비교·범위: [전체 비교·범위](../34%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 35차 | 개발자용 색상과 조명 | 자료 폴더: [자료 폴더](../../history/35차) · 해당 수준 설명: [같은 수준 상세](../../history/35차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [34차 이후 전체 변경](../35%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 36차 | 설치 선택 항목 정리 | 자료 폴더: [자료 폴더](../../history/36차) · 해당 수준 설명: [같은 수준 상세](../../history/36차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [35차 이후 전체 변경](../../history/36차/직전차수.diff) |
-| 37차 | 알림 센터·감시 상태·업데이트 안내 | 자료 폴더: [자료 폴더](../../history/37차) · 해당 수준 설명: [같은 수준 상세](../../history/37차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [36차 이후 전체 변경](../../history/37차/비교/README.md) |
-| 38차 | 알림 가독성·연도 포함 날짜 | 자료 폴더: [자료 폴더](../../history/38차) · 해당 수준 설명: [같은 수준 상세](../../history/38차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [37차 이후 전체 변경](../../history/38차/비교.md) |
-| 39차 | 그림 아이콘·선명한 변경 알림 | 자료 폴더: [자료 폴더](../../history/39차) · 해당 수준 설명: [같은 수준 상세](../../history/39차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [38차 이후 전체 변경](../../history/39차/비교.md) |
-| 40차 | 이모지 복원·읽기 쉬운 변경 이유 | 자료 폴더: [자료 폴더](../../history/40차) · 해당 수준 설명: [같은 수준 상세](../../history/40차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [39차 이후 전체 변경](../../history/40차/비교.md) |
-| 41차 | 선택한 당시 알림 디자인 | 자료 폴더: [자료 폴더](../../history/41차) · 해당 수준 설명: [같은 수준 상세](../../history/41차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [39차 이후 전체 변경](../../history/41차/비교.md) |
-| 43차 | 1분 날씨·연결별 도시 보정 | 자료 폴더: [자료 폴더](../../history/43차) · 해당 수준 설명: [같은 수준 상세](../../history/43차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [39차 이후 전체 변경](../../history/43차/비교.md) |
-| 44차 | 알림·내부 화면 통일과 날짜별 위젯 확인 | 자료 폴더: [자료 폴더](../../history/44차) · 해당 수준 설명: [같은 수준 상세](../../history/44차/README.md#user-content-reading-level-1) · 직전 비교 또는 범위: [39차 이후 전체 변경](../../history/44차/비교.md) |
-
-<a id="level-1--논문원고와-원본-자료의-범위"></a>
-
-## 논문·원고와 원본 자료의 범위
-
-앱 소스·릴리스·설계·사용법·실제 배포 본의 합성 검증 화면을 연결합니다. 20차 시안·21차 시안과 최종 상태 안내의 보존 범위를 구분하며 없는 소스·원고·제품 버전을 만들지 않습니다. 권리·공개 범위 원문을 함께 확인합니다.
-
-<a id="level-1--원래-모든-세부-설명으로-이동하기"></a>
-
-## 원래 모든 세부 설명으로 이동하기
-
-설정값·코드 예제·실패 조건·측정 범위·화면과 파일별 안내를 생략하지 않도록 첫 화면의 전체 본문을 아래에 함께 둡니다. 각 항목은 이 페이지의 공통 근거로 바로 이동합니다. 원문에 담긴 이전 차수 조건을 현재 실행 조건으로 자동 적용하지 않습니다.
-
-| 기존 항목 | 전체 근거 |
-| --- | --- |
-| Codex Orbit 3.2.0 | [원문 보기](#source-section-1) |
-| 32차·지역 검색과 당일 입체 조형 | [원문 보기](#source-section-2) |
-| 32차 실제 배포 본의 합성 화면 | [원문 보기](#source-section-3) |
-| 이전 31차 실제 배포 본의 합성 화면 | [원문 보기](#source-section-4) |
-| 31차·화면 마감과 테마 선택 | [원문 보기](#source-section-5) |
-| 감시·표시·저장·업데이트의 연결 | [원문 보기](#source-section-6) |
-| 30차·원래 날짜별 테마 기본 복원 | [원문 보기](#source-section-7) |
-| 선택 가능한 29차 관측소 기능 | [원문 보기](#source-section-8) |
-| 달력 모드와 기존 기능 | [원문 보기](#source-section-9) |
-| 모든 차수와 실제 자료 | [원문 보기](#source-section-10) |
-| 실행·소스와 권리 | [원문 보기](#source-section-11) |
-| 이전 29차 합성 예시 화면 | [원문 보기](#source-section-12) |
-
-<a id="level-1--항목별-자세한-풀이와-확인-지점"></a>
-
-## 항목별 자세한 풀이와 확인 지점
-
-<a id="level-132차지역-검색과-당일-입체-조형"></a>
-
-### 32차·지역 검색과 당일 입체 조형
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-날짜 위젯은 고리와 좌우 장식 없이 당일 대상 하나를 표시합니다.
-
-기존 888개 월별 주제와 일반 일 대상을 보존하고, 250개 국가·지역의 공휴일·지원 기념일에는 실제 행사 명과 특집 조형을 적용합니다.
-
-미래 법 개정과 모든 도시 축제까지 확정한 자료는 아닙니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 지역과 날씨 | 지역 표시를 눌러 도시·주소·장소·국가를 직접 검색합니다. |
-| 지역과 날씨 | 선택 지점의 기온·날씨·습도·일출·일몰을 받아오며, 자동 IP 위치는 추정임을 표시합니다. |
-| 변경 알림과 상태 | 알림은 이전·현재 모델과 추론 강도를 나란히 비교하고 짧은 설명과 접을 수 있는 원문으로 정리했습니다. |
-| 화면 표시 | 화면은 흰색·슬레이트 블루와 다크 테마를 제공합니다. |
-| 위젯과 날짜 조형 | 날짜별 대상 하나와 직접 검색한 지역의 날씨를 보여 줍니다. |
-| 화면 확인 | 당일 조형·지역 선택·IP 추정·전후 알림과 화면 테마를 확인합니다. |
-
-**오해하지 않을 점:** 888월 주제·250 국가/지역의 지원 행사와 미래 법·모든 도시 축제의 미확정 범위를 구분합니다.
-
-[이 항목의 전체 조건·원문](#source-section-2)
-
-<a id="level-132차-실제-배포-본의-합성-화면"></a>
-
-### 32차 실제 배포 본의 합성 화면
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 합성 검사 범위 | 실제 배포 EXE에서 개인 기록·네트워크 없이 검사한 화면입니다. |
-| 모델 확인 | 기온·습도·잔량과 모델 값은 합성 예시입니다. |
-| 검증 확인 | [검증 범위](../%EA%B3%B5%EA%B0%9C%EA%B2%80%EC%A6%9D_32%EC%B0%A8.md) |
-
-![라이트 화면](../images/32-light-window-synthetic.png)
-
-![다크 화면](../images/32-dark-window-synthetic.png)
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 합성 검사 자료 | 실제 배포 EXE에 검사용 예시를 넣어 만든 화면입니다. |
-| 검증 확인 | 기온·습도·잔량·모델 값의 합성 표기와 공개 검증 범위를 읽습니다. |
-
-**오해하지 않을 점:** 실제 프로그램 렌더와 실제 계정·날씨·모델 관측값은 다른 증거입니다.
-
-[이 항목의 전체 조건·원문](#source-section-3)
-
-<a id="level-1이전-31차-실제-배포-본의-합성-화면"></a>
-
-### 이전 31차 실제 배포 본의 합성 화면
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-개인 기록 없이 만든 합성 작업입니다.
-
-모델·추론 값은 화면 검사용 예시이며 실제 실행 모델이나 계정 상태를 뜻하지 않습니다.
-
-![라이트 합성 화면](../images/31-light-synthetic.png)
-
-![다크 합성 화면](../images/31-dark-synthetic.png)
-
-이전 배포 본에 개인 기록 없이 만든 작업 예시입니다.
-
-31차의 화면 형태와 합성 모델·추론 값을 구분합니다.
-
-**오해하지 않을 점:** 예시를 현재 계정·실행 모델이나 32차의 모든 상태 검증으로 확대하지 않습니다.
-
-[이 항목의 전체 조건·원문](#source-section-4)
-
-<a id="level-131차화면-마감과-테마-선택"></a>
-
-### 31차·화면 마감과 테마 선택
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-시스템·라이트·다크 화면 테마를 즉시 적용하고 선택을 저장합니다.
-
-언어·글자 크기·회전 속도는 같은 설정 영역에서 조절하고, 작업 현황에서 선택 설정과 최근 실행 관측을 구분합니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 테마와 화면 설정 | 화면 설정 메뉴는 움직임 줄이기·가장자리 붙이기·알림 소리·성능과 화질·문제 확인용 파일 저장·새 버전 확인을 설명합니다. |
-| 가림과 진단 자료 | 프라이버시 모드는 화면의 제목과 작업 설명을 가리며 저장 원문을 유지합니다. |
-| 위젯과 날짜 조형 | 날짜별 과일·세 금속 링·날짜 규칙과 모델·추론 변경 알림은 유지합니다. |
-| 테마와 화면 설정 | 시스템·라이트·다크와 언어·글자·회전 설정을 정리합니다. |
-| 저장 확인 | 선택 저장·실제 관측 구분과 프라이버시 모드의 가림 범위를 확인합니다. |
-
-**오해하지 않을 점:** 표시를 가리는 기능과 저장 원문 삭제·모델 전환은 다릅니다.
-
-[이 항목의 전체 조건·원문](#source-section-5)
-
-<a id="level-1--감시표시저장업데이트의-연결"></a>
-
-### 감시·표시·저장·업데이트의 연결
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 로컬 기록 읽기 | 30차 소스에서 `notifier.Watcher`는 로컬 JSONL을 읽어 설정 관측·실행 관측·공개 이유를 구분하고 `app.py`가 알림·위젯·상세 이력을 표시합니다. |
-| 위치 확인 | `core.py`는 JSONL 꼬리 읽기·채팅 제목·화면 위치와 Markdown 적용/복구를 담당합니다. |
-
-`activity.py`의 작업 상태와 `notice_format.py`의 표현을 렌더러의 장식 상태와 구분합니다.
-
-기록 읽기 — 30차 notifier는 읽기 묶음 512KiB·레코드 2MiB·파일 4096개·poll 총 8MiB·대기 256개·주기 0.2초 상한을 둡니다.
-
-최초 기준 선과 새 기록 알림을 구분합니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 표시 | 표시 — calendar가 기본이며 명시 선택한 관측소는 유지합니다. |
-| 모델 확인 | calendar_renderer·observatory_scene의 GPU 그림과 실제 모델/추론 기록은 별개입니다. |
-| 계정 한도 | 계정 한도 — UsageClient가 codex.exe app-server를 QProcess 분리 파이프로 열고 읽기 요청합니다. |
-
-30초 갱신·12초 응답 제한·65초 이후 오래된 값 표시를 적용합니다.
-
-연결 실패 — 한도 조회 실패 때 이전 값을 stale로 표시하고 최대 3회,3/6/9초 지연으로 다시 연결합니다.
-
-미확인을 0%로 바꾸지 않습니다.
-
-종료 — UsageClient.close는 타이머와 pending을 정리하고 종료 요청 뒤 500ms 대기, 필요하면 kill 후 500ms 대기합니다.
-
-배포 교체 — safe_update의 check →stage →apply 단계로 공식 릴리스·자산·SHA·로컬 경계를 검사하고 실행 확인 실패 시 이전 EXE를 복구합니다.
-
-MAX_DOWNLOAD는 512MiB입니다.
-
-사용자는 감시 경로·언어·표시 모드·모션/자원 품질을 고르고 새 알림의 이전/이후 값과 근거를 읽습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 범위 확인 | 날씨·사용 한도·업데이트는 네트워크 또는 App Server 기능이며 로컬 감시기의 기능 범위와 나눠 봅니다. |
-| 가림과 진단 자료 | 방송 모드와 진단 ZIP의 공개 제외 조건을 유지합니다. |
-| 설정 확인 | 실제 사용 법·릴리스·빌드 안내와 차수별 함수/설정 참조는 아래에 연결되어 있습니다. |
-| 로컬 기록 읽기 | 기록 읽기·작업 상태·표시·한도 조회·배포 교체는 다른 처리입니다. |
-| 모듈별 책임 경계 | Watcher·core·activity·notice_format·UsageClient·safe_update의 실제 경계를 따라갑니다. |
-
-**오해하지 않을 점:** 자원 상한·stale·재연결·종료·SHA 복구 조건과 로컬/서버 증거 수준을 분리합니다.
-
-[이 항목의 전체 조건·원문](#source-section-6)
-
-<a id="level-130차원래-날짜별-테마-기본-복원"></a>
-
-### 30차·원래 날짜별 테마 기본 복원
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 미설정 기본 모드 | 설정에 표시 모드가 없는 경우에도 원래 날짜별 달력 조형을 표시합니다. |
-| 모델 이벤트 뒤 표시 | 모델 변경 이벤트를 받아도 날짜 제목과 조형은 유지합니다. |
-| 기존 테마 보존 | 888개 월 테마·일별 디자인·색·재질·날짜 규칙은 바꾸지 않았습니다. |
-| 모델 확인 | 이전/현재 모델·추론 강도·알림 기능도 유지합니다. |
-| 미선택 기본 모드 | 모드를 선택하지 않은 경우 원래 날짜별 조형을 보여 주도록 되돌립니다. |
-| 날짜 조건 | 새 설정·모드 없는 기존 설정·모델 이벤트 후 날짜 유지와 명시 관측소를 확인합니다. |
-
-**오해하지 않을 점:** 기본값 복원을 월·일 자산 재제작이나 모델 변경 기능으로 읽지 않습니다.
-
-[이 항목의 전체 조건·원문](#source-section-7)
-
-<a id="level-1선택-가능한-29차-관측소-기능"></a>
-
-### 선택 가능한 29차 관측소 기능
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-은색 금속 링 세 개가 서로 다른 축에서 움직입니다.
-
-솔의 태양·아스트라의 결정·테라의 구체·루나의 초승달 코어와 추론 강도별 입자 밀도를 구분합니다.
-
-확인되지 않은 모델은 중립 조형으로 표시합니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 변경 알림과 상태 | 위성은 기록에서 명시적으로 관측한 작업 상태를 표시합니다. |
-| 모델 확인 | 관심 채팅 고정·기록 북마크·자리비움 요약·시간 슬라이더 재생을 제공하며 재생은 실제 모델 설정을 바꾸지 않습니다. |
-| 변경 알림과 상태 | 알림은 채팅 제목·이전 모델과 추론 강도·현재 모델과 추론 강도·기록된 이유를 비교합니다. |
-| 모델 확인 | 정확한 모델 ID와 원문 기록은 보존하고 표시 제목의 장식 이모지를 정리합니다. |
-
-마우스를 올리면 자동 닫힘을 멈추고 알림을 고정할 수 있습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 가림과 진단 자료 | 방송 모드는 열린 알림·제목·작업·툴팁을 가립니다. |
-| 가림과 진단 자료 | 진단 ZIP은 대화·인증·경로·이벤트 원문을 제외한 항목만 로컬에 저장합니다. |
-
-업데이트는 사용자가 확인을 눌러 공식 릴리스를 조회하고 SHA-256 대조 후 준비하며, 교체 후 실행 확인 실패 시 이전 실행 파일로 복구합니다.
-
-민트와 화이트 화면·나눔고딕 Bold를 사용합니다.
-
-글자 크기·가장자리 도킹·펼침·재생/일시 정지·모션 축소·자원 품질을 조절할 수 있으며 일시 정지 중에도 알림 감시는 계속됩니다.
-
-실제 한도는 **남은 사용 한도 비율**이며 남은 토큰 개수가 아닙니다.
-
-미확인은 0%와 구분합니다.
-
-선택 설정 관측과 실제 실행 기록 관측을 구분하며 로컬 기록이 서버 모델 신원을 보증하지 않습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 기록 확인 | 기록되지 않은 이유와 작업 상태를 만들어 내지 않습니다. |
-| 모델 확인 | 링·모델별 코어·추론 입자·작업 위성으로 기록을 볼 수 있는 선택 화면입니다. |
-| 설정 확인 | 관심 고정·보관·자리비움·재생·방송·한도·업데이트와 모션 설정을 확인합니다. |
-
-**오해하지 않을 점:** 슬라이더는 기록 재생이며 실제 모델 복귀가 아니고 미확인 모델·한도를 확정값으로 채우지 않습니다.
-
-[이 항목의 전체 조건·원문](#source-section-8)
-
-<a id="level-1--달력-모드와-기존-기능"></a>
-
-### 달력 모드와 기존 기능
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-2026~2099년의 [888개 월 테마](../%EC%97%B0%EB%8F%84%EB%B3%84_%EC%9B%94%EB%B3%84_%ED%85%8C%EB%A7%88_%EC%A0%84%EC%B2%B4.md)와 [CSV](../%EC%97%B0%EB%8F%84%EB%B3%84_%EC%9B%94%EB%B3%84_%ED%85%8C%EB%A7%88_%EC%A0%84%EC%B2%B4.csv), 날짜별 실제 메시 조형을 달력 모드로 보존합니다.
-
-공통 생성 규칙을 재사용하므로 888개 수작업 모델을 뜻하지 않습니다.
-
-한영 선 택·날씨·IP 기반 지역·시계·속도 조절을 유지합니다.
-
-하나의 GPU 작업자가 3840×2160 원본을 렌더하며 관측소 품질은 20/30/60fps 상한을 사용합니다.
-
-실제 생성률과 모니터 표시율은 별개이고 고정 240fps 달성을 주장하지 않습니다.
-
-날짜별 규칙으로 조형을 만들고 날씨·시계·언어·속도를 함께 제공합니다.
-
-2026~2099·888 테마·공통 생성 규칙과 GPU 렌더·품질 상한을 읽습니다.
-
-**오해하지 않을 점:** 수작업 모델 수·목표 생성률·실제 표시율·240fps 달성을 구분합니다.
-
-[이 항목의 전체 조건·원문](#source-section-9)
-
-<a id="level-1--모든-차수와-실제-자료"></a>
-
-### 모든 차수와 실제 자료
-
-코드·시안·설계·제외 자료와 각 차수 비교를 모아 연결합니다. 20차 소스 부재·21차 시안·최종 상태 안내와 원본/공개 SHA를 확인합니다.
-
-**오해하지 않을 점:** 확인되지 않은 제품 버전·src·diff를 만들거나 비공개 검증 원문을 게시하지 않습니다.
-
-[이 항목의 전체 조건·원문](#source-section-10)
-
-<a id="level-1--실행소스와-권리"></a>
-
-### 실행·소스와 권리
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 실행과 빌드 준비 | Windows 10/11 x64와 OpenGL 3.3을 지원하는 그래픽 드라이버가 필요합니다. |
-| 실행과 빌드 준비 | 단일 EXE는 Python 설치 없이 실행하고 설치 본은 현재 사용자용 바로 가기·제 거를 제공합니다. |
-
-GPU 준비/실패는 정적 표식 또는 오류 설명으로 구분합니다.
-
-공개 소스는 GitHub 자동 Source code ZIP 또는 이 저장소에서 받습니다.
-
-비공개 전체 개발 ZIP·개인 대화·지침·인증 자료는 배포하지 않습니다.
-
-기존 라이선스 고지를 보존하며 새 소스 라이선스를 임의 부여하지 않습니다.
-
-재빌드는 `python -B -X utf8 tools/build_distribution.py`를 사용합니다.
-
-원고가 없는 앱 작업으로 논문 PDF를 만들지 않았습니다.
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 실행 확인 | 실행 환경·단일 EXE/설치·원본과 공개 자료·권리 범위를 설명합니다. |
-| 실행과 빌드 준비 | Windows10/11x64·OpenGL3.3과 릴리스·소스·사용법·공개 범위를 대조합니다. |
-
-**오해하지 않을 점:** 로컬 기록·진단·인증·참조 자산의 제외와 사용 조건을 제품 기능과 분리합니다.
-
-[이 항목의 전체 조건·원문](#source-section-11)
-
-<a id="level-1이전-29차-합성-예시-화면"></a>
-
-### 이전 29차 합성 예시 화면
-
-이 항목은 다음 실제 조건으로 동작합니다.
-
-용어는 앞선 설명과 연결하고 값·입력·출력이 무엇을 가리키는지 함께 읽습니다.
-
-다음 이미지는 실제 Qt 앱에 합성 이벤트와 예시 값을 넣은 화면이며 개인 채팅·실계정 수치가 아닙니다.
-
-![실제 Qt·GPU로 표시한 합성 시연입니다. 예시 제목·72%는 실제 계정 잔량이나 실제 모델 변경을 증명하지 않습니다.](../images/observatory-29.png)
-
-![합성 기록으로 이전·현재 모델과 추론 강도 비교를 확인한 실제 Qt 화면입니다.](../images/history-29.png)
-
-![투명 위젯의 합성 시연이며 실제 ModernGL 프레임을 표시합니다.](../images/widget-29.png)
-
-| 역할·조건 | 동작과 확인할 내용 |
-| --- | --- |
-| 화면 확인 | 이전 관측소의 예시 상태를 넣어 만든 화면입니다. |
-| 관측 확인 | 그림의 기능·합성 데이터와 실제 기기의 운영 관측을 나눕니다. |
-
-**오해하지 않을 점:** 예시 화면을 계정 한도·서버 모델 신원·새 성능의 증거로 사용하지 않습니다.
-
-[이 항목의 전체 조건·원문](#source-section-12)
-
-<a id="level-1--40차-안내"></a>
-
-## 40차 · 이모지와 알림 가독성
-
-### 기능과 표시
-
-| 항목 | 동작·의미 |
-| --- | --- |
-| 읽는 순서 | 채팅 제목을 보고 이전·현재 모델과 추론 강도를 같은 줄에서 비교합니다. |
-| 이모지 | 🔄는 실행 기록의 변경, ⚙️는 선택 설정, 📋는 작업 배정, ▶️는 작업 재개입니다. |
-| 이유 | 별도 상자에서 짧은 설명을 읽습니다. 설명 더 보기로 전체 공개 원문을 엽니다. |
-| 버튼 | 기록 열기로 해당 기록을 열며 고정·보관·닫기도 계속 사용할 수 있습니다. |
-
-### 설정과 보존
-
-| 조건 | 처리 |
-| --- | --- |
-| 이전 기록 없음 | 이전 값을 추측하지 않고 기록 부재를 표시합니다. |
-| 테마·언어 | 한영·라이트/다크·사용자 색상·글자 배율을 유지합니다. |
-| 공개 이유 | 기록된 설명만 표시하며 비공개 추론이나 원인을 만들지 않습니다. |
-| 기존 기능 | 날짜별 과일·꽃 픽셀 모션, 감시·날씨·한도 기능은 유지합니다. |
-
-### 확인과 한계
-
-| 근거 | 범위·주의 |
-| --- | --- |
-| 화면 | 실제 Qt 알림을 합성 이벤트로 촬영해 전후 값과 이유 영역을 확인합니다. |
-| 독립 확인 | 앱에 사용된 이모지와 작은 화면·명시적 버튼 동작을 별도로 확인합니다. |
-| 기존 근거 | 변경하지 않은 기능은 기존 유효한 검사 결과를 재사용합니다. |
-| 지원 한계 | 운영체제에 없는 미래 이모지나 모든 환경의 무결함을 보장하지 않습니다. |
-| 모델 정보 | 로컬 관측이며 서버 모델 신원·비공개 추론의 증명이 아닙니다. |
-
-[40차 같은 수준](../../history/40차/README.md#user-content-reading-level-1)
-
-<a id="level-1--다음에-읽을-곳"></a>
-
-## 다음에 읽을 곳
-
-같은 관점의 [프로필](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨1.md)에서 다른 프로젝트로 이동하거나 위 차수표에서 구현의 변화를 읽습니다.
-
-다른 깊이가 필요하면 페이지 위의 수준 선택을 이용합니다.
-
-수치·예제 명령·비교 파일은 아래 전체 근거와 차수별 원문에서 함께 확인합니다.
-
-<a id="common-source"></a>
-## LEVEL 1 · 공통 근거 · 첫 화면의 원래 전체 설명
-
-<a name="-codex-orbit-320"></a>
-<a id="source-section-1"></a>
-## Codex Orbit 3.2.0
-
-연도·월·일에 맞춘 3D 테마를 기본으로 보여 주는 Windows 바탕화면 앱입니다. 관측소는 명시적으로 선택해 사용할 수 있습니다.
-
-로컬 기록에서 확인한 모델·추론 강도 변화와 작업 상태를 보여 주며, 실제 계정 사용 한도 비율·시계·기온을 함께 확인할 수 있습니다.
-
-[English](../../README.en.md) · [다운로드](../DOWNLOADS.md) · [사용법](../%EC%82%AC%EC%9A%A9%EB%B2%95.md) · [검증 범위](../%EA%B3%B5%EA%B0%9C%EA%B2%80%EC%A6%9D_32%EC%B0%A8.md) · [변경 기록](../../%EB%B3%80%EA%B2%BD%EA%B8%B0%EB%A1%9D_32%EC%B0%A8.md) · [권리·공개 범위](../../%EA%B3%B5%EA%B0%9C%EB%B2%94%EC%9C%84.md)
-
-
-<a id="source-section-2"></a>
-## 32차·지역 검색과 당일 입체 조형
-
-날짜 위젯은 고리와 좌우 장식 없이 당일 대상 하나를 표시합니다. 기존 888개 월별 주제와 일반 일 대상을 보존하고, 250개 국가·지역의 공휴일·지원 기념일에는 실제 행사 명과 특집 조형을 적용합니다. 미래 법 개정과 모든 도시 축제까지 확정한 자료는 아닙니다.
-
-지역 표시를 눌러 도시·주소·장소·국가를 직접 검색합니다. 선택 지점의 기온·날씨·습도·일출·일몰을 받아오며, 자동 IP 위치는 추정임을 표시합니다.
-
-알림은 이전·현재 모델과 추론 강도를 나란히 비교하고 짧은 설명과 접을 수 있는 원문으로 정리했습니다. 화면은 흰색·슬레이트 블루와 다크 테마를 제공합니다.
-
-[32차 상세](../../history/32%EC%B0%A8/README.md#reading-level-1) · [변경 기록](../../%EB%B3%80%EA%B2%BD%EA%B8%B0%EB%A1%9D_32%EC%B0%A8.md) · [지역·행사 범위](../2026-11-10_32%EC%B0%A8_%EC%A7%80%EC%97%AD%EA%B2%80%EC%83%89%EA%B3%BC%EA%B5%AD%EA%B0%80%EB%B3%84%ED%96%89%EC%82%AC_%EC%B6%94%EA%B0%80%EB%AA%85%EC%84%B8.md)
-
-<a id="source-section-3"></a>
-## 32차 실제 배포 본의 합성 화면
-
-실제 배포 EXE에서 개인 기록·네트워크 없이 검사한 화면입니다. 기온·습도·잔량과 모델 값은 합성 예시입니다. [검증 범위](../%EA%B3%B5%EA%B0%9C%EA%B2%80%EC%A6%9D_32%EC%B0%A8.md)
-
-![라이트 화면](../images/32-light-window-synthetic.png)
-
-![다크 화면](../images/32-dark-window-synthetic.png)
-
-<a id="source-section-4"></a>
-## 이전 31차 실제 배포 본의 합성 화면
-
-개인 기록 없이 만든 합성 작업입니다. 모델·추론 값은 화면 검사용 예시이며 실제 실행 모델이나 계정 상태를 뜻하지 않습니다.
-
-![라이트 합성 화면](../images/31-light-synthetic.png)
-
-![다크 합성 화면](../images/31-dark-synthetic.png)
-
-<a id="source-section-5"></a>
-## 31차·화면 마감과 테마 선택
-
-시스템·라이트·다크 화면 테마를 즉시 적용하고 선택을 저장합니다.
-
-언어·글자 크기·회전 속도는 같은 설정 영역에서 조절하고, 작업 현황에서 선택 설정과 최근 실행 관측을 구분합니다.
-
-화면 설정 메뉴는 움직임 줄이기·가장자리 붙이기·알림 소리·성능과 화질·문제 확인용 파일 저장·새 버전 확인을 설명합니다.
-
-프라이버시 모드는 화면의 제목과 작업 설명을 가리며 저장 원문을 유지합니다.
-
-날짜별 과일·세 금속 링·날짜 규칙과 모델·추론 변경 알림은 유지합니다.
-
-[31차 상세](../../history/31%EC%B0%A8/README.md#reading-level-1) · [변경 기록](../../%EB%B3%80%EA%B2%BD%EA%B8%B0%EB%A1%9D_32%EC%B0%A8.md)
-
-<a name="implementation-details"></a>
-
-<a name="-감시표시저장업데이트의-연결"></a>
-<a id="source-section-6"></a>
-## 감시·표시·저장·업데이트의 연결
-
-30차 소스에서 `notifier.Watcher`는 로컬 JSONL을 읽어 설정 관측·실행 관측·공개 이유를 구분하고 `app.py`가 알림·위젯·상세 이력을 표시합니다. `core.py`는 JSONL 꼬리 읽기·채팅 제목·화면 위치와 Markdown 적용/복구를 담당합니다. `activity.py`의 작업 상태와 `notice_format.py`의 표현을 렌더러의 장식 상태와 구분합니다.
-
-**경계:** 기록 읽기
-
-**실제 처리:** 30차 notifier는 읽기 묶음 512KiB·레코드 2MiB·파일 4096개·poll 총 8MiB·대기 256개·주기 0.2초 상한을 둡니다. 최초 기준 선과 새 기록 알림을 구분합니다.
-
-**경계:** 표시
-
-**실제 처리:** calendar가 기본이며 명시 선택한 관측소는 유지합니다. calendar_renderer·observatory_scene의 GPU 그림과 실제 모델/추론 기록은 별개입니다.
-
-**경계:** 계정 한도
-
-**실제 처리:** UsageClient가 codex.exe app-server를 QProcess 분리 파이프로 열고 읽기 요청합니다. 30초 갱신·12초 응답 제한·65초 이후 오래된 값 표시를 적용합니다.
-
-**경계:** 연결 실패
-
-**실제 처리:** 한도 조회 실패 때 이전 값을 stale로 표시하고 최대 3회,3/6/9초 지연으로 다시 연결합니다. 미확인을 0%로 바꾸지 않습니다.
-
-**경계:** 종료
-
-**실제 처리:** UsageClient.close는 타이머와 pending을 정리하고 종료 요청 뒤 500ms 대기, 필요하면 kill 후 500ms 대기합니다.
-
-**경계:** 배포 교체
-
-**실제 처리:** safe_update의 check →stage →apply 단계로 공식 릴리스·자산·SHA·로컬 경계를 검사하고 실행 확인 실패 시 이전 EXE를 복구합니다. MAX_DOWNLOAD는 512MiB입니다.
-
-
-사용자는 감시 경로·언어·표시 모드·모션/자원 품질을 고르고 새 알림의 이전/이후 값과 근거를 읽습니다.
-
-날씨·사용 한도·업데이트는 네트워크 또는 App Server 기능이며 로컬 감시기의 기능 범위와 나눠 봅니다. 방송 모드와 진단 ZIP의 공개 제외 조건을 유지합니다. 실제 사용 법·릴리스·빌드 안내와 차수별 함수/설정 참조는 아래에 연결되어 있습니다.
-
-[각 차수의 코드·조건·관측·전체 비교](../REVISION_INDEX.md)
-
-<a id="source-section-7"></a>
-## 30차·원래 날짜별 테마 기본 복원
-
-설정에 표시 모드가 없는 경우에도 원래 날짜별 달력 조형을 표시합니다. 모델 변경 이벤트를 받아도 날짜 제목과 조형은 유지합니다. 888개 월 테마·일별 디자인·색·재질·날짜 규칙은 바꾸지 않았습니다. 이전/현재 모델·추론 강도·알림 기능도 유지합니다.
-
-[30차 변경 기록](../../%EB%B3%80%EA%B2%BD%EA%B8%B0%EB%A1%9D_30%EC%B0%A8.md) · [검증 범위](../%EA%B3%B5%EA%B0%9C%EA%B2%80%EC%A6%9D_30%EC%B0%A8.md) · [29차와 전체 비교](../30%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md)
-
-<a id="source-section-8"></a>
-## 선택 가능한 29차 관측소 기능
-
-- 은색 금속 링 세 개가 서로 다른 축에서 움직입니다. 솔의 태양·아스트라의 결정·테라의 구체·루나의 초승달 코어와 추론 강도별 입자 밀도를 구분합니다. 확인되지 않은 모델은 중립 조형으로 표시합니다.
-- 위성은 기록에서 명시적으로 관측한 작업 상태를 표시합니다. 관심 채팅 고정·기록 북마크·자리비움 요약·시간 슬라이더 재생을 제공하며 재생은 실제 모델 설정을 바꾸지 않습니다.
-- 알림은 채팅 제목·이전 모델과 추론 강도·현재 모델과 추론 강도·기록된 이유를 비교합니다. 정확한 모델 ID와 원문 기록은 보존하고 표시 제목의 장식 이모지를 정리합니다. 마우스를 올리면 자동 닫힘을 멈추고 알림을 고정할 수 있습니다.
-- 방송 모드는 열린 알림·제목·작업·툴팁을 가립니다. 진단 ZIP은 대화·인증·경로·이벤트 원문을 제외한 항목만 로컬에 저장합니다. 업데이트는 사용자가 확인을 눌러 공식 릴리스를 조회하고 SHA-256 대조 후 준비하며, 교체 후 실행 확인 실패 시 이전 실행 파일로 복구합니다.
-- 민트와 화이트 화면·나눔고딕 Bold를 사용합니다. 글자 크기·가장자리 도킹·펼침·재생/일시 정지·모션 축소·자원 품질을 조절할 수 있으며 일시 정지 중에도 알림 감시는 계속됩니다.
-
-실제 한도는 **남은 사용 한도 비율**이며 남은 토큰 개수가 아닙니다. 미확인은 0%와 구분합니다. 선택 설정 관측과 실제 실행 기록 관측을 구분하며 로컬 기록이 서버 모델 신원을 보증하지 않습니다. 기록되지 않은 이유와 작업 상태를 만들어 내지 않습니다.
-
-<a id="source-section-9"></a>
-## 달력 모드와 기존 기능
-
-2026~2099년의 [888개 월 테마](../%EC%97%B0%EB%8F%84%EB%B3%84_%EC%9B%94%EB%B3%84_%ED%85%8C%EB%A7%88_%EC%A0%84%EC%B2%B4.md)와 [CSV](../%EC%97%B0%EB%8F%84%EB%B3%84_%EC%9B%94%EB%B3%84_%ED%85%8C%EB%A7%88_%EC%A0%84%EC%B2%B4.csv), 날짜별 실제 메시 조형을 달력 모드로 보존합니다.
-
-공통 생성 규칙을 재사용하므로 888개 수작업 모델을 뜻하지 않습니다.
-
-한영 선 택·날씨·IP 기반 지역·시계·속도 조절을 유지합니다.
-
-하나의 GPU 작업자가 3840×2160 원본을 렌더하며 관측소 품질은 20/30/60fps 상한을 사용합니다.
-
-실제 생성률과 모니터 표시율은 별개이고 고정 240fps 달성을 주장하지 않습니다.
-
-<a id="source-section-10"></a>
-## 모든 차수와 실제 자료
-
-[전체 목차](../REVISION_INDEX.md) · [차수별 보조 자료·시안·제외 대응](../ARCHIVE_FILES.md)
-
-<!-- 차수표 시작 -->
-| 차수 | 핵심 변경 | 자료 |
-| --- | --- | --- |
-| 1차 | Codex Orbit·1차 | **자료 폴더·원본:** [자료 폴더](../../history/01%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/01%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/01%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 2차 | Codex Orbit·2차 | **자료 폴더·원본:** [자료 폴더](../../history/02%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/02%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/02%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 3차 | Codex Orbit·3차 | **자료 폴더·원본:** [자료 폴더](../../history/03%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/03%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/03%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 4차 | Codex Orbit·4차 | **자료 폴더·원본:** [자료 폴더](../../history/04%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/04%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/04%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 5차 | Codex Orbit·5차 | **자료 폴더·원본:** [자료 폴더](../../history/05%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/05%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/05%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 6차 | Codex Orbit·6차 | **자료 폴더·원본:** [자료 폴더](../../history/06%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/06%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/06%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 7차 | Codex Orbit·7차 | **자료 폴더·원본:** [자료 폴더](../../history/07%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/07%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/07%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 8차 | Codex Orbit·8차 | **자료 폴더·원본:** [자료 폴더](../../history/08%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/08%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/08%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 9차 | Codex Orbit·9차 | **자료 폴더·원본:** [자료 폴더](../../history/09%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/09%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/09%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 10차 | Codex Orbit·10차 | **자료 폴더·원본:** [자료 폴더](../../history/10%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/10%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/10%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 11차 | Codex Orbit·11차 | **자료 폴더·원본:** [자료 폴더](../../history/11%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/11%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/11%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 12차 | Codex Orbit·12차 | **자료 폴더·원본:** [자료 폴더](../../history/12%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/12%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/12%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 13차 | Codex Orbit·13차 | **자료 폴더·원본:** [자료 폴더](../../history/13%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/13%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/13%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 14차 | Codex Orbit·14차 | **자료 폴더·원본:** [자료 폴더](../../history/14%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/14%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/14%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 15차 | Codex Orbit·15차 | **자료 폴더·원본:** [자료 폴더](../../history/15%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/15%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/15%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 16차 | Codex Orbit·16차 | **자료 폴더·원본:** [자료 폴더](../../history/16%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/16%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/16%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 17차 | Codex Orbit·17차 | **자료 폴더·원본:** [자료 폴더](../../history/17%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/17%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/17%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |
-| 18차 | Codex Orbit·18차 | **자료 폴더·원본:** [자료 폴더](../../history/18%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/18%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/18%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 19차 | Codex Orbit·19차 | **자료 폴더·원본:** [자료 폴더](../../history/19%EC%B0%A8) · **상세 설명:** [상세 설명](../../history/19%EC%B0%A8/README.md#reading-level-1) · **직전 비교·범위:** [전체 비교·범위](../../history/19%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98.diff) |

```
