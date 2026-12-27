<!-- ky-reader:start -->
<p><a href="../../README.md">프로젝트</a> &nbsp;·&nbsp; <a href="README.md">한국어</a> &nbsp;·&nbsp; <a href="../../en/docs/round40.md">English · 40</a> &nbsp;·&nbsp; <a href="../../en/README.md">English overview</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Codex-Orbit&amp;view=doc&amp;file=history%2F40%EC%B0%A8%2FREADME.md">웹에서 보기 ↗</a></p>
<p><a href="#user-content-reading-level-1">레벨 1 · 입문</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-2">레벨 2 · 초급</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-3">레벨 3 · 중급</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-4">레벨 4 · 고급</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-5">레벨 5 · 전문가</a></p>
<!-- ky-reader:end -->

# 40차 · 이모지와 알림 가독성

[차수 목록](../../README.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Codex-Orbit&view=doc&file=history%2F40%EC%B0%A8%2FREADME.md)

**읽기 수준** · [1 입문](#user-content-reading-level-1) · [2 초급](#user-content-reading-level-2) · [3 중급](#user-content-reading-level-3) · [4 고급](#user-content-reading-level-4) · [5 전문가](#user-content-reading-level-5)

**3.10.0**은 종류별 이모지와 모델·추론 강도의 이모지를 다시 표시합니다. 이전·현재 값을 나란히 비교하고, 변경 이유를 별도 영역에서 읽습니다.

[전체 비교](직전차수.diff) · [웹 비교](비교.md) · [사용 방법](../../docs/40차_이모지와알림.md)

| 읽기 수준 | 설명의 초점 |
| :--- | :--- |
| **[LEVEL 1 · Beginner](#user-content-reading-level-1)** | 목적과 동작부터 |
| **[LEVEL 2 · Explorer](#user-content-reading-level-2)** | 구성과 연결 원리 |
| **[LEVEL 3 · Practitioner](#user-content-reading-level-3)** | 준비·실행·결과 확인 |
| **[LEVEL 4 · Advanced](#user-content-reading-level-4)** | 구현·설계·실패 처리 |
| **[LEVEL 5 · Expert](#user-content-reading-level-5)** | 근거·프로토콜·한계 검토 |

<details open>
<summary><strong>레벨 1 · 입문 — 목적과 동작부터</strong></summary>

<div id="reading-level-1"></div>

<a id="level-1---beginner"></a>

## 레벨 1 · 입문

[다음 수록 안내 · 41](../41%EC%B0%A8/README.md#user-content-reading-level-1)

[English · 같은 수준](../../en/docs/round40.md#user-content-reading-level-1)

### 기능과 표시

| 항목 | 동작·의미 |
| :---: | :--- |
| **읽는 순서** | 채팅 제목을 보고 이전·현재 모델과 추론 강도를 같은 줄에서 비교합니다. |
| **이모지** | 🔄는 실행 기록의 변경, ⚙️는 선택 설정, 📋는 작업 배정, ▶️는 작업 재개입니다. |
| **이유** | 별도 상자에서 짧은 설명을 읽습니다. 설명 더 보기로 전체 공개 원문을 엽니다. |
| **버튼** | 기록 열기로 해당 기록을 열며 고정·보관·닫기도 계속 사용할 수 있습니다. |

### 설정과 보존

| 조건 | 처리 |
| :---: | :--- |
| **이전 기록 없음** | 이전 값을 추측하지 않고 기록 부재를 표시합니다. |
| **테마·언어** | 한영·라이트/다크·사용자 색상·글자 배율을 유지합니다. |
| **공개 이유** | 기록된 설명만 표시하며 비공개 추론이나 원인을 만들지 않습니다. |
| **기존 기능** | 날짜별 과일·꽃 픽셀 모션, 감시·날씨·한도 기능은 유지합니다. |

### 확인과 한계

| 근거 | 범위·주의 |
| :---: | :--- |
| **화면** | 실제 Qt 알림을 합성 이벤트로 촬영해 전후 값과 이유 영역을 확인합니다. |
| **독립 확인** | 앱에 사용된 이모지와 작은 화면·명시적 버튼 동작을 별도로 확인합니다. |
| **기존 근거** | 변경하지 않은 기능은 기존 유효한 검사 결과를 재사용합니다. |
| **지원 한계** | 운영체제에 없는 미래 이모지나 모든 환경의 무결함을 보장하지 않습니다. |
| **모델 정보** | 로컬 관측이며 서버 모델 신원·비공개 추론의 증명이 아닙니다. |

[같은 수준 프로젝트](../../docs/읽기안내/레벨1.md) · [직전39차 같은 수준](../39차/README.md#user-content-reading-level-1)

</details>

<details>
<summary><strong>레벨 2 · 초급 — 구성과 연결 원리</strong></summary>

<div id="reading-level-2"></div>

<a id="level-2---explorer"></a>

## 레벨 2 · 초급

[다음 수록 안내 · 41](../41%EC%B0%A8/README.md#user-content-reading-level-2)

[English · 같은 수준](../../en/docs/round40.md#user-content-reading-level-2)

### 기능과 표시

| 항목 | 동작·의미 |
| :---: | :--- |
| **입력** | 이벤트 종류와 before·after의 모델·추론 강도, 공개 설명을 사용합니다. |
| **처리** | 종류별 아이콘을 실제로 표시하고 모델·추론 값에서 이모지를 제거하지 않습니다. |
| **출력** | 전후 값을 같은 행에 표시하고 바뀐 현재 값만 강조합니다. |
| **원문** | 짧은 이유와 별개로 전체 공개 원문과 정확한 모델 ID·강도 원값을 유지합니다. |

### 설정과 보존

| 조건 | 처리 |
| :---: | :--- |
| **이전 기록 없음** | 이전 값을 추측하지 않고 기록 부재를 표시합니다. |
| **테마·언어** | 한영·라이트/다크·사용자 색상·글자 배율을 유지합니다. |
| **공개 이유** | 기록된 설명만 표시하며 비공개 추론이나 원인을 만들지 않습니다. |
| **기존 기능** | 날짜별 과일·꽃 픽셀 모션, 감시·날씨·한도 기능은 유지합니다. |

### 확인과 한계

| 근거 | 범위·주의 |
| :---: | :--- |
| **화면** | 실제 Qt 알림을 합성 이벤트로 촬영해 전후 값과 이유 영역을 확인합니다. |
| **독립 확인** | 앱에 사용된 이모지와 작은 화면·명시적 버튼 동작을 별도로 확인합니다. |
| **기존 근거** | 변경하지 않은 기능은 기존 유효한 검사 결과를 재사용합니다. |
| **지원 한계** | 운영체제에 없는 미래 이모지나 모든 환경의 무결함을 보장하지 않습니다. |
| **모델 정보** | 로컬 관측이며 서버 모델 신원·비공개 추론의 증명이 아닙니다. |

[같은 수준 프로젝트](../../docs/읽기안내/레벨2.md) · [직전39차 같은 수준](../39차/README.md#user-content-reading-level-2)

</details>

<details>
<summary><strong>레벨 3 · 중급 — 준비·실행·결과 확인</strong></summary>

<div id="reading-level-3"></div>

<a id="level-3---practitioner"></a>

## 레벨 3 · 중급

[다음 수록 안내 · 41](../41%EC%B0%A8/README.md#user-content-reading-level-3)

[English · 같은 수준](../../en/docs/round40.md#user-content-reading-level-3)

### 기능과 표시

| 항목 | 동작·의미 |
| :---: | :--- |
| **사용 순서** | 제목 → 변경 종류 → 이전·현재 값 → 이유 → 기록 열기 순서입니다. |
| **전체 설명** | 설명 더 보기에서 원문을 열고 접을 수 있습니다. |
| **조작** | 고정은 자동 닫기를 멈추고 보관은 해당 기록을 저장합니다. 기록 열기는 해당 ID의 상세를 엽니다. |
| **화면** | 한영·라이트/다크와 확대 표시를 유지하며 작은 화면에서는 여백을 줄입니다. |

### 설정과 보존

| 조건 | 처리 |
| :---: | :--- |
| **이전 기록 없음** | 이전 값을 추측하지 않고 기록 부재를 표시합니다. |
| **테마·언어** | 한영·라이트/다크·사용자 색상·글자 배율을 유지합니다. |
| **공개 이유** | 기록된 설명만 표시하며 비공개 추론이나 원인을 만들지 않습니다. |
| **기존 기능** | 날짜별 과일·꽃 픽셀 모션, 감시·날씨·한도 기능은 유지합니다. |

### 확인과 한계

| 근거 | 범위·주의 |
| :---: | :--- |
| **화면** | 실제 Qt 알림을 합성 이벤트로 촬영해 전후 값과 이유 영역을 확인합니다. |
| **독립 확인** | 앱에 사용된 이모지와 작은 화면·명시적 버튼 동작을 별도로 확인합니다. |
| **기존 근거** | 변경하지 않은 기능은 기존 유효한 검사 결과를 재사용합니다. |
| **지원 한계** | 운영체제에 없는 미래 이모지나 모든 환경의 무결함을 보장하지 않습니다. |
| **모델 정보** | 로컬 관측이며 서버 모델 신원·비공개 추론의 증명이 아닙니다. |

[같은 수준 프로젝트](../../docs/읽기안내/레벨3.md) · [직전39차 같은 수준](../39차/README.md#user-content-reading-level-3)

</details>

<details>
<summary><strong>레벨 4 · 고급 — 구현·설계·실패 처리</strong></summary>

<div id="reading-level-4"></div>

<a id="level-4---advanced"></a>

## 레벨 4 · 고급

[다음 수록 안내 · 41](../41%EC%B0%A8/README.md#user-content-reading-level-4)

[English · 같은 수준](../../en/docs/round40.md#user-content-reading-level-4)

### 기능과 표시

| 항목 | 동작·의미 |
| :---: | :--- |
| **원인** | 종류별 icon을 계산한 뒤 category를 ✅로 고정하고 값에 notice_plain을 적용하던 표시 코드를 수정했습니다. |
| **글꼴** | 기본 나눔고딕700과 Windows Segoe UI Emoji·Symbol fallback, Qt applicationEmojiFontFamilies를 유지합니다. |
| **구조** | reason_panel 안에 제목·짧은 설명·전체 원문 버튼을 배치하고 footer에 명시적 기록 열기 버튼을 둡니다. |
| **색상** | style_notice의 모든 글자색 강제 덮어쓰기를 제거해 이전 값·현재 값·설명 제목의 시각적 위계를 유지합니다. |

### 설정과 보존

| 조건 | 처리 |
| :---: | :--- |
| **이전 기록 없음** | 이전 값을 추측하지 않고 기록 부재를 표시합니다. |
| **테마·언어** | 한영·라이트/다크·사용자 색상·글자 배율을 유지합니다. |
| **공개 이유** | 기록된 설명만 표시하며 비공개 추론이나 원인을 만들지 않습니다. |
| **기존 기능** | 날짜별 과일·꽃 픽셀 모션, 감시·날씨·한도 기능은 유지합니다. |

### 확인과 한계

| 근거 | 범위·주의 |
| :---: | :--- |
| **화면** | 실제 Qt 알림을 합성 이벤트로 촬영해 전후 값과 이유 영역을 확인합니다. |
| **독립 확인** | 앱에 사용된 이모지와 작은 화면·명시적 버튼 동작을 별도로 확인합니다. |
| **기존 근거** | 변경하지 않은 기능은 기존 유효한 검사 결과를 재사용합니다. |
| **지원 한계** | 운영체제에 없는 미래 이모지나 모든 환경의 무결함을 보장하지 않습니다. |
| **모델 정보** | 로컬 관측이며 서버 모델 신원·비공개 추론의 증명이 아닙니다. |

[같은 수준 프로젝트](../../docs/읽기안내/레벨4.md) · [직전39차 같은 수준](../39차/README.md#user-content-reading-level-4)

</details>

<details>
<summary><strong>레벨 5 · 전문가 — 근거·프로토콜·한계 검토</strong></summary>

<div id="reading-level-5"></div>

<a id="level-5---expert"></a>

## 레벨 5 · 전문가

[다음 수록 안내 · 41](../41%EC%B0%A8/README.md#user-content-reading-level-5)

[English · 같은 수준](../../en/docs/round40.md#user-content-reading-level-5)

### 기능과 표시

| 항목 | 동작·의미 |
| :---: | :--- |
| **분기** | activity assigned=📋, 그 밖의 activity=▶️, settings=⚙️, 관측 변경=🔄이며 재생은 🔁 접두 표시입니다. |
| **값 보존** | notice_previous_model, notice_model_label, previous_field, friendly_effort의 결과를 QLabel에 그대로 표시합니다. |
| **동작 연결** | 기록 열기 버튼은 event_id로 open_details를 호출한 뒤 dismiss합니다. 설명 전체는 기존 QDialog를 사용합니다. |
| **빌드** | 변경 없는 의존성 분석을 재사용하되 최종 소스는 새로 컴파일하고 패키지 코드와 소스의 일치를 확인합니다. |

### 설정과 보존

| 조건 | 처리 |
| :---: | :--- |
| **이전 기록 없음** | 이전 값을 추측하지 않고 기록 부재를 표시합니다. |
| **테마·언어** | 한영·라이트/다크·사용자 색상·글자 배율을 유지합니다. |
| **공개 이유** | 기록된 설명만 표시하며 비공개 추론이나 원인을 만들지 않습니다. |
| **기존 기능** | 날짜별 과일·꽃 픽셀 모션, 감시·날씨·한도 기능은 유지합니다. |

### 확인과 한계

| 근거 | 범위·주의 |
| :---: | :--- |
| **화면** | 실제 Qt 알림을 합성 이벤트로 촬영해 전후 값과 이유 영역을 확인합니다. |
| **독립 확인** | 앱에 사용된 이모지와 작은 화면·명시적 버튼 동작을 별도로 확인합니다. |
| **기존 근거** | 변경하지 않은 기능은 기존 유효한 검사 결과를 재사용합니다. |
| **지원 한계** | 운영체제에 없는 미래 이모지나 모든 환경의 무결함을 보장하지 않습니다. |
| **모델 정보** | 로컬 관측이며 서버 모델 신원·비공개 추론의 증명이 아닙니다. |

[같은 수준 프로젝트](../../docs/읽기안내/레벨5.md) · [직전39차 같은 수준](../39차/README.md#user-content-reading-level-5)

</details>
