# 49차 · Codex Orbit 4.9.0

[차수 목록](../../README.md) · [English](README.en.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Codex-Orbit&view=doc&file=history%2F49%EC%B0%A8%2FREADME.md)

**읽기 수준** · [1 입문](#user-content-reading-level-1) · [2 초급](#user-content-reading-level-2) · [3 중급](#user-content-reading-level-3) · [4 고급](#user-content-reading-level-4) · [5 전문가](#user-content-reading-level-5)

48차 설치 후 확인한 알림·위젯·날씨 문제를 고치는 후속 차수입니다. 전체 미래 그림 제작과 기능 설치 검증을 구분합니다.

| 영역 | 확인한 문제 | 변경 |
| --- | --- | --- |
| 설정 감지 | 과거 기록을 읽는 동안 새 패스트 설정이 대기 | 별도 제한된 최신 설정 읽기, 중복 방지, 이전 기록으로 최신 값이 덮이지 않도록 시각 비교 |
| 패스트 모드 | 상태 글자에 전용 그림이 없음 | 켜짐 번개·꺼짐 속도계·미확인 그림, 이전·현재 상태 함께 표시 |
| 내부 화면 | 긴 작업 설명이 목록을 차지하고 화면 구획이 불명확 | 목록은 채팅 제목과 변경 종류로 축약, 상세 설명은 선택 카드, 탐색·목록·상세 영역 구분 |
| 사용 한도 | 오늘의 날짜 그림 누락 | 공유 모션 서비스를 사용하는 날짜별 그림 복원, 숨긴 화면은 갱신 중지 |
| 위젯 | 정보판이 크고 의미를 알 수 없는 상태 점 표시 | 굵은 글자는 유지하며 간격 축소, 점 제거, 실제 상태는 앱 안에 표시 |
| 잔량 | 불필요한 소수 퍼센트 | 표시 숫자는 정수로 반올림, 막대는 실제 원비율 유지 |
| 날씨 | 한 번의 연결 실패도 즉시 이전 정보로 표시 | 최근 유효값과 만료값 구분, 만료 시 마지막 확인 시각 안내 |
| 갱신 | 제공 한도와 화면 점검 주기 혼동 | 1초 상태 점검, 날씨 15초·위치 120초 서버 조회, HTTP 429 대기 처리 |
| 배포 HTTPS | Python 런타임의 필수 인증서 파일이 EXE에 빠짐 | 런타임 인증서 검증 정책 파일을 함께 배포하고 실제 EXE에서 Drive 다운로드 확인 |

<a id="reading-level-1"></a>
<a id="level-1---beginner"></a>

## 레벨 1 · 입문

[47차 소스 보관본](../47차/docs/차수설명.md#user-content-reading-level-1) · [4.9.1](4.9.1/README.md#user-content-reading-level-1) · [English · same level](README.en.md#user-content-reading-level-1)

위젯을 눌러 변경 기록을 엽니다. 목록에서 채팅을 선택하면 이전 설정과 현재 설정을 함께 봅니다. 번개 그림은 빠른 응답 설정이 켜졌다는 뜻입니다. 남은 사용 한도는 정수 퍼센트와 막대로 표시합니다. 위치를 직접 고르거나 자동으로 받을 수 있습니다.

<a id="reading-level-2"></a>
<a id="level-2---explorer"></a>

## 레벨 2 · 초급

[47차 소스 보관본](../47차/docs/차수설명.md#user-content-reading-level-2) · [4.9.1](4.9.1/README.md#user-content-reading-level-2) · [English · same level](README.en.md#user-content-reading-level-2)

이 앱은 로컬 Codex가 남긴 기록을 관측합니다. 선택 설정과 실제 실행 관측, 작업 재개를 구분합니다. 이전 설정이 없으면 임의로 추정하지 않습니다. 이유나 작업 설명은 공개된 기록만 표시하며 비공개 생각을 만들어내지 않습니다. 날씨 서버의 관측 시각과 앱의 조회 시각도 서로 다릅니다.

<a id="reading-level-3"></a>
<a id="level-3---practitioner"></a>

## 레벨 3 · 중급

[47차 소스 보관본](../47차/docs/차수설명.md#user-content-reading-level-3) · [4.9.1](4.9.1/README.md#user-content-reading-level-3) · [English · same level](README.en.md#user-content-reading-level-3)

설치형 EXE를 사용하면 현재 사용자에게 설치하고 바탕화면 바로가기를 만듭니다. 기존 설치본을 교체할 때 설정과 기록을 보존합니다. 바뀐 모델·추론·패스트 설정은 메시지를 보내지 않아도 Codex가 로컬 선택 기록을 남기면 감지할 수 있습니다. 네트워크 단절 시 마지막 확인 시각을 확인합니다. 그래픽 목표는 낮음 30·기본 60·고성능 120 FPS이며 실제 속도는 환경에 따라 달라집니다.

<a id="reading-level-4"></a>
<a id="level-4---advanced"></a>

## 레벨 4 · 고급

[47차 소스 보관본](../47차/docs/차수설명.md#user-content-reading-level-4) · [4.9.1](4.9.1/README.md#user-content-reading-level-4) · [English · same level](README.en.md#user-content-reading-level-4)

큰 기준선과 별개로 새 설정을 제한된 양만 먼저 읽습니다. 파일 소유 채팅 ID와 완전한 LF 레코드만 수락하고, 파일 교체·잘림과 중복 기록을 처리합니다. 화면의 장식 아이콘은 직접 그리고, 지원하는 Unicode 이모지는 번들 이미지로 표시합니다. 날짜 그림은 기존 렌더 작업자를 공유합니다. 상태 점검 타이머와 서버 요청 간격을 분리해 불필요한 네트워크 요청을 줄입니다.

<a id="reading-level-5"></a>
<a id="level-5---expert"></a>

## 레벨 5 · 전문가

[47차 소스 보관본](../47차/docs/차수설명.md#user-content-reading-level-5) · [4.9.1](4.9.1/README.md#user-content-reading-level-5) · [English · same level](README.en.md#user-content-reading-level-5)

실제 EXE의 모듈·자산·화면 검사와 설치 파일 해시를 별도 근거에 남깁니다. 합성 기록 검사, 실제 네트워크 검사, 실제 설치 확인의 범위를 구분합니다. 완벽한 무오류·모든 화면 조합 검증을 주장하지 않습니다. 그림 전체 범위는 2026-12-01부터 2099-12-31까지이지만 모든 날짜·국가의 그림 제작이 완료된 상태는 아닙니다. 공개되지 않은 이유, 네트워크만으로 확인할 수 없는 정확한 물리적 위치, 표시 목표 이상의 실제 FPS를 보장하지 않습니다.


## 게시·소스 구성

| 게시 묶음 | 내용 | 예약(KST) |
|---|---|---|
| 글꼴 | 언어별 글꼴·고지와 필요한 표시 자산 | 12월 12일 09:00 |
| 날짜·언어 자료 | 날짜별 주제 자료와 언어 자산 | 12월 13일 09:00 |
| 앱·화면 | 49차 소스·나머지 실행 자산·사용 설명 | 12월 14일 09:00 |
| 데이터 비교 | 생성 데이터의 전체 텍스트 비교·검증 | 12월 15일 09:00 |

위 묶음은 한 차수의 게시 순서입니다. 네 번의 새 실험을 뜻하지 않습니다. 실행 소스에는 이전 차수에서 준비한 기반 자산도 포함합니다. 48차 후보는 기존 보류 상태로 보존하며 49차 설치에서 확인한 개선을 설명합니다.


[소스·문서 전체 비교](comparison/code/README.md) · [파일별 크기·해시](comparison/files.json) · [데이터 전체 비교](https://github.com/PUVKID/Codex-Orbit/tree/review/orbit49-complete/history/49차/comparison/assets)


## 후속 최종 배포

4.9.1 후속 후보가 접수되어 최종 릴리스 공개는 12월 16일 패치 반영 뒤로 배정했습니다. 아래 표는 4.9.0 기반 자료의 게시 순서입니다. [4.9.1 상세](https://github.com/PUVKID/Codex-Orbit/tree/review/orbit49-complete/history/49차/4.9.1)
