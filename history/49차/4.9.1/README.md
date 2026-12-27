# 49차 후속 · Codex Orbit 4.9.1

[차수 목록](../../../README.md) · [English](README.en.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Codex-Orbit&view=doc&file=history%2F49%EC%B0%A8%2F4.9.1%2FREADME.md)

**읽기 수준** · [1 입문](#user-content-reading-level-1) · [2 초급](#user-content-reading-level-2) · [3 중급](#user-content-reading-level-3) · [4 고급](#user-content-reading-level-4) · [5 전문가](#user-content-reading-level-5)

작은 위젯의 크기·색상·시작 화면을 다듬은 후속 패치입니다. 4.9.0 원본과 검증 이력은 보존합니다.

| 영역 | 변경 | 확인 범위 |
|---|---|---|
| 작은 위젯 | 글자와 기본 높이 조정, 정적 배경 캐시와 잔량 바 애니메이션 분리 | 실제 EXE의 화면 조합과 동작 기록 |
| 색상 | 세 HEX 색의 그라데이션 설정·미리보기·잔량 바·로고 공유 | 저장한 색과 별도 시작 화면 전달 확인 |
| 잔량 바 | 잔량에 따라 끝점을 고정 | 임의로 흔들리는 장식과 실제 잔량 표시를 분리 |
| 모델 표시 | 구형 고정 모델 사전을 제거하고 6·6.1·6.2 원문 버전 표시 | 모델·추론·패스트의 번들 컬러 이모지 |
| 시작 화면 | 마지막 저장 색으로 별도 로딩 프로세스 표시·종료 | 커스텀 세 색 전달·paint·정상 종료 |
| 언어 | 새 색상 라벨 20언어 | 각 라벨 자산과 화면 흐름 |

<a id="reading-level-1"></a>
<a id="level-1---beginner"></a>

## 레벨 1 · 입문

[49차 · 4.9.0](../README.md#user-content-reading-level-1) · [4.9.2](../4.9.2/README.md#user-content-reading-level-1) · [English · same level](README.en.md#user-content-reading-level-1)

위젯을 작게 쓰면서 글자와 남은 사용량을 읽을 수 있게 정리했습니다. 설정에서 세 색을 고르면 미리보기와 잔량 바·로고가 함께 바뀝니다. 앱을 다시 켤 때도 마지막으로 저장한 색의 시작 화면을 봅니다.

<a id="reading-level-2"></a>
<a id="level-2---explorer"></a>

## 레벨 2 · 초급

[49차 · 4.9.0](../README.md#user-content-reading-level-2) · [4.9.2](../4.9.2/README.md#user-content-reading-level-2) · [English · same level](README.en.md#user-content-reading-level-2)

화면에 표시되는 모델 버전은 실제 기록의 원문입니다. 버전 이름을 미리 정한 목록으로 바꾸지 않습니다. 남은 사용량 수치와 색상 장식은 다른 값이며, 잔량 바의 끝점은 해당 잔량을 유지합니다. 세 HEX 색은 미리보기로 확인한 뒤 저장합니다.

<a id="reading-level-3"></a>
<a id="level-3---practitioner"></a>

## 레벨 3 · 중급

[49차 · 4.9.0](../README.md#user-content-reading-level-3) · [4.9.2](../4.9.2/README.md#user-content-reading-level-3) · [English · same level](README.en.md#user-content-reading-level-3)

이전 설정을 보존한 상태에서 설치 파일을 업데이트합니다. 저장한 세 색이 위젯·로고·시작 화면에 일관되게 적용되는지 확인합니다. 시작 로딩은 별도 프로세스이며 실제 메인 창 준비 뒤 끝나는 흐름을 구분합니다. 설치·일반 실행·실제 계정 잔량 확인은 소스 단위 시험과 별도 근거입니다.

<a id="reading-level-4"></a>
<a id="level-4---advanced"></a>

## 레벨 4 · 고급

[49차 · 4.9.0](../README.md#user-content-reading-level-4) · [4.9.2](../4.9.2/README.md#user-content-reading-level-4) · [English · same level](README.en.md#user-content-reading-level-4)

`gradient491.py`와 `gradient_labels491.py`에서 색상 처리와 번역을 분리합니다. HUD의 정적 부분을 캐시하고 잔량 바만 별도로 애니메이션 처리합니다. 구형 장면의 모델 목록 대신 기록의 원래 버전을 전달합니다. `startup_overlay48.py`의 별도 시작 프로세스는 저장한 팔레트를 전달받으며 paint와 종료를 각각 확인합니다.

<a id="reading-level-5"></a>
<a id="level-5---expert"></a>

## 레벨 5 · 전문가

[49차 · 4.9.0](../README.md#user-content-reading-level-5) · [4.9.2](../4.9.2/README.md#user-content-reading-level-5) · [English · same level](README.en.md#user-content-reading-level-5)

생산 EXE의 19개 모듈 의미 동등, 네 화면 조합, 김밥·김초밥 원본 네 프레임, 익명 Drive 다운로드와 커스텀 시작 화면을 구분해 검토했습니다. 같은 해시의 설치본·바로가기·일반 실행·저장 색상 전달·실제 잔량 조회와 소스 회귀를 구분합니다. 모든 미래 그림·120 FPS 실측·공개 GitHub 온라인 업그레이드 완료를 주장하지 않습니다. 보류 그림이 이미 빠진 기반 사전을 사용하므로 이번 추가 제외 수 0과 기존 30일 보류 이력을 혼동하지 않습니다.

## 게시

12월 16일 오전 9시 후속 소스 반영을 예약합니다. 실패 시 오전 10시에 재시도합니다. 최종 4.9.1 릴리스는 4.9.0 기반 네 묶음과 이 패치가 모두 반영되고 실행 파일 두 개의 크기·SHA-256이 맞을 때 공개합니다.

[전체 변경 비교](comparison/README.md) · [4.9.0 설명](../README.md) · [English](README.en.md)
