# Full comparison

[Index](README.md) · [Next](part-002.md)

```diff
--- before/CHANGELOG.md
+++ after/CHANGELOG.md
@@ -1,3 +1,7 @@
+## 4.9.0 · Revision 49
+
+[Detailed behavior and comparison](history/49차/README.en.md)
+
 # 28차·2.11.0
 
 ## 3.4.0·34차
--- before/README.en.md
+++ after/README.en.md
@@ -1,8 +1,12 @@
-<!-- language-choice:start -->
-🔵 **한국어** · [English overview](en/README.md)
-<!-- language-choice:end -->
-
-<a name="-codex-orbit-320"></a>
+## Revision 49 · 4.9.0
+
+[English details and LEVEL 1–5](history/49차/README.en.md)
+
+<!-- language-choice:start -->
+🔵 **한국어** · [English overview](en/README.md)
+<!-- language-choice:end -->
+
+<a name="-codex-orbit-320"></a>
 
 
 ## Revision 44
@@ -20,288 +24,288 @@
 
 3.11.0 restores the selected compact notification design: drawn model icons and reasoning bars, inline reason, two explanation/detail links, and two bottom actions. [Revision 41](history/41차/README.md)
 
-
-<a id="codex-orbit-340"></a>
-<a id="codex-orbit-350"></a>
-<a id="codex-orbit-370"></a>
-<a id="codex-orbit-380"></a>
-# Codex Orbit
-
-<!-- user-levels:start -->
-**수준별 전체 안내:** [LEVEL 1 - Beginner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [LEVEL 2 - Explorer](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [LEVEL 3 - Practitioner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [LEVEL 4 - Advanced](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [LEVEL 5 - Expert](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)
-
-## Features and conditions
-
-| Feature | Input or condition | Behavior and limit |
-| --- | --- | --- |
-| Notifications | Observed local model and effort changes | Separates previous values, current values and published explanations. |
-| Calendar sculpture | Date, country and verified announced event dates | Preserves the daily subject while keeping text sharp. |
-| Location and weather | Automatic estimate or explicitly selected search result | Distinguishes precipitation intervals, zero and unavailable data. |
-| Account usage | Signed-in Codex account-limit percentages | Not an exact remaining-token count; original values remain available. |
-
-## Revision 34 · Pixel 3D sculptures and city festivals
-
-Daily subjects use pixel rendering of actual 3D meshes with a full vertical-axis turn.
-
-Labels and weather remain sharp.
-
-Automatic/Manual location controls, precipitation intervals and rounded percentage summaries retain original values.
-
-Catalog items, verified series, editions, unclassified items and announced dates are distinct.
-
-Worldwide completeness and unannounced future dates are not promised.
-
-Revision33 had no separate release.
-
-Its working originals are preserved as history in this publication and its work is integrated into Revision34.
-
-GPU work runs in an owned child process with a separate internal entry branch.
-
-Preparation within five seconds and the existing two-second displayed-frame check are separate criteria.
-
-Cleanup first requests normal shutdown, then limits any required forced cleanup to the owned Job; this is not an absolute guarantee against OS stalls.
-
-Final observations are reported separately in the verification document. [Details](history/34차/README.md) · [Revision33 working files](history/33차/README.md) · [Changes](변경기록_34차.md)
-
-
-<!-- user-levels:end -->
-
-## Revision 40
-
-**3.10.0** restores event-specific emoji and model/reasoning emoji, separates the reason panel and adds an explicit Open record button. [Revision 40](history/40차/README.md)
-
-## Revision 39 · Clear notification icons
-
-**3.9.0** uses drawn model, reasoning and action icons instead of font-dependent emoji. Exact previous/current values and original public explanations remain available. [Revision 39](history/39차/README.md)
-## Revision 38 · Readable change notifications
-
-**3.8.0** presents the chat title, previous/current values and a short public explanation in that order.
-
-| Area | Change |
-| --- | --- |
-| Comparison | Separate model and reasoning rows; highlight only changed current values |
-| Explanation | One short sentence; scrollable full public text in a separate window |
-| Date | YYYY/MM/DD; put the clock on a second line when space is narrow |
-
-[Revision details](history/38차/README.md) · [Downloads](docs/DOWNLOADS.md)
-
-## 37차 · 알림 센터와 감시 상태·업데이트 안내
-
-**3.7.0**은 관측 기록을 찾아보는 알림 센터, 감시 상태와 알림 표시 조절, 공식 업데이트 안내를 연결한 차수입니다. 시스템·라이트·다크와 날짜별 과일·꽃 픽셀 입체 조형은 유지합니다. 실제 기록과 미리보기, 구현된 기능과 아직 확인하지 않은 실행 범위를 구분합니다.
-
-| 영역 | 연결한 기능 |
-| --- | --- |
-| 알림 센터 | 검색·필터·묶음·요약·복사·CSV/JSON과 프라이버시 가림 |
-| 감시·알림 | 상태·재연결·조회 시각, 집중·음소거·표시 설정과 기록 없는 미리보기 |
-| 업데이트 | 공식 출처·공간·검증·단계·최근 결과와 실패 안내 |
-
-[50개 항목과 제약](docs/37차_50개개선.md) · [현재 다운로드](docs/DOWNLOADS.md) · [실제 최소 확인 범위](docs/37차_최소검사.md) · [전체 비교 목차](history/37차/비교/README.md)
-
-[LEVEL 1](history/37차/README.md#user-content-reading-level-1) · [LEVEL 2](history/37차/README.md#user-content-reading-level-2) · [LEVEL 3](history/37차/README.md#user-content-reading-level-3) · [LEVEL 4](history/37차/README.md#user-content-reading-level-4) · [LEVEL 5](history/37차/README.md#user-content-reading-level-5)
-
-관련 순수 기능 **21개**의 기존 통과 근거를 재사용합니다. 배포 파일과 GUI 연결의 실제 확인 범위는 [37차 최소 검사](docs/37차_최소검사.md)에서 구분합니다.
-
-지역 표시는 국가·시도·도시명과 식별자 정합성을 강화했습니다. 자동 위치는 연결망의 추정값이며 실제 기기 위치의 정확도를 보장하지 않습니다. [지역 표시 정합성](docs/37차_지역정합.md)
-
-## 36차·설치 선택 항목 정리
-
-제품 버전은 **3.5.0**을 유지하며 설치 파일만 교체했습니다.
-
-선택 화면 없이 **바탕화면 바로가기를 자동 생성**하고 완료 화면의 실행 체크 박스를 제거한 차수입니다.
-
-앱 EXE·150% 설정은 같은 버전 그대로입니다. [현재 다운로드](docs/DOWNLOADS.md)에서 새 Setup과 교체 전 35차해 시를 구분합니다.
-
-[LEVEL 1](history/36차/README.md#user-content-reading-level-1) · [LEVEL 2](history/36차/README.md#user-content-reading-level-2) · [LEVEL 3](history/36차/README.md#user-content-reading-level-3) · [LEVEL 4](history/36차/README.md#user-content-reading-level-4) · [LEVEL 5](history/36차/README.md#user-content-reading-level-5)
-
-## Revision 35 · Colors and ambient light
-
-Choose System, Light or Dark in **Appearance**, then open **Customize colors** beside it.
-
-Select one of six palettes, enter the accent and dark/light background hex values, or use the color picker.
-
-Ambient light ranges from 0 to 100; **0 turns it off**.
-
-The preview theme affects the preview only.
-
-**Apply** saves the selection, while **Cancel** keeps your previous settings.
-
-Restore defaults also requires Apply.
-
-Invalid colors show an explanation and disable Apply.
-
-A save failure restores the previous settings and colors.
-
-Your original color values are retained while readable foreground colors are adjusted.
-
-Daily fruit, flowers, holidays, city events and pixel 3D rotation remain available.
-
-Usage values, automatic/manual location and model, reasoning and task-resume notifications keep their existing meaning.
-
-Ambient lighting adds no full-window blur or separate animation timer.
-
-**3.5.0은 정식 배포 본**입니다.
-
-EXE·Setup 생성과 기본 실행의 최소 확인, 합성 화면 세 조합 완료와 네 번째 자동 검사 미완료, 설정 검사 시간 초과를 [검사 범위와 배포 상태](docs/35차_최소검사.md)에서 구분합니다.
-
-사용자는 150% 배율의 실사용이 정상이라고 직접 확인했습니다.
-
-이는 자동 검사 전체 통과와 구분합니다.
-
-
-## Revision 32
-
-One daily 3D subject replaces the calendar rings and side ornaments.
-
-Explicit city/place search supplies weather, humidity and sunrise/sunset.
-
-Country holiday templates cover 250 countries/territories with future-data limitations.
-
-IP location remains an estimate. [Details](history/32차/README.md) · [Changes](변경기록_32차.md)
-
-A Windows desktop app with the original date-based 3D calendar themes enabled by default.
-
-The observatory remains available as an explicit choice.
-
-Model-change notifications, account rate-limit percentages, time and weather are preserved.
-
-[한국어](README.md) · [Downloads](docs/DOWNLOADS.md) · [User guide](docs/Usage.en.md) · [Validation scope](docs/공개검증_32차.md) · [All revisions](docs/REVISION_INDEX.md)
-
-In the optional observatory, three silver mesh rings surround model-specific sun, crystal, sphere or crescent cores.
-
-Explicitly recorded agent states appear as satellites.
-
-Pins, bookmarks, history replay and an away summary help navigate records.
-
-Unknown values remain unknown.
-
-Replay does not change model settings, and local observations do not certify the server's model identity.
-
-Notifications compare the chat title, previous model/reasoning, current model/reasoning and recorded reason.
-
-Original IDs and records are preserved.
-
-Hover pauses dismissal; notifications can be pinned.
-
-Privacy mode masks titles, tasks and tooltips.
-
-Local diagnostic ZIPs exclude conversations, credentials, paths and raw events.
-
-User-triggered updates accept official releases, verify SHA-256 and restore the previous executable if the replacement fails its startup check.
-
-The white/slate-blue light interface and the dark theme use Nanum Gothic Bold.
-
-Docking, text scale, pause, reduced motion and resource quality are available.
-
-Monitoring continues while motion is paused.
-
-Remaining limits are percentages, not token counts.
-
-The calendar mode preserves 888 monthly themes for 2026–2099 and daily procedural geometry.
-
-One GPU worker keeps the 3840×2160 render source; observatory quality caps are 20/30/60fps.
-
-These are not claims of a fixed 240fps or monitor refresh rate.
-
-
-## Revision 31: synthetic screens from the packaged app
-
-These screens use synthetic activity without personal records. Model and reasoning values are test examples, not claims about actual execution or account state.
-
-![Light synthetic screen](docs/images/31-light-synthetic.png)
-
-![Dark synthetic screen](docs/images/31-dark-synthetic.png)
-
-## Version 3.1.0
-
-Choose System, Light or Dark appearance with saved preferences.
-
-Language, text size and rotation speed share a settings area.
-
-Overview separates selected settings from observed execution.
-
-Display settings explains motion, docking, sound, quality, diagnostics and updates.
-
-Privacy mode masks titles and task descriptions while preserving stored records.
-
-Date-based artwork and notification behavior are retained. [Revision 31](history/31차/README.md)
-
-## Version 3.0.1
-
-Missing display-mode settings now select the calendar.
-
-Model events preserve the date title and geometry.
-
-The existing yearly, monthly and daily theme code and assets remain unchanged. [Revision 30](history/30차/README.md) · [Validation](docs/공개검증_30차.md)
-
-## Revision history
-
-| 차수 | 핵심 변경 | 자료 |
-| --- | --- | --- |
-| 1차 | Codex Orbit·1차 | 폴더: [폴더](history/01차/) · 설명: [설명](history/01차/README.md) · 직전 차수와 실제 비교: [비교 대상 없는 근거](history/01차/직전차수.diff) |
-| 2차 | Codex Orbit·2차 | 폴더: [폴더](history/02차/) · 설명: [설명](history/02차/README.md) · 직전 차수와 실제 비교: 1차·[전체 차이](history/02차/직전차수.diff) |
-| 3차 | Codex Orbit·3차 | 폴더: [폴더](history/03차/) · 설명: [설명](history/03차/README.md) · 직전 차수와 실제 비교: 2차·[전체 차이](history/03차/직전차수.diff) |
-| 4차 | Codex Orbit·4차 | 폴더: [폴더](history/04차/) · 설명: [설명](history/04차/README.md) · 직전 차수와 실제 비교: 3차·[전체 차이](history/04차/직전차수.diff) |
-| 5차 | Codex Orbit·5차 | 폴더: [폴더](history/05차/) · 설명: [설명](history/05차/README.md) · 직전 차수와 실제 비교: 4차·[전체 차이](history/05차/직전차수.diff) |
-| 6차 | Codex Orbit·6차 | 폴더: [폴더](history/06차/) · 설명: [설명](history/06차/README.md) · 직전 차수와 실제 비교: 5차·[전체 차이](history/06%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 7차 | Codex Orbit·7차 | 폴더: [폴더](history/07차/) · 설명: [설명](history/07차/README.md) · 직전 차수와 실제 비교: 6차·[전체 차이](history/07차/직전차수.diff) |
-| 8차 | Codex Orbit·8차 | 폴더: [폴더](history/08차/) · 설명: [설명](history/08차/README.md) · 직전 차수와 실제 비교: 7차·[전체 차이](history/08차/직전차수.diff) |
-| 9차 | Codex Orbit·9차 | 폴더: [폴더](history/09차/) · 설명: [설명](history/09차/README.md) · 직전 차수와 실제 비교: 8차·[전체 차이](history/09차/직전차수.diff) |
-| 10차 | Codex Orbit·10차 | 폴더: [폴더](history/10차/) · 설명: [설명](history/10차/README.md) · 직전 차수와 실제 비교: 9차·[전체 차이](history/10차/직전차수.diff) |
-| 11차 | Codex Orbit·11차 | 폴더: [폴더](history/11차/) · 설명: [설명](history/11차/README.md) · 직전 차수와 실제 비교: 10차·[전체 차이](history/11차/직전차수.diff) |
-| 12차 | Codex Orbit·12차 | 폴더: [폴더](history/12차/) · 설명: [설명](history/12차/README.md) · 직전 차수와 실제 비교: 11차·[전체 차이](history/12차/직전차수.diff) |
-| 13차 | Codex Orbit·13차 | 폴더: [폴더](history/13차/) · 설명: [설명](history/13차/README.md) · 직전 차수와 실제 비교: 12차·[전체 차이](history/13차/직전차수.diff) |
-| 14차 | Codex Orbit·14차 | 폴더: [폴더](history/14차/) · 설명: [설명](history/14차/README.md) · 직전 차수와 실제 비교: 13차·[전체 차이](history/14차/직전차수.diff) |
-| 15차 | Codex Orbit·15차 | 폴더: [폴더](history/15차/) · 설명: [설명](history/15차/README.md) · 직전 차수와 실제 비교: 14차·[전체 차이](history/15차/직전차수.diff) |
-| 16차 | Codex Orbit·16차 | 폴더: [폴더](history/16차/) · 설명: [설명](history/16차/README.md) · 직전 차수와 실제 비교: 15차·[전체 차이](history/16차/직전차수.diff) |
-| 17차 | Codex Orbit·17차 | 폴더: [폴더](history/17차/) · 설명: [설명](history/17차/README.md) · 직전 차수와 실제 비교: 16차·[전체 차이](history/17차/직전차수.diff) |
-| 18차 | Codex Orbit·18차 | 폴더: [폴더](history/18차/) · 설명: [설명](history/18차/README.md) · 직전 차수와 실제 비교: 17차·[전체 차이](history/18%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 19차 | Codex Orbit·19차 | 폴더: [폴더](history/19차/) · 설명: [설명](history/19차/README.md) · 직전 차수와 실제 비교: 18차·[전체 차이](history/19차/직전차수.diff) |
-| 20차 | Codex Orbit·20차 | 폴더: [폴더](docs/20차/) · 설명: [설명](docs/20차/README.md) · 직전 차수와 실제 비교: [비교 대상 없는 근거](docs/20차/README.md) |
-| 21차 | Codex Orbit·21차 | 폴더: [폴더](history/21차/) · 설명: [설명](history/21차/README.md) · 직전 차수와 실제 비교: 19차·[전체 차이](history/21차/직전차수.diff) |
-| 22차 | Codex Orbit·22차 | 폴더: [폴더](history/22차/) · 설명: [설명](history/22차/README.md) · 직전 차수와 실제 비교: 21차·[전체 차이](history/22%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 23차 | Codex Orbit·23차 | 폴더: [폴더](history/23차/) · 설명: [설명](history/23차/README.md) · 직전 차수와 실제 비교: 22차·[전체 차이](history/23%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 24차 | Codex Orbit·24차 | 폴더: [폴더](history/24차/) · 설명: [설명](history/24차/README.md) · 직전 차수와 실제 비교: 23차·[전체 차이](history/24차/직전차수.diff) |
-| 25차 | Codex Orbit·25차 | 폴더: [폴더](history/25/) · 설명: [설명](history/25/README.md) · 직전 차수와 실제 비교: 24차·[전체 차이](history/25/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 26차 | Codex Orbit·26차 | 폴더: [폴더](history/26/) · 설명: [설명](history/26/README.md) · 직전 차수와 실제 비교: 25차·[전체 차이](history/26/직전차수.diff) |
-| 27차 | Codex Orbit·27차 | 폴더: [폴더](history/27/) · 설명: [설명](history/27/README.md) · 직전 차수와 실제 비교: 26차·[전체 차이](docs/27차_전체변경.diff) |
-| 28차 | Codex Orbit·28차 | 폴더: [폴더](history/28/) · 설명: [설명](history/28/README.md) · 직전 차수와 실제 비교: 27차·[전체 차이](docs/28%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 29차 | Codex Orbit·29차 | 폴더: [폴더](history/29차/) · 설명: [설명](history/29차/README.md) · 직전 차수와 실제 비교: 28차·[전체 차이](history/29%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 30차 | Codex Orbit·30차 | 폴더: [폴더](history/30차/) · 설명: [설명](history/30차/README.md) · 직전 차수와 실제 비교: 29차·[전체 차이](history/30차/직전차수.diff) |
-| 31차 | 화면 마감과 테마 선택 | 폴더: [폴더](history/31차/) · 설명: [설명](history/31차/README.md) · 직전 차수와 실제 비교: 30차·[전체 차이](history/31차/직전차수.diff) |
-| 32차 | 지역 검색과 날짜별 입체 조형 | 폴더: [자료 폴더](history/32차) · 설명: [상세 설명](history/32차/README.md) · 직전 차수와 실제 비교: [전체 비교·범위](docs/32%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 33차 | 자동 위치·강수량·도시 행사 진행 자료 | 자료 폴더: [자료 폴더](history/33차) · 상세 설명: [상세 설명](history/33차/README.md) · 직전 비교·범위: [전체 비교·범위](history/33%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
-| 34차 | 픽셀 입체 조형과 도시 행사 | 자료 폴더: [자료 폴더](history/34차) · 상세 설명: [상세 설명](history/34차/README.md) · 직전 비교·범위: [전체 비교·범위](docs/34%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 35차 | 개발자용 색상과 조명 | 자료 폴더: [자료 폴더](history/35차) · 상세 설명: [상세 설명](history/35차/README.md) · 직전 비교·범위: [전체 비교·범위](docs/35%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
-| 36차 | 설치 선택 항목 정리 | 자료 폴더: [자료 폴더](history/36차) · 상세 설명: [상세 설명](history/36차/README.md) · 직전 비교·범위: [전체 비교·범위](history/36차/직전차수.diff) |
-| 37차 | 알림 센터·감시 상태·업데이트 안내 | 자료 폴더: [자료 폴더](history/37차) · 상세 설명: [상세 설명](history/37차/README.md) · 직전 비교·범위: [전체 비교·범위](history/37차/비교/README.md) |
-| 38차 | 알림 가독성·연도 포함 날짜 | 자료 폴더: [자료 폴더](history/38차) · 상세 설명: [상세 설명](history/38차/README.md) · 직전 비교·범위: [전체 비교·범위](history/38차/비교.md) |
-| 39차 | 그림 아이콘·선명한 변경 알림 | 자료 폴더: [자료 폴더](history/39차) · 상세 설명: [상세 설명](history/39차/README.md) · 직전 비교·범위: [전체 비교·범위](history/39차/비교.md) |
-| 40차 | 이모지 복원·읽기 쉬운 변경 이유 | 자료 폴더: [자료 폴더](history/40차) · 상세 설명: [상세 설명](history/40차/README.md) · 직전 비교·범위: [전체 비교·범위](history/40차/비교.md) |
-| 41차 | 선택한 당시 알림 디자인 | 자료 폴더: [자료 폴더](history/41차) · 상세 설명: [상세 설명](history/41차/README.md) · 직전 비교·범위: [전체 비교·범위](history/41차/비교.md) |
-| 43차 | 1분 날씨·연결별 도시 보정 | 자료 폴더: [자료 폴더](history/43차) · 상세 설명: [상세 설명](history/43차/README.md) · 직전 비교·범위: [전체 비교·범위](history/43차/비교.md) |
-| 44차 | 알림·내부 화면 통일과 날짜별 위젯 확인 | 자료 폴더: [자료 폴더](history/44차) · 상세 설명: [상세 설명](history/44차/README.md) · 직전 비교·범위: [전체 비교·범위](history/44차/비교.md) |
-| 최종 | Codex Orbit · 최종 | 폴더: [폴더](docs/최종/) · 설명: [설명](docs/최종/README.md) · 직전 차수와 실제 비교: [비교 대상 없는 근거](docs/최종/README.md) |
-
-Historical sources and supporting documents/assets are preserved with full comparisons, byte counts and SHA-256. [Archive manifests](docs/ARCHIVE_FILES.md) distinguish original copies, privacy edits and exclusions.
-
-Design images use synthetic examples.
-
-No private full-source ZIP, personal conversations, operating memories or credentials are published.
-
-Existing legal notices are preserved; no new license is assigned.
-
-This software work has no manuscript requiring a paper PDF.
-
-
-## Synthetic examples
-
-Actual Qt screens using synthetic events and example values; no private chats or real account readings.
-
-![Synthetic Qt example](docs/images/observatory-29.png)
-
-![Synthetic Qt example](docs/images/history-29.png)
-
-![Synthetic Qt example](docs/images/widget-29.png)
-
-
-**37차 픽셀 모션 수리:** 날짜별 대상 133종과 도시 행사 형상 8종의 회전을 확인했습니다. [실제 확인 범위와 장면 준비 수리](docs/37차_3D초기화.md)를 함께 읽어 주세요.
+
+<a id="codex-orbit-340"></a>
+<a id="codex-orbit-350"></a>
+<a id="codex-orbit-370"></a>
+<a id="codex-orbit-380"></a>
+# Codex Orbit
+
+<!-- user-levels:start -->
+**수준별 전체 안내:** [LEVEL 1 - Beginner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [LEVEL 2 - Explorer](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [LEVEL 3 - Practitioner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [LEVEL 4 - Advanced](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [LEVEL 5 - Expert](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)
+
+## Features and conditions
+
+| Feature | Input or condition | Behavior and limit |
+| --- | --- | --- |
+| Notifications | Observed local model and effort changes | Separates previous values, current values and published explanations. |
+| Calendar sculpture | Date, country and verified announced event dates | Preserves the daily subject while keeping text sharp. |
+| Location and weather | Automatic estimate or explicitly selected search result | Distinguishes precipitation intervals, zero and unavailable data. |
+| Account usage | Signed-in Codex account-limit percentages | Not an exact remaining-token count; original values remain available. |
+
+## Revision 34 · Pixel 3D sculptures and city festivals
+
+Daily subjects use pixel rendering of actual 3D meshes with a full vertical-axis turn.
+
+Labels and weather remain sharp.
+
+Automatic/Manual location controls, precipitation intervals and rounded percentage summaries retain original values.
+
+Catalog items, verified series, editions, unclassified items and announced dates are distinct.
+
+Worldwide completeness and unannounced future dates are not promised.
+
+Revision33 had no separate release.
+
+Its working originals are preserved as history in this publication and its work is integrated into Revision34.
+
+GPU work runs in an owned child process with a separate internal entry branch.
+
+Preparation within five seconds and the existing two-second displayed-frame check are separate criteria.
+
+Cleanup first requests normal shutdown, then limits any required forced cleanup to the owned Job; this is not an absolute guarantee against OS stalls.
+
+Final observations are reported separately in the verification document. [Details](history/34차/README.md) · [Revision33 working files](history/33차/README.md) · [Changes](변경기록_34차.md)
+
+
+<!-- user-levels:end -->
+
+## Revision 40
+
+**3.10.0** restores event-specific emoji and model/reasoning emoji, separates the reason panel and adds an explicit Open record button. [Revision 40](history/40차/README.md)
+
+## Revision 39 · Clear notification icons
+
+**3.9.0** uses drawn model, reasoning and action icons instead of font-dependent emoji. Exact previous/current values and original public explanations remain available. [Revision 39](history/39차/README.md)
+## Revision 38 · Readable change notifications
+
+**3.8.0** presents the chat title, previous/current values and a short public explanation in that order.
+
+| Area | Change |
+| --- | --- |
+| Comparison | Separate model and reasoning rows; highlight only changed current values |
+| Explanation | One short sentence; scrollable full public text in a separate window |
+| Date | YYYY/MM/DD; put the clock on a second line when space is narrow |
+
+[Revision details](history/38차/README.md) · [Downloads](docs/DOWNLOADS.md)
+
+## 37차 · 알림 센터와 감시 상태·업데이트 안내
+
+**3.7.0**은 관측 기록을 찾아보는 알림 센터, 감시 상태와 알림 표시 조절, 공식 업데이트 안내를 연결한 차수입니다. 시스템·라이트·다크와 날짜별 과일·꽃 픽셀 입체 조형은 유지합니다. 실제 기록과 미리보기, 구현된 기능과 아직 확인하지 않은 실행 범위를 구분합니다.
+
+| 영역 | 연결한 기능 |
+| --- | --- |
+| 알림 센터 | 검색·필터·묶음·요약·복사·CSV/JSON과 프라이버시 가림 |
+| 감시·알림 | 상태·재연결·조회 시각, 집중·음소거·표시 설정과 기록 없는 미리보기 |
+| 업데이트 | 공식 출처·공간·검증·단계·최근 결과와 실패 안내 |
+
+[50개 항목과 제약](docs/37차_50개개선.md) · [현재 다운로드](docs/DOWNLOADS.md) · [실제 최소 확인 범위](docs/37차_최소검사.md) · [전체 비교 목차](history/37차/비교/README.md)
+
+[LEVEL 1](history/37차/README.md#user-content-reading-level-1) · [LEVEL 2](history/37차/README.md#user-content-reading-level-2) · [LEVEL 3](history/37차/README.md#user-content-reading-level-3) · [LEVEL 4](history/37차/README.md#user-content-reading-level-4) · [LEVEL 5](history/37차/README.md#user-content-reading-level-5)
+
+관련 순수 기능 **21개**의 기존 통과 근거를 재사용합니다. 배포 파일과 GUI 연결의 실제 확인 범위는 [37차 최소 검사](docs/37차_최소검사.md)에서 구분합니다.
+
+지역 표시는 국가·시도·도시명과 식별자 정합성을 강화했습니다. 자동 위치는 연결망의 추정값이며 실제 기기 위치의 정확도를 보장하지 않습니다. [지역 표시 정합성](docs/37차_지역정합.md)
+
+## 36차·설치 선택 항목 정리
+
+제품 버전은 **3.5.0**을 유지하며 설치 파일만 교체했습니다.
+
+선택 화면 없이 **바탕화면 바로가기를 자동 생성**하고 완료 화면의 실행 체크 박스를 제거한 차수입니다.
+
+앱 EXE·150% 설정은 같은 버전 그대로입니다. [현재 다운로드](docs/DOWNLOADS.md)에서 새 Setup과 교체 전 35차해 시를 구분합니다.
+
+[LEVEL 1](history/36차/README.md#user-content-reading-level-1) · [LEVEL 2](history/36차/README.md#user-content-reading-level-2) · [LEVEL 3](history/36차/README.md#user-content-reading-level-3) · [LEVEL 4](history/36차/README.md#user-content-reading-level-4) · [LEVEL 5](history/36차/README.md#user-content-reading-level-5)
+
+## Revision 35 · Colors and ambient light
+
+Choose System, Light or Dark in **Appearance**, then open **Customize colors** beside it.
+
+Select one of six palettes, enter the accent and dark/light background hex values, or use the color picker.
+
+Ambient light ranges from 0 to 100; **0 turns it off**.
+
+The preview theme affects the preview only.
+
+**Apply** saves the selection, while **Cancel** keeps your previous settings.
+
+Restore defaults also requires Apply.
+
+Invalid colors show an explanation and disable Apply.
+
+A save failure restores the previous settings and colors.
+
+Your original color values are retained while readable foreground colors are adjusted.
+
+Daily fruit, flowers, holidays, city events and pixel 3D rotation remain available.
+
+Usage values, automatic/manual location and model, reasoning and task-resume notifications keep their existing meaning.
+
+Ambient lighting adds no full-window blur or separate animation timer.
+
+**3.5.0은 정식 배포 본**입니다.
+
+EXE·Setup 생성과 기본 실행의 최소 확인, 합성 화면 세 조합 완료와 네 번째 자동 검사 미완료, 설정 검사 시간 초과를 [검사 범위와 배포 상태](docs/35차_최소검사.md)에서 구분합니다.
+
+사용자는 150% 배율의 실사용이 정상이라고 직접 확인했습니다.
+
+이는 자동 검사 전체 통과와 구분합니다.
+
+
+## Revision 32
+
+One daily 3D subject replaces the calendar rings and side ornaments.
+
+Explicit city/place search supplies weather, humidity and sunrise/sunset.
+
+Country holiday templates cover 250 countries/territories with future-data limitations.
+
+IP location remains an estimate. [Details](history/32차/README.md) · [Changes](변경기록_32차.md)
+
+A Windows desktop app with the original date-based 3D calendar themes enabled by default.
+
+The observatory remains available as an explicit choice.
+
+Model-change notifications, account rate-limit percentages, time and weather are preserved.
+
+[한국어](README.md) · [Downloads](docs/DOWNLOADS.md) · [User guide](docs/Usage.en.md) · [Validation scope](docs/공개검증_32차.md) · [All revisions](docs/REVISION_INDEX.md)
+
+In the optional observatory, three silver mesh rings surround model-specific sun, crystal, sphere or crescent cores.
+
+Explicitly recorded agent states appear as satellites.
+
+Pins, bookmarks, history replay and an away summary help navigate records.
+
+Unknown values remain unknown.
+
+Replay does not change model settings, and local observations do not certify the server's model identity.
+
+Notifications compare the chat title, previous model/reasoning, current model/reasoning and recorded reason.
+
+Original IDs and records are preserved.
+
+Hover pauses dismissal; notifications can be pinned.
+
+Privacy mode masks titles, tasks and tooltips.
+
+Local diagnostic ZIPs exclude conversations, credentials, paths and raw events.
+
+User-triggered updates accept official releases, verify SHA-256 and restore the previous executable if the replacement fails its startup check.
+
+The white/slate-blue light interface and the dark theme use Nanum Gothic Bold.
+
+Docking, text scale, pause, reduced motion and resource quality are available.
+
+Monitoring continues while motion is paused.
+
+Remaining limits are percentages, not token counts.
+
+The calendar mode preserves 888 monthly themes for 2026–2099 and daily procedural geometry.
+
+One GPU worker keeps the 3840×2160 render source; observatory quality caps are 20/30/60fps.
+
+These are not claims of a fixed 240fps or monitor refresh rate.
+
+
+## Revision 31: synthetic screens from the packaged app
+
+These screens use synthetic activity without personal records. Model and reasoning values are test examples, not claims about actual execution or account state.
+
+![Light synthetic screen](docs/images/31-light-synthetic.png)
+
+![Dark synthetic screen](docs/images/31-dark-synthetic.png)
+
+## Version 3.1.0
+
+Choose System, Light or Dark appearance with saved preferences.
+
+Language, text size and rotation speed share a settings area.
+
+Overview separates selected settings from observed execution.
+
+Display settings explains motion, docking, sound, quality, diagnostics and updates.
+
+Privacy mode masks titles and task descriptions while preserving stored records.
+
+Date-based artwork and notification behavior are retained. [Revision 31](history/31차/README.md)
+
+## Version 3.0.1
+
+Missing display-mode settings now select the calendar.
+
+Model events preserve the date title and geometry.
+
+The existing yearly, monthly and daily theme code and assets remain unchanged. [Revision 30](history/30차/README.md) · [Validation](docs/공개검증_30차.md)
+
+## Revision history
+
+| 차수 | 핵심 변경 | 자료 |
+| --- | --- | --- |
+| 1차 | Codex Orbit·1차 | 폴더: [폴더](history/01차/) · 설명: [설명](history/01차/README.md) · 직전 차수와 실제 비교: [비교 대상 없는 근거](history/01차/직전차수.diff) |
+| 2차 | Codex Orbit·2차 | 폴더: [폴더](history/02차/) · 설명: [설명](history/02차/README.md) · 직전 차수와 실제 비교: 1차·[전체 차이](history/02차/직전차수.diff) |
+| 3차 | Codex Orbit·3차 | 폴더: [폴더](history/03차/) · 설명: [설명](history/03차/README.md) · 직전 차수와 실제 비교: 2차·[전체 차이](history/03차/직전차수.diff) |
+| 4차 | Codex Orbit·4차 | 폴더: [폴더](history/04차/) · 설명: [설명](history/04차/README.md) · 직전 차수와 실제 비교: 3차·[전체 차이](history/04차/직전차수.diff) |
+| 5차 | Codex Orbit·5차 | 폴더: [폴더](history/05차/) · 설명: [설명](history/05차/README.md) · 직전 차수와 실제 비교: 4차·[전체 차이](history/05차/직전차수.diff) |
+| 6차 | Codex Orbit·6차 | 폴더: [폴더](history/06차/) · 설명: [설명](history/06차/README.md) · 직전 차수와 실제 비교: 5차·[전체 차이](history/06%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
+| 7차 | Codex Orbit·7차 | 폴더: [폴더](history/07차/) · 설명: [설명](history/07차/README.md) · 직전 차수와 실제 비교: 6차·[전체 차이](history/07차/직전차수.diff) |
+| 8차 | Codex Orbit·8차 | 폴더: [폴더](history/08차/) · 설명: [설명](history/08차/README.md) · 직전 차수와 실제 비교: 7차·[전체 차이](history/08차/직전차수.diff) |
+| 9차 | Codex Orbit·9차 | 폴더: [폴더](history/09차/) · 설명: [설명](history/09차/README.md) · 직전 차수와 실제 비교: 8차·[전체 차이](history/09차/직전차수.diff) |
+| 10차 | Codex Orbit·10차 | 폴더: [폴더](history/10차/) · 설명: [설명](history/10차/README.md) · 직전 차수와 실제 비교: 9차·[전체 차이](history/10차/직전차수.diff) |
+| 11차 | Codex Orbit·11차 | 폴더: [폴더](history/11차/) · 설명: [설명](history/11차/README.md) · 직전 차수와 실제 비교: 10차·[전체 차이](history/11차/직전차수.diff) |
+| 12차 | Codex Orbit·12차 | 폴더: [폴더](history/12차/) · 설명: [설명](history/12차/README.md) · 직전 차수와 실제 비교: 11차·[전체 차이](history/12차/직전차수.diff) |
+| 13차 | Codex Orbit·13차 | 폴더: [폴더](history/13차/) · 설명: [설명](history/13차/README.md) · 직전 차수와 실제 비교: 12차·[전체 차이](history/13차/직전차수.diff) |
+| 14차 | Codex Orbit·14차 | 폴더: [폴더](history/14차/) · 설명: [설명](history/14차/README.md) · 직전 차수와 실제 비교: 13차·[전체 차이](history/14차/직전차수.diff) |
+| 15차 | Codex Orbit·15차 | 폴더: [폴더](history/15차/) · 설명: [설명](history/15차/README.md) · 직전 차수와 실제 비교: 14차·[전체 차이](history/15차/직전차수.diff) |
+| 16차 | Codex Orbit·16차 | 폴더: [폴더](history/16차/) · 설명: [설명](history/16차/README.md) · 직전 차수와 실제 비교: 15차·[전체 차이](history/16차/직전차수.diff) |
+| 17차 | Codex Orbit·17차 | 폴더: [폴더](history/17차/) · 설명: [설명](history/17차/README.md) · 직전 차수와 실제 비교: 16차·[전체 차이](history/17차/직전차수.diff) |
+| 18차 | Codex Orbit·18차 | 폴더: [폴더](history/18차/) · 설명: [설명](history/18차/README.md) · 직전 차수와 실제 비교: 17차·[전체 차이](history/18%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
+| 19차 | Codex Orbit·19차 | 폴더: [폴더](history/19차/) · 설명: [설명](history/19차/README.md) · 직전 차수와 실제 비교: 18차·[전체 차이](history/19차/직전차수.diff) |
+| 20차 | Codex Orbit·20차 | 폴더: [폴더](docs/20차/) · 설명: [설명](docs/20차/README.md) · 직전 차수와 실제 비교: [비교 대상 없는 근거](docs/20차/README.md) |
+| 21차 | Codex Orbit·21차 | 폴더: [폴더](history/21차/) · 설명: [설명](history/21차/README.md) · 직전 차수와 실제 비교: 19차·[전체 차이](history/21차/직전차수.diff) |
+| 22차 | Codex Orbit·22차 | 폴더: [폴더](history/22차/) · 설명: [설명](history/22차/README.md) · 직전 차수와 실제 비교: 21차·[전체 차이](history/22%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
+| 23차 | Codex Orbit·23차 | 폴더: [폴더](history/23차/) · 설명: [설명](history/23차/README.md) · 직전 차수와 실제 비교: 22차·[전체 차이](history/23%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
+| 24차 | Codex Orbit·24차 | 폴더: [폴더](history/24차/) · 설명: [설명](history/24차/README.md) · 직전 차수와 실제 비교: 23차·[전체 차이](history/24차/직전차수.diff) |
+| 25차 | Codex Orbit·25차 | 폴더: [폴더](history/25/) · 설명: [설명](history/25/README.md) · 직전 차수와 실제 비교: 24차·[전체 차이](history/25/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
+| 26차 | Codex Orbit·26차 | 폴더: [폴더](history/26/) · 설명: [설명](history/26/README.md) · 직전 차수와 실제 비교: 25차·[전체 차이](history/26/직전차수.diff) |
+| 27차 | Codex Orbit·27차 | 폴더: [폴더](history/27/) · 설명: [설명](history/27/README.md) · 직전 차수와 실제 비교: 26차·[전체 차이](docs/27차_전체변경.diff) |
+| 28차 | Codex Orbit·28차 | 폴더: [폴더](history/28/) · 설명: [설명](history/28/README.md) · 직전 차수와 실제 비교: 27차·[전체 차이](docs/28%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
+| 29차 | Codex Orbit·29차 | 폴더: [폴더](history/29차/) · 설명: [설명](history/29차/README.md) · 직전 차수와 실제 비교: 28차·[전체 차이](history/29%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
+| 30차 | Codex Orbit·30차 | 폴더: [폴더](history/30차/) · 설명: [설명](history/30차/README.md) · 직전 차수와 실제 비교: 29차·[전체 차이](history/30차/직전차수.diff) |
+| 31차 | 화면 마감과 테마 선택 | 폴더: [폴더](history/31차/) · 설명: [설명](history/31차/README.md) · 직전 차수와 실제 비교: 30차·[전체 차이](history/31차/직전차수.diff) |
+| 32차 | 지역 검색과 날짜별 입체 조형 | 폴더: [자료 폴더](history/32차) · 설명: [상세 설명](history/32차/README.md) · 직전 차수와 실제 비교: [전체 비교·범위](docs/32%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
+| 33차 | 자동 위치·강수량·도시 행사 진행 자료 | 자료 폴더: [자료 폴더](history/33차) · 상세 설명: [상세 설명](history/33차/README.md) · 직전 비교·범위: [전체 비교·범위](history/33%EC%B0%A8/%EC%A7%81%EC%A0%84%EC%B0%A8%EC%88%98-%EC%97%B4%EB%9E%8C.md) |
+| 34차 | 픽셀 입체 조형과 도시 행사 | 자료 폴더: [자료 폴더](history/34차) · 상세 설명: [상세 설명](history/34차/README.md) · 직전 비교·범위: [전체 비교·범위](docs/34%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
+| 35차 | 개발자용 색상과 조명 | 자료 폴더: [자료 폴더](history/35차) · 상세 설명: [상세 설명](history/35차/README.md) · 직전 비교·범위: [전체 비교·범위](docs/35%EC%B0%A8_%EC%A0%84%EC%B2%B4%EB%B3%80%EA%B2%BD-%EC%97%B4%EB%9E%8C.md) |
+| 36차 | 설치 선택 항목 정리 | 자료 폴더: [자료 폴더](history/36차) · 상세 설명: [상세 설명](history/36차/README.md) · 직전 비교·범위: [전체 비교·범위](history/36차/직전차수.diff) |
+| 37차 | 알림 센터·감시 상태·업데이트 안내 | 자료 폴더: [자료 폴더](history/37차) · 상세 설명: [상세 설명](history/37차/README.md) · 직전 비교·범위: [전체 비교·범위](history/37차/비교/README.md) |
+| 38차 | 알림 가독성·연도 포함 날짜 | 자료 폴더: [자료 폴더](history/38차) · 상세 설명: [상세 설명](history/38차/README.md) · 직전 비교·범위: [전체 비교·범위](history/38차/비교.md) |
+| 39차 | 그림 아이콘·선명한 변경 알림 | 자료 폴더: [자료 폴더](history/39차) · 상세 설명: [상세 설명](history/39차/README.md) · 직전 비교·범위: [전체 비교·범위](history/39차/비교.md) |
+| 40차 | 이모지 복원·읽기 쉬운 변경 이유 | 자료 폴더: [자료 폴더](history/40차) · 상세 설명: [상세 설명](history/40차/README.md) · 직전 비교·범위: [전체 비교·범위](history/40차/비교.md) |
+| 41차 | 선택한 당시 알림 디자인 | 자료 폴더: [자료 폴더](history/41차) · 상세 설명: [상세 설명](history/41차/README.md) · 직전 비교·범위: [전체 비교·범위](history/41차/비교.md) |
+| 43차 | 1분 날씨·연결별 도시 보정 | 자료 폴더: [자료 폴더](history/43차) · 상세 설명: [상세 설명](history/43차/README.md) · 직전 비교·범위: [전체 비교·범위](history/43차/비교.md) |
+| 44차 | 알림·내부 화면 통일과 날짜별 위젯 확인 | 자료 폴더: [자료 폴더](history/44차) · 상세 설명: [상세 설명](history/44차/README.md) · 직전 비교·범위: [전체 비교·범위](history/44차/비교.md) |
+| 최종 | Codex Orbit · 최종 | 폴더: [폴더](docs/최종/) · 설명: [설명](docs/최종/README.md) · 직전 차수와 실제 비교: [비교 대상 없는 근거](docs/최종/README.md) |
+
+Historical sources and supporting documents/assets are preserved with full comparisons, byte counts and SHA-256. [Archive manifests](docs/ARCHIVE_FILES.md) distinguish original copies, privacy edits and exclusions.
+
+Design images use synthetic examples.
+
+No private full-source ZIP, personal conversations, operating memories or credentials are published.
+
+Existing legal notices are preserved; no new license is assigned.
+
+This software work has no manuscript requiring a paper PDF.
+
+
+## Synthetic examples
+
+Actual Qt screens using synthetic events and example values; no private chats or real account readings.
+
+![Synthetic Qt example](docs/images/observatory-29.png)
+
+![Synthetic Qt example](docs/images/history-29.png)
+
+![Synthetic Qt example](docs/images/widget-29.png)
+
+
+**37차 픽셀 모션 수리:** 날짜별 대상 133종과 도시 행사 형상 8종의 회전을 확인했습니다. [실제 확인 범위와 장면 준비 수리](docs/37차_3D초기화.md)를 함께 읽어 주세요.
--- before/README.md
+++ after/README.md
@@ -1,3 +1,11 @@
+## 49차 · 설정 감지와 화면·날씨 정리
+
+새 패스트 설정을 먼저 읽고 이전 기록으로 되돌아가지 않게 보완했습니다. 기록 목록·사용 한도 그림·작은 위젯·정수 잔량 표시를 정리하고, 날씨와 위치 조회 주기를 구분합니다.
+
+| 차수 | 자료 | 상세 | 직전 비교 |
+|---|---|---|---|
+| 49차 · 4.9.0 | [자료](history/49차/) | [LEVEL 1~5](history/49차/README.md) | [소스 비교](history/49차/comparison/code/README.md) |
+
 # Codex-Orbit
 
 [English](en/README.md)
--- before/VERSIONS.md
+++ after/VERSIONS.md
@@ -1,3 +1,7 @@
+# 4.9.0 · 49차
+
+[기능·동작·검증 범위](history/49차/README.md)
+
 # 버전과 차수
 
 ## 3.4.0·34차
--- before/docs/49차_기능과디자인_마감.md
+++ after/docs/49차_기능과디자인_마감.md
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
--- before/docs/REVISION_INDEX.md
+++ after/docs/REVISION_INDEX.md
@@ -51,3 +51,8 @@
 | 차수 | 자료 | 설명 | 비교 |
 |---|---|---|---|
 | [47차](../history/47차/) | [소스](../history/47차/source/) | [상세](../history/47차/docs/차수설명.md) | [비교](../history/47차/docs/차수비교.md) |
+
+
+| 차수 | 자료 | 상세 | 직전 비교 |
+|---|---|---|---|
+| 49차 · 4.9.0 | [자료](../history/49차/) | [상세](../history/49차/README.md) | [비교](../history/49차/comparison/code/README.md) |
--- before/docs/Usage.en.md
+++ after/docs/Usage.en.md
@@ -1,302 +1,59 @@
-<!-- language-choice:start -->
-🔵 **한국어** · [English overview](../en/README.md)
-<!-- language-choice:end -->
-
-<a name="-codex-orbit-320--user-guide"></a>
-<a id="codex-orbit-340--user-guide"></a>
-# Codex Orbit 3.5.0 · User guide
-
-<!-- user-levels:start -->
-<details>
-<summary>읽기 수준 선택</summary>
-
-| 레벨 | 읽는 목적 |
-| --- | --- |
-| [LEVEL 1 - Beginner](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) | 목적과 입력·출력을 쉬운 말로 이해하기 |
-| [LEVEL 2 - Explorer](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) | 주요 기능과 전체 처리 흐름 살펴보기 |
-| [LEVEL 3 - Practitioner](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) | 설정·실행 순서와 결과 확인하기 |
-| [LEVEL 4 - Advanced](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) | 구현 선택과 조건·한계 비교하기 |
-| [LEVEL 5 - Expert](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md) | 세부 근거와 재현 조건 검토하기 |
-
-</details>
-<!-- user-levels:end -->
-
-## Revision 35 · Colors and ambient light
-
-Choose System, Light or Dark in **Appearance**, then open **Customize colors** beside it.
-
-Select one of six palettes, enter the accent and dark/light background hex values, or use the color picker.
-
-Ambient light ranges from 0 to 100; **0 turns it off**.
-
-The preview theme affects the preview only.
-
-**Apply** saves the selection, while **Cancel** keeps your previous settings.
-
-Restore defaults also requires Apply.
-
-Invalid colors show an explanation and disable Apply.
-
-A save failure restores the previous settings and colors.
-
-Your original color values are retained while readable foreground colors are adjusted.
-
-Daily fruit, flowers, holidays, city events and pixel 3D rotation remain available.
-
-Usage values, automatic/manual location and model, reasoning and task-resume notifications keep their existing meaning.
-
-Ambient lighting adds no full-window blur or separate animation timer.
-
-**3.5.0은 정식 배포 본**입니다.
-
-EXE·Setup 생성과 기본 실행의 최소 확인, 합성 화면 세 조합 완료와 네 번째 자동 검사 미완료, 설정 검사 시간 초과를 [검사 범위와 배포 상태](35차_최소검사.md)에서 구분합니다.
-
-사용자는 150% 배율의 실사용이 정상이라고 직접 확인했습니다.
-
-이는 자동 검사 전체 통과와 구분합니다.
-
-
-## Revision 34 · Pixel 3D sculptures
-
-The daily fruit, flower, calendar and announced city-event subjects are preserved in pixel rendering of actual 3D meshes.
-
-The sculpture rotates through a full turn around its vertical axis.
-
-Labels, weather and account usage remain sharp.
-
-Location controls use Automatic and Manual; the widget shows the place name without repeated source warnings.
-
-Percentage summaries round to one decimal place while original values remain available in tooltips.
-
-Revision 33 remains an unfinished historical working revision; its separate build and publication were not completed.
-
-Revision 34 continues these location and weather features with the new pixel sculpture work.
-
-## Revision 33 · Automatic location and precipitation
-
-Automatic network estimation is the default.
-
-The location dialog explicitly separates Automatic and Manual.
-
-Searching or cancelling does not save a manual selection.
-
-Switching to Automatic clears the manual override and requests a new estimate.
-
-Choosing only a country changes calendar events while keeping the weather location separate.
-
-IP location is neither GPS nor a verified building address.
-
-The humidity row shows precipitation in mm and the response’s actual backward-looking aggregation interval.
-
-Zero differs from unavailable (—); stale observations are marked as earlier information.
-
-Sunrise and sunset retain the provider’s local offset.
-
-Appearance, language and text size are grouped at the top.
-
-Choose System, Light or Dark; the choice is saved and System follows the operating system.
-
-Overview shows recorded activity.
-
-Display settings explains reduced motion, edge docking, sound and performance options.
-
-Privacy mode hides chat titles and task descriptions on screen; stored records are unchanged.
-
-The original daily calendar sculpture is the default desktop view.
-
-Model notifications keep its date-based title and artwork.
-
-The 3D observatory remains available as an explicit display-mode choice.
-
-Run the portable `CodexOrbit.exe` or install `CodexOrbit-Setup.exe` for the current Windows user.
-
-Do not run both against the same data directory.
-
-Click the transparent widget for history and account usage; drag to move and use the right/bottom edges to resize.
-
-## City festivals and announced schedules
-
-Open Festivals and sources in location settings to separate catalog items from announced schedules for the selected or estimated city.
-
-Items include verified series, editions and unclassified records; the total is not presented as a verified series count.
-
-City identity requires supported identifiers and matching country, not merely a name or nearby coordinates.
-
-A place without a validated city identifier may have unavailable event coverage.
-
-Only announced exact dates can activate one of eight 3D motifs: music, film, snow, lights, carnival, flowers, culture or balloon.
-
-Major fixed specials remain.
-
-These are category motifs, not individually handcrafted models for every festival.
-
-Dates, source and license remain accessible.
-
-Refresh schedules explicitly downloads validated country data and refreshes the same city/date when data changes; a failed update keeps previous verified data.
-
-The catalog is not a complete list of every city event worldwide and unannounced future dates are not invented.
-
-
-**Appearance**, language and text size are grouped at the top.
-
-Choose System, Light or Dark; the choice is saved and System follows the operating system.
-
-Overview shows recorded activity.
-
-Display settings explains reduced motion, edge docking, sound and performance options.
-
-Privacy mode hides chat titles and task descriptions on screen; stored records are unchanged.
-
-The original daily calendar sculpture is the default desktop view.
-
-Model notifications keep its date-based title and artwork.
-
-The 3D observatory remains available as an explicit display-mode choice.
-
-Run the portable `CodexOrbit.exe` or install `CodexOrbit-Setup.exe` for the current Windows user.
-
-Do not run both against the same data directory.
-
-Click the transparent widget for history and account usage; drag to move and use the right/bottom edges to resize.
-
-## Notifications
-
-Notifications show the chat title, previous model and reasoning effort, current model and reasoning effort, and a short explanation.
-
-Decorative emoji are removed from the displayed title without renaming the original chat. ☀️ Sol, ✨ Astra, 🌍 Terra and 🌙 Luna retain exact model IDs.
-
-Effort levels use distinct emoji.
-
-Unknown values and unpublished reasons are never invented.
-
-Each change is presented independently.
-
-Hover pauses dismissal; pin keeps a card open; bookmark saves it in history.
-
-Changes beyond the visible-card limit remain in history.
-
-Assignment and resumed work are distinguished from setting changes.
-
-## Live 3D observatory
-
-Three thick metallic rings rotate on independent axes with actual depth and lighting.
-
-Model cores use a sun, crystal, globe or crescent; an unknown model uses a neutral core.
-
-Observed workers appear as satellites.
-
-Click a satellite or list entry to open its history.
-
-Pinned chats take priority, with up to 24 satellites and all workers available in the list.
-
-Only explicit local records supply running, completed, waiting, error or aborted states.
-
-Selected settings and observed execution settings are shown separately.
-
-Previous and current values have equal emphasis; only changed fields are highlighted.
-
-The history slider replays saved events without changing Codex settings.
-
-Since-last-visit summaries and bookmarks help find changes.
-
-Direct chat navigation is not claimed; copying a chat ID is available instead.
-
-## Display controls
-
-Choose English or Korean, observatory or calendar mode, rotation speed, pause, reduced motion, and Eco/Balanced/High quality.
-
-Text scale is independent of widget size.
-
-Use the left navigation to view the observatory, activity or usage separately, including in smaller windows.
-
-Edge docking folds the widget into a handle near a screen edge and expands it on hover.
-
-Monitor changes correct off-screen positions.
-
-High-quality source frames are 3840×2160 and are delivered at the required display size.
-
-A fixed 240 fps is not promised or newly targeted.
-
-Pausing motion keeps monitoring, notifications and the clock active.
-
-Privacy mode immediately masks titles and work descriptions in existing notifications and the open detail view, while preserving stored originals.
-
-Optional short notification sounds are off by default.
-
-## Usage, temperature and time
-
-Remaining usage is the actual account-limit percentage provided through the signed-in Codex installation, **not an exact remaining-token count**.
-
-Numbers, bars and the 3D container distinguish unavailable data from 0%.
-
-Stale data retain an explicit status.
-
-Click the location label to search and explicitly select a city, address/place, or country.
-
-A selected city/place supplies coordinates for temperature, weather, humidity, sunrise and sunset.
-
-Country-only selection changes the calendar country while keeping the weather location explicit.
-
-Automatic IP location is an estimate; VPNs and routing can select another city.
-
-Windows Location Services are not required.
-
-Detailed addresses are shown only when returned by the search provider.
-
-The app does not claim automatic building-level accuracy.
-
-Failed or outdated responses retain an explicit status.
-
-Calendar mode retains 888 monthly themes for 2026–2099 and procedural daily subjects.
-
-See the monthly-theme Markdown and CSV.
-
-The desktop calendar displays one subject without rings or side decorations.
-
-Supported country holidays and observances override ordinary daily artwork.
-
-Data cover 250 countries/territories for 2026–2099, with source limitations preserved; future legislation and every local festival are not guaranteed.
-
-Verified city time offsets apply to the matching calendar country; otherwise the Korean-date basis is explicit.
-
-This does not mean that every date has a separately hand-built model file.
-
-## MD, diagnostics and updates
-
-`기본_지침.md` is a shareable starter.
-
-Remove personal conversations, contact information and secrets before sharing your own Markdown.
-
-To apply instructions in Codex, use a supported instruction file in the intended project; this widget does not force instructions into all chats or expose private reasoning.
-
-Save diagnostic file writes only whitelisted, non-sensitive diagnostics locally.
-
-It excludes conversation/event originals, credentials and personal paths, and never sends the archive automatically.
-
-Check for update uses only official `PUVKID/Codex-Orbit` HTTPS releases.
-
-Downloads are SHA-256 verified before the user installs and restarts.
-
-A failed restart check restores the previous executable.
-
-Personal settings and Markdown are preserved.
-
-Source runs do not install themselves as a distributed EXE.
-
-## Requirements and limits
-
-Windows 10/11 x64 with an OpenGL 3.3 graphics driver.
-
-Monitoring uses locally available Codex records and settings, not server identity proof or private reasoning.
-
-Unrecorded reasons, previous values and activity states remain unknown.
-
-Monitor interruption/recovery notifications are emitted only when the state changes.
-
-Personal data stay in the user's AppData/CodexOrbit folder; uninstall does not silently erase them.
-
-Bundled license notices cover redistribution.
-
-Place and address results: © OpenStreetMap contributors. [Copyright and ODbL](https://www.openstreetmap.org/copyright).
-
-Explicit search queries are sent to the public search service; coverage and building-level accuracy are not guaranteed.
+# Codex Orbit 4.9.0 · User guide
+
+This guide describes **4.9.0**. Run the standalone EXE, or use the setup EXE for a per-user installation with a desktop shortcut. Application features and the ongoing daily-art production are separate: unprepared future dates and missing artwork-name translations are not presented as completed artwork.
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
+The 4.9.0 source app’s Drive channel provides image/artwork data only, organized by **year / month / day**. Manifest revision **10** lists **103 monthly packages**. Public download, native-pixel rendering and offline-cache checks cover **578 dated models and English names**. These checks were made in source runtime; the packaged executable is checked separately for anonymous downloads; an installed background refresh is tracked separately. Hash checks validate downloaded content, and the cache supports already validated content offline. Missing or unverified assets remain unavailable rather than being counted as prepared.
+
+Emoji use bundled **Unicode 17 / Twemoji 17.0.3** coverage: **5,225 sequences / 3,953 PNGs**, with vector UI controls and bundled text-font fallbacks. No OS emoji-font installation is required. Daily pixel artwork and emoji/UI icons are separate assets.
+
+## Privacy, Markdown and updates
+
+**Privacy mode** masks chat titles and task descriptions on screen, including open details and notifications. Saved originals remain unchanged. Keep private conversations, account details, live readings and personal paths out of shared screenshots or documents.
+

```
