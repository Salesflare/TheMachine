---
title: Rankshift
area: connections
summary: Rankshift에서 제공하는 브랜드의 AI 답변 언급 빈도 일일 통계예요. 읽기 전용이에요.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## 읽는 데이터

ChatGPT, Perplexity, Gemini 같은 AI 답변에서 Rankshift가 추적하는 내 브랜드의 통계예요. 연결할 때 지난 30일 데이터를 가져오고, 이후에는 매일 새 데이터를 가져와요.

매일 확인할 수 있는 항목은 브랜드가 언급된 AI 답변 수, 점유율, 사이트가 출처로 인용된 횟수, AI 모델별 노출도, Rankshift가 함께 추적하는 경쟁 브랜드예요. 매일 AI 답변에서 가장 많이 인용되는 사이트를 보여 주는 30일 요약도 업데이트돼요.

[페이지](pages.md)와 채팅에서 이 통계를 사용하고 출처로 연결할 수 있어요. 할 일은 만들지 않아요.

## 할 수 있는 작업

Rankshift에서는 아무 작업도 하지 않아요. 데이터를 읽기만 하며 프롬프트, 브랜드 또는 설정을 변경하지 않아요.

## 필요한 정보

Rankshift API 토큰이 필요해요. 토큰 하나로 프로젝트 하나를 읽을 수 있어요. API 액세스는 Rankshift 유료 요금제에 포함돼요.

## 연결하기

1. Rankshift에서 **Integrations**, **API**를 선택해 토큰을 만들고 복사해요.
2. 대시보드에서 **연결**, **+ 추가**, Rankshift를 선택해요. 개인 컴퓨터에서는 `assistant connect rankshift`에도 토큰을 입력해야 해요.
3. 토큰을 붙여 넣고 **업무**를 그대로 두거나 **개인**을 선택한 다음 **연결**을 눌러요.

토큰을 바로 확인하고 브랜드 이름으로 연결을 만들어요. 프로젝트에서 아직 내 브랜드를 지정하지 않았다면 Rankshift에서 먼저 지정하라는 메시지가 표시돼요. 나중에 Rankshift에서 토큰을 거부하면 **연결**에서 Rankshift를 열어 새 토큰을 입력하라는 메시지가 표시돼요.

현재 일부 Machine에서 먼저 시험 중이므로 **+ 추가**에 아직 표시되지 않을 수 있어요.

## 연결 해제하기

대시보드에서 **연결**을 열고 Rankshift를 선택한 다음 **세부 정보**, **연결 해제**를 눌러요. 이미 가져온 데이터는 그대로 남아요.
