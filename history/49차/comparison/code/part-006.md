# Full comparison

[Index](README.md) · [Previous](part-005.md) · [Next](part-007.md)

```diff
@@ -0,0 +1,58 @@
+# Revision 49 · Codex Orbit 4.9.0
+
+This revision addresses issues observed after the 48th candidate: delayed fast-setting detection, crowded history, missing date artwork in the limits view, an oversized widget and confusing weather freshness. The previous candidate remains preserved; it is not relabeled as a successful release.
+
+| Area | Behavior in 4.9.0 |
+|---|---|
+| Settings detection | A bounded recent-record read runs independently of the large baseline scan; timestamps and duplicate checks prevent old records from replacing a newer selection. |
+| Fast setting | Dedicated vector lightning, speedometer and unknown-state symbols accompany the previous/current values. |
+| History | Compact chat titles and change types lead to a separate detail card; navigation, list and detail regions are distinct. |
+| Usage limits | The date artwork uses the shared motion-rendering service; hidden views stop refreshing. |
+| Widget | Tighter spacing retains bold text and removes the unexplained status dot. |
+| Remaining allowance | The displayed percent is rounded to an integer; the progress bar retains the original ratio. |
+| Weather | A valid recent observation is distinguished from an expired result, with its last-check time. |
+| Timing | State checks run every second; weather requests use 15 seconds and location requests 120 seconds, with HTTP 429 backoff. |
+| Packaged HTTPS | Required certificate-policy data is bundled, retaining TLS verification; the producer recorded an actual EXE Drive download. |
+
+<a id="reading-level-1"></a>
+## LEVEL 1 - Beginner
+
+Click the widget to open the change history. Choose a chat to compare its previous and current settings. Lightning means fast responses are selected; it is not a measurement of actual response latency. Read the remaining allowance as a whole-number percent and bar. A weather failure does not turn an old observation into a new one.
+
+<a id="reading-level-2"></a>
+## LEVEL 2 - Explorer
+
+The application observes records written by local Codex. Selected settings, observed execution and resumed work are different events. Missing previous settings are not guessed. Only explanations present in readable records are displayed; private reasoning is not reconstructed. Check the observation time separately from the application's request time, and distinguish retained recent weather from expired weather.
+
+<a id="reading-level-3"></a>
+## LEVEL 3 - Practitioner
+
+Use the installer for the current Windows user and a desktop shortcut. Updating preserves existing settings/history. A new local setting record can be detected without sending a chat message, while the baseline scan continues independently. Reconnect to the network and read the last-check time before treating weather as current. Rendering targets are 30, 60 and 120 FPS by selected mode; they are targets rather than measured guarantees.
+
+<a id="reading-level-4"></a>
+## LEVEL 4 - Advanced
+
+The recent-record reader processes a bounded amount separately from the baseline. It accepts complete LF records belonging to the file's chat, handles file replacement/truncation and suppresses duplicates. Timestamp comparison prevents a late old record from rolling back a newer selection. Vector setting symbols and bundled Unicode artwork serve different rendering paths. Date views share render workers; hidden views stop requests. State timers are separate from rate-limited weather/location requests.
+
+<a id="reading-level-5"></a>
+## LEVEL 5 - Expert
+
+Interpret synthetic record tests, packaged-module equality, runtime asset/frame checks, anonymous network download and installation observations as separate evidence. Packaging includes the runtime certificate-policy resource without disabling TLS validation. The producer reported the same executable hashes after installation; this is not proof of every UI combination, an actual 120 FPS rate or an already completed public GitHub upgrade. The date range runs from 2026-12-01 through 2099-12-31, but artwork for all dates/countries is not complete. An unavailable explanation or exact physical location cannot be inferred from a network result.
+
+## Publication sequence
+
+| Package | KST date | Scope |
+|---|---|---|
+| Fonts | December 12, 09:00 | Language fonts and notices |
+| Themes | December 13, 09:00 | Date and locale assets |
+| Application | December 14, 09:00 | Source, remaining assets and usage documents |
+| Data comparison | December 15, 09:00 | Full generated-text comparison and verification |
+
+These are packages within one revision, not four experiments. Some previously prepared baseline assets were missing from the active GitHub tree and are included. A verified draft is kept separate from a publicly published release. Final release publication requires all four base packages plus the 4.9.1 follow-up package and matching executable digests.
+
+[Source comparison](comparison/code/README.md) · [Generated-data comparison](https://github.com/PUVKID/Codex-Orbit/tree/review/orbit49-complete/history/49차/comparison/assets) · [File hashes](comparison/files.json) · [한국어](README.md)
+
+
+## Final follow-up release
+
+The completed 4.9.1 follow-up moves final public release to December 16, after its patch. The table above describes the 4.9.0 base packages. [4.9.1 details](https://github.com/PUVKID/Codex-Orbit/tree/review/orbit49-complete/history/49차/4.9.1)
--- before/history/49차/README.md
+++ after/history/49차/README.md
@@ -0,0 +1,60 @@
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
+
+
+## 게시·소스 구성
+
+| 게시 묶음 | 내용 | 예약(KST) |
+|---|---|---|
+| 글꼴 | 언어별 글꼴·고지와 필요한 표시 자산 | 12월 12일 09:00 |
+| 날짜·언어 자료 | 날짜별 주제 자료와 언어 자산 | 12월 13일 09:00 |
+| 앱·화면 | 49차 소스·나머지 실행 자산·사용 설명 | 12월 14일 09:00 |
+| 데이터 비교 | 생성 데이터의 전체 텍스트 비교·검증 | 12월 15일 09:00 |
+
+위 묶음은 한 차수의 게시 순서입니다. 네 번의 새 실험을 뜻하지 않습니다. 실행 소스에는 이전 차수에서 준비한 기반 자산도 포함합니다. 48차 후보는 기존 보류 상태로 보존하며 49차 설치에서 확인한 개선을 설명합니다.
+
+
+[소스·문서 전체 비교](comparison/code/README.md) · [파일별 크기·해시](comparison/files.json) · [데이터 전체 비교](https://github.com/PUVKID/Codex-Orbit/tree/review/orbit49-complete/history/49차/comparison/assets)
+
+
+## 후속 최종 배포
+
+4.9.1 후속 후보가 접수되어 최종 릴리스 공개는 12월 16일 패치 반영 뒤로 배정했습니다. 아래 표는 4.9.0 기반 자료의 게시 순서입니다. [4.9.1 상세](https://github.com/PUVKID/Codex-Orbit/tree/review/orbit49-complete/history/49차/4.9.1)
--- before/history/49차/assets/City-Festivals-NOTICE.txt
+++ after/history/49차/assets/City-Festivals-NOTICE.txt
@@ -0,0 +1,26 @@
+도시 축제·행사 자료의 출처와 이용 조건
+
+1. Wikidata 구조화 카탈로그
+출처: Wikidata, https://www.wikidata.org/
+라이선스: Creative Commons CC0 1.0 Universal
+https://creativecommons.org/publicdomain/zero/1.0/
+정책: https://www.wikidata.org/wiki/Wikidata:Licensing
+catalog/*.json.gz의 항목 이름·국가·장소 식별자·분류·관측월·시리즈 관계는 공개 구조화 데이터의 정규화본입니다. 위키백과 문서 본문이나 Wikimedia Commons 사진을 복제한 자료가 아닙니다. Wikidata 분류에 수록됐다는 사실은 주최자의 공식 일정 보증을 뜻하지 않습니다.
+
+2. 파리 시의 발표 행사·활동
+출처: Direction de la Communication - Ville de Paris, Que Faire à Paris ?
+https://opendata.paris.fr/explore/dataset/que-faire-a-paris-/
+라이선스: Open Data Commons Open Database License (ODbL) 1.0
+https://opendatacommons.org/licenses/odbl/1-0/
+파리 일정이 수록된 경우 odbl/FR.json은 이 데이터베이스에서 날짜·이름·도시·출처만 추린 정규화 데이터베이스이며 ODbL로 제공합니다. 재배포·변경·공개 사용에는 ODbL의 출처 표시와 해당 공유 조건이 적용됩니다. CC0 카탈로그와 합쳐 CC0로 다시 허가하지 않습니다. 생성 도구는 tools/generate_city_festivals.py이며 원천과 변환 정의는 함께 공개됩니다. 이미지·설명 HTML·연락처는 이 자료에 수록하지 않습니다.
+
+이번 오프라인 복구본에는 파리 일정 파일이 포함되지 않았습니다. 보유한 첫 페이지는 전체 일정이 아닙니다.
+
+3. 공식 주최자·도시 관광기관이 발표한 개최 날짜의 사실표
+announced/*.json 및 official-announcements.json은 해당 개최분의 날짜 사실·이름·도시 식별자·원문 출처 URL과 확인 시각만 담습니다. 주최자의 홈페이지 본문·사진·로고·연락처를 복제하거나 그 권리를 새로 허가하지 않습니다. factual-schedule은 이 단순 사실표를 구별하는 분류값이며, 모든 원천 페이지 전체에 CC0나 별도 이용 허가를 부여한다는 뜻이 아닙니다. 각 항목의 source_url에서 최신 공지와 변경·취소 여부를 확인할 수 있습니다.
+
+4. 범위와 정확도
+2026~2099년은 조회·기본 조형의 지원 범위입니다. 미발표된 미래 행사 날짜를 확정한 범위가 아닙니다. 축제 시리즈·연도별 개최분·명시된 개최일을 구별하며 관측월·창설일·매년 개최 정보를 특정 연도의 개최일로 만들지 않습니다. 파리 원천에 시각 오프셋 충돌이 있는 일정은 time_conflict 표식을 보존하고 날짜 단위로만 다룹니다. 반복 일정 첫날과 끝날 사이의 모든 날을 채우지 않습니다. 국가·도시 연결이 없는 항목은 미매핑으로 보존합니다. 집계와 자료 확인 시각은 index.json에 기록됩니다. 이 자료가 전세계 모든 도시의 모든 행사를 포함한다고 보장하지 않습니다.
+
+5. 갱신과 개인정보 경계
+앱은 생성자나 기본 검사에서 전세계 쿼리를 실행하지 않습니다. 사용자가 요청한 국가의 자료만 PUVKID/Codex-Orbit 저장소 main/assets/city-festivals의 HTTPS JSON으로 확인하며 크기·해시·스키마·국가·라이선스를 검증한 캐시를 사용합니다. 제품 소스나 실행 코드를 다운로드·실행하지 않습니다. 사용자 IP·상세 주소·이동 기록·인증값·응답 쿠키는 동봉 데이터에 포함하지 않습니다. 로컬 캐시·해시 검증은 서버 보증 신원 인증이 아닙니다.
--- before/history/49차/assets/GeoNames-LICENSE.txt
+++ after/history/49차/assets/GeoNames-LICENSE.txt
@@ -0,0 +1,20 @@
+전세계 지명 데이터 출처와 이용 허락
+
+지명 검색: Open-Meteo Geocoding API
+https://open-meteo.com/en/docs/geocoding-api
+
+원천 지명 데이터: GeoNames
+https://www.geonames.org/
+https://www.geonames.org/export/
+
+GeoNames 데이터는 Creative Commons Attribution 4.0 라이선스로 제공됩니다.
+https://creativecommons.org/licenses/by/4.0/
+https://creativecommons.org/licenses/by/4.0/legalcode
+라이선스 확인 원문: https://download.geonames.org/export/dump/readme.txt
+
+이 앱은 GeoNames 기반 Open-Meteo 검색 응답에서 선택 언어의 지명·행정구역·국가명을
+조합해 표시합니다. 번역이 없는 경우 제공처의 영어 또는 현지 지명을 유지합니다.
+동명 지역 혼동을 줄이기 위해 국가·좌표 근접성을 검사하며, 지명 정보의 정확성·최신성·
+완전성을 보장하지 않습니다. 검색 실패 시 실제 IP 추정 지역의 원문을 보존합니다.
+
+이 고지는 지명 데이터의 출처와 권리를 밝히며 앱 코드에 새 라이선스를 부여하지 않습니다.
--- before/history/49차/assets/OpenStreetMap-NOTICE.txt
+++ after/history/49차/assets/OpenStreetMap-NOTICE.txt
@@ -0,0 +1,10 @@
+주소·장소 검색 결과의 지명·주소 자료: © OpenStreetMap contributors
+검색 서비스: Photon / komoot
+
+OpenStreetMap 자료는 Open Database License(ODbL)로 제공됩니다.
+저작권·자료 이용 안내: https://www.openstreetmap.org/copyright
+ODbL 1.0 원문: https://opendatacommons.org/licenses/odbl/1-0/
+Photon: https://github.com/komoot/photon
+
+앱은 사용자가 명시적으로 검색할 때 질의를 전송합니다. 검색 결과의
+상세 주소와 위치 정확도는 원본 자료에 따라 다르며 보장되지 않습니다.
--- before/history/49차/assets/emoji17/LICENSE-GRAPHICS
+++ after/history/49차/assets/emoji17/LICENSE-GRAPHICS
@@ -0,0 +1,393 @@
+Attribution 4.0 International
+
+=======================================================================
+
+Creative Commons Corporation ("Creative Commons") is not a law firm and
+does not provide legal services or legal advice. Distribution of
+Creative Commons public licenses does not create a lawyer-client or
+other relationship. Creative Commons makes its licenses and related
+information available on an "as-is" basis. Creative Commons gives no
+warranties regarding its licenses, any material licensed under their
+terms and conditions, or any related information. Creative Commons
+disclaims all liability for damages resulting from their use to the
+fullest extent possible.
+
+Using Creative Commons Public Licenses
+
+Creative Commons public licenses provide a standard set of terms and
+conditions that creators and other rights holders may use to share
+original works of authorship and other material subject to copyright
+and certain other rights specified in the public license below. The
+following considerations are for informational purposes only, are not
+exhaustive, and do not form part of our licenses.
+
+     Considerations for licensors: Our public licenses are
+     intended for use by those authorized to give the public
+     permission to use material in ways otherwise restricted by
+     copyright and certain other rights. Our licenses are
+     irrevocable. Licensors should read and understand the terms
+     and conditions of the license they choose before applying it.
+     Licensors should also secure all rights necessary before
+     applying our licenses so that the public can reuse the
+     material as expected. Licensors should clearly mark any
+     material not subject to the license. This includes other CC-
+     licensed material, or material used under an exception or
+     limitation to copyright. More considerations for licensors:
+	wiki.creativecommons.org/Considerations_for_licensors
+
+     Considerations for the public: By using one of our public
+     licenses, a licensor grants the public permission to use the
+     licensed material under specified terms and conditions. If
+     the licensor's permission is not necessary for any reason--for
+     example, because of any applicable exception or limitation to
+     copyright--then that use is not regulated by the license. Our
+     licenses grant only permissions under copyright and certain
+     other rights that a licensor has authority to grant. Use of
+     the licensed material may still be restricted for other
+     reasons, including because others have copyright or other
+     rights in the material. A licensor may make special requests,
+     such as asking that all changes be marked or described.
+     Although not required by our licenses, you are encouraged to
+     respect those requests where reasonable. More_considerations
+     for the public: 
+	wiki.creativecommons.org/Considerations_for_licensees
+
+=======================================================================
+
+Creative Commons Attribution 4.0 International Public License
+
+By exercising the Licensed Rights (defined below), You accept and agree
+to be bound by the terms and conditions of this Creative Commons
+Attribution 4.0 International Public License ("Public License"). To the
+extent this Public License may be interpreted as a contract, You are
+granted the Licensed Rights in consideration of Your acceptance of
+these terms and conditions, and the Licensor grants You such rights in
+consideration of benefits the Licensor receives from making the
+Licensed Material available under these terms and conditions.
+
+
+Section 1 -- Definitions.
+
+  a. Adapted Material means material subject to Copyright and Similar
+     Rights that is derived from or based upon the Licensed Material
+     and in which the Licensed Material is translated, altered,
+     arranged, transformed, or otherwise modified in a manner requiring
+     permission under the Copyright and Similar Rights held by the
+     Licensor. For purposes of this Public License, where the Licensed
+     Material is a musical work, performance, or sound recording,
+     Adapted Material is always produced where the Licensed Material is
+     synched in timed relation with a moving image.
+
+  b. Adapter's License means the license You apply to Your Copyright
+     and Similar Rights in Your contributions to Adapted Material in
+     accordance with the terms and conditions of this Public License.
+
+  c. Copyright and Similar Rights means copyright and/or similar rights
+     closely related to copyright including, without limitation,
+     performance, broadcast, sound recording, and Sui Generis Database
+     Rights, without regard to how the rights are labeled or
+     categorized. For purposes of this Public License, the rights
+     specified in Section 2(b)(1)-(2) are not Copyright and Similar
+     Rights.
+
+  d. Effective Technological Measures means those measures that, in the
+     absence of proper authority, may not be circumvented under laws
+     fulfilling obligations under Article 11 of the WIPO Copyright
+     Treaty adopted on December 20, 1996, and/or similar international
+     agreements.
+
+  e. Exceptions and Limitations means fair use, fair dealing, and/or
+     any other exception or limitation to Copyright and Similar Rights
+     that applies to Your use of the Licensed Material.
+
+  f. Licensed Material means the artistic or literary work, database,
+     or other material to which the Licensor applied this Public
+     License.
+
+  g. Licensed Rights means the rights granted to You subject to the
+     terms and conditions of this Public License, which are limited to
+     all Copyright and Similar Rights that apply to Your use of the
+     Licensed Material and that the Licensor has authority to license.
+
+  h. Licensor means the individual(s) or entity(ies) granting rights
+     under this Public License.
+
+  i. Share means to provide material to the public by any means or
+     process that requires permission under the Licensed Rights, such
+     as reproduction, public display, public performance, distribution,
+     dissemination, communication, or importation, and to make material
+     available to the public including in ways that members of the
+     public may access the material from a place and at a time
+     individually chosen by them.
+
+  j. Sui Generis Database Rights means rights other than copyright
+     resulting from Directive 96/9/EC of the European Parliament and of
+     the Council of 11 March 1996 on the legal protection of databases,
+     as amended and/or succeeded, as well as other essentially
+     equivalent rights anywhere in the world.
+
+  k. You means the individual or entity exercising the Licensed Rights
+     under this Public License. Your has a corresponding meaning.
+
+
+Section 2 -- Scope.
+
+  a. License grant.
+
+       1. Subject to the terms and conditions of this Public License,
+          the Licensor hereby grants You a worldwide, royalty-free,
+          non-sublicensable, non-exclusive, irrevocable license to
+          exercise the Licensed Rights in the Licensed Material to:
+
+            a. reproduce and Share the Licensed Material, in whole or
+               in part; and
+
+            b. produce, reproduce, and Share Adapted Material.
+
+       2. Exceptions and Limitations. For the avoidance of doubt, where
+          Exceptions and Limitations apply to Your use, this Public
+          License does not apply, and You do not need to comply with
+          its terms and conditions.
+
+       3. Term. The term of this Public License is specified in Section
+          6(a).
+
+       4. Media and formats; technical modifications allowed. The
+          Licensor authorizes You to exercise the Licensed Rights in
+          all media and formats whether now known or hereafter created,
+          and to make technical modifications necessary to do so. The
+          Licensor waives and/or agrees not to assert any right or
+          authority to forbid You from making technical modifications
+          necessary to exercise the Licensed Rights, including
+          technical modifications necessary to circumvent Effective
+          Technological Measures. For purposes of this Public License,
+          simply making modifications authorized by this Section 2(a)
+          (4) never produces Adapted Material.
+
+       5. Downstream recipients.
+
+            a. Offer from the Licensor -- Licensed Material. Every
+               recipient of the Licensed Material automatically
+               receives an offer from the Licensor to exercise the
+               Licensed Rights under the terms and conditions of this
+               Public License.
+
+            b. No downstream restrictions. You may not offer or impose
+               any additional or different terms or conditions on, or
+               apply any Effective Technological Measures to, the
+               Licensed Material if doing so restricts exercise of the
+               Licensed Rights by any recipient of the Licensed
+               Material.
+
+       6. No endorsement. Nothing in this Public License constitutes or
+          may be construed as permission to assert or imply that You
+          are, or that Your use of the Licensed Material is, connected
+          with, or sponsored, endorsed, or granted official status by,
+          the Licensor or others designated to receive attribution as
+          provided in Section 3(a)(1)(A)(i).
+
+  b. Other rights.
+
+       1. Moral rights, such as the right of integrity, are not
+          licensed under this Public License, nor are publicity,
+          privacy, and/or other similar personality rights; however, to
+          the extent possible, the Licensor waives and/or agrees not to
+          assert any such rights held by the Licensor to the limited
+          extent necessary to allow You to exercise the Licensed
+          Rights, but not otherwise.
+
+       2. Patent and trademark rights are not licensed under this
+          Public License.
+
+       3. To the extent possible, the Licensor waives any right to
+          collect royalties from You for the exercise of the Licensed
+          Rights, whether directly or through a collecting society
+          under any voluntary or waivable statutory or compulsory
+          licensing scheme. In all other cases the Licensor expressly
+          reserves any right to collect such royalties.
+
+
+Section 3 -- License Conditions.
+
+Your exercise of the Licensed Rights is expressly made subject to the
+following conditions.
+
+  a. Attribution.
+
+       1. If You Share the Licensed Material (including in modified
+          form), You must:
+
+            a. retain the following if it is supplied by the Licensor
+               with the Licensed Material:
+
+                 i. identification of the creator(s) of the Licensed
+                    Material and any others designated to receive
+                    attribution, in any reasonable manner requested by
+                    the Licensor (including by pseudonym if
+                    designated);
+
+                ii. a copyright notice;
+
+               iii. a notice that refers to this Public License;
+
+                iv. a notice that refers to the disclaimer of
+                    warranties;
+
+                 v. a URI or hyperlink to the Licensed Material to the
+                    extent reasonably practicable;
+
+            b. indicate if You modified the Licensed Material and
+               retain an indication of any previous modifications; and
+
+            c. indicate the Licensed Material is licensed under this
+               Public License, and include the text of, or the URI or
+               hyperlink to, this Public License.
+
+       2. You may satisfy the conditions in Section 3(a)(1) in any
+          reasonable manner based on the medium, means, and context in
+          which You Share the Licensed Material. For example, it may be
+          reasonable to satisfy the conditions by providing a URI or
+          hyperlink to a resource that includes the required
+          information.
+
+       3. If requested by the Licensor, You must remove any of the
+          information required by Section 3(a)(1)(A) to the extent
+          reasonably practicable.
+
+       4. If You Share Adapted Material You produce, the Adapter's
+          License You apply must not prevent recipients of the Adapted
+          Material from complying with this Public License.
+
+
+Section 4 -- Sui Generis Database Rights.
+
+Where the Licensed Rights include Sui Generis Database Rights that
+apply to Your use of the Licensed Material:
+
+  a. for the avoidance of doubt, Section 2(a)(1) grants You the right
+     to extract, reuse, reproduce, and Share all or a substantial
+     portion of the contents of the database;
+
+  b. if You include all or a substantial portion of the database
+     contents in a database in which You have Sui Generis Database
+     Rights, then the database in which You have Sui Generis Database
+     Rights (but not its individual contents) is Adapted Material; and
+
+  c. You must comply with the conditions in Section 3(a) if You Share
+     all or a substantial portion of the contents of the database.
+
+For the avoidance of doubt, this Section 4 supplements and does not
+replace Your obligations under this Public License where the Licensed
+Rights include other Copyright and Similar Rights.
+
+
+Section 5 -- Disclaimer of Warranties and Limitation of Liability.
+
+  a. UNLESS OTHERWISE SEPARATELY UNDERTAKEN BY THE LICENSOR, TO THE
+     EXTENT POSSIBLE, THE LICENSOR OFFERS THE LICENSED MATERIAL AS-IS
+     AND AS-AVAILABLE, AND MAKES NO REPRESENTATIONS OR WARRANTIES OF
+     ANY KIND CONCERNING THE LICENSED MATERIAL, WHETHER EXPRESS,
+     IMPLIED, STATUTORY, OR OTHER. THIS INCLUDES, WITHOUT LIMITATION,
+     WARRANTIES OF TITLE, MERCHANTABILITY, FITNESS FOR A PARTICULAR
+     PURPOSE, NON-INFRINGEMENT, ABSENCE OF LATENT OR OTHER DEFECTS,
+     ACCURACY, OR THE PRESENCE OR ABSENCE OF ERRORS, WHETHER OR NOT
+     KNOWN OR DISCOVERABLE. WHERE DISCLAIMERS OF WARRANTIES ARE NOT
+     ALLOWED IN FULL OR IN PART, THIS DISCLAIMER MAY NOT APPLY TO YOU.
+
+  b. TO THE EXTENT POSSIBLE, IN NO EVENT WILL THE LICENSOR BE LIABLE
+     TO YOU ON ANY LEGAL THEORY (INCLUDING, WITHOUT LIMITATION,
+     NEGLIGENCE) OR OTHERWISE FOR ANY DIRECT, SPECIAL, INDIRECT,
+     INCIDENTAL, CONSEQUENTIAL, PUNITIVE, EXEMPLARY, OR OTHER LOSSES,
+     COSTS, EXPENSES, OR DAMAGES ARISING OUT OF THIS PUBLIC LICENSE OR
+     USE OF THE LICENSED MATERIAL, EVEN IF THE LICENSOR HAS BEEN
+     ADVISED OF THE POSSIBILITY OF SUCH LOSSES, COSTS, EXPENSES, OR
+     DAMAGES. WHERE A LIMITATION OF LIABILITY IS NOT ALLOWED IN FULL OR
+     IN PART, THIS LIMITATION MAY NOT APPLY TO YOU.
+
+  c. The disclaimer of warranties and limitation of liability provided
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
--- before/history/49차/assets/fonts/NOTICE.md
+++ after/history/49차/assets/fonts/NOTICE.md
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
--- before/history/49차/author-README.en.md
+++ after/history/49차/author-README.en.md
@@ -0,0 +1,22 @@
+# Codex Orbit · Revision 49 · 4.9.0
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
--- before/history/49차/author-README.md
+++ after/history/49차/author-README.md
@@ -0,0 +1,24 @@
+# Codex Orbit · 49차 · 4.9.0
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
--- before/history/49차/docs/49차_기능과디자인_마감.md
+++ after/history/49차/docs/49차_기능과디자인_마감.md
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
--- before/history/49차/docs/Usage.en.md
+++ after/history/49차/docs/Usage.en.md
@@ -0,0 +1,59 @@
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
+The optional basic Markdown starter is a starting point you choose to use. Review it for your project, remove private material, and explicitly place applicable instructions in that project’s supported `AGENTS.md`. The app does not automatically inject the starter into chats or expose protected instructions.
+
+**Save diagnostics ZIP** exports whitelisted diagnostics locally. It excludes conversation/event originals, credentials and personal paths and does not upload the archive automatically.
+
+**Check for updates** uses official `PUVKID/Codex-Orbit` GitHub HTTPS releases. The source update flow validates download size, SHA-256 and EXE format before offering installation and restart. It backs up the existing executable; on startup/restart failure it attempts to restore and start the previous one, preserving settings and Markdown. This verified source flow is **not evidence of a completed 4.9.0 release or actual upgrade**. A source run does not install itself as a distributed EXE.
+
+## Sources and requirements
+
+Windows 10/11 x64 and an OpenGL 3.3-capable graphics driver are required. App data are stored in the per-user data folder; uninstall does not silently erase saved personal data.
+
+Weather: Open-Meteo. City-name data: Open-Meteo / GeoNames. Address/place search: Photon / OpenStreetMap, © OpenStreetMap contributors. Provider coverage and accuracy are limited; attribution and licenses remain available in the app and bundled notices. See [OpenStreetMap notice](../assets/OpenStreetMap-NOTICE.txt), [GeoNames license information](../assets/GeoNames-LICENSE.txt), [city-event sources](../assets/City-Festivals-NOTICE.txt), [emoji graphics license](../assets/emoji17/LICENSE-GRAPHICS) and [bundled font notices](../assets/fonts/NOTICE.md). Keep these notices with redistributed assets.
--- before/history/49차/docs/사용법.md
+++ after/history/49차/docs/사용법.md
@@ -0,0 +1,88 @@
+# Codex Orbit 4.9.0 사용법
+
+이 안내는 **4.9.0** 기준입니다. 단일 실행 파일은 설치 없이 실행하고, 설치 프로그램은 현재 사용자 계정에 설치하며 바탕화면 바로가기를 만듭니다. 날짜별 추가 그림은 프로그램 업데이트와 별개로 갱신됩니다. 아직 제작되지 않은 미래 날짜와 그림 이름 번역은 완성된 것으로 표시하지 않습니다.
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
--- before/src/activity.py
+++ after/src/activity.py
@@ -176,10 +176,10 @@
             return
         message = safe_public_text(arguments.get('message'))
         reason = safe_public_text(commentary)
-        summary = message
+        summary = message or reason
         calls[parent + '|' + call_id] = {'operation': name, 'target': target, 'task_name': task,
             'reason': reason, 'task_summary': re.sub(r'\s+', ' ', summary)[:600],
-            'task_source': ('읽을 수 있는 공개 호출 message' if message else
+            'task_source': ('읽을 수 있는 공개 호출 message' if message else '호출 직전 공개 안내문' if reason else
                             '비공개 저장' if isinstance(arguments.get('message'), str) and
                             arguments['message'].startswith('gAAAA') else '확인 불가'),
             'requested': {'model': _text(arguments.get('model')),
--- before/src/app.py
+++ after/src/app.py
@@ -1,3047 +1,3261 @@
-"""Codex Orbit: 독립 회전 위젯과 로컬 변경 기록·사용 한도."""
-import argparse
-import hashlib
-import math
-import json
-import os
-from pathlib import Path
-import sys
-import time
-import threading
-from datetime import datetime, timezone, timedelta
-import re
-from collections import deque
-from shiboken6 import isValid
-
-from i18n import translate as t, get_language, set_language, remember_translations, retranslate_widgets
-from notice_format import (friendly_effort, previous_field, short_reason, public_text,
-                           public_reason_original, notice_model_label, notice_previous_model,
-                           notice_reason, notice_reason_original, notice_reason_caption)
-from PySide6.QtCore import QEvent, QObject, QLockFile, Qt, QSize, QPoint, QRectF, QThread, QTimer, Signal, Slot, QPropertyAnimation, QParallelAnimationGroup, QEasingCurve
-from PySide6.QtGui import QIcon, QPainter, QPixmap, QColor, QImage, QPen, QPainterPath
-from PySide6.QtWidgets import (QApplication, QDialog,
-                             QFrame, QGridLayout, QHBoxLayout, QLabel, QComboBox,
-                             QListWidget, QListWidgetItem, QMenu, QMessageBox,
-                             QPlainTextEdit, QPushButton, QSplitter, QTabWidget,
-                             QProgressBar, QScrollArea, QSizePolicy, QSlider, QLayout, QVBoxLayout, QWidget, QLineEdit)
-
-from core import clamp_position, read_jsonl_tail, read_text_strict, title_catalog, resolve_title

```
