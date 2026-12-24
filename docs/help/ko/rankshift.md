---
title: Rankshift
area: connections
summary: Rankshift에서 브랜드가 AI 답변에 얼마나 자주 언급되는지 매일 확인해요. 데이터를 읽기만 해요.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## 읽는 데이터

Rankshift는 ChatGPT, Perplexity, Gemini 같은 AI 답변에서 내 브랜드를 추적해요. 연결하면 지난 30일간의 데이터와 이후 매일 새로 추가되는 데이터를 확인해요.

매일 확인할 수 있는 데이터는 브랜드 노출도(AI 답변에 브랜드가 나온 횟수), 목소리 점유율, 사이트가 인용된 횟수, AI 모델별 노출도, Rankshift가 함께 추적하는 경쟁 브랜드예요. 매일 AI 답변에서 가장 많이 인용된 사이트를 보여 주는 30일 개요도 새로 업데이트돼요.

채팅에서 이 데이터에 관해 물어보거나 검색에서 확인할 수 있어요. 이 데이터로 할 일을 만들지는 않아요.

## 할 수 있는 작업

Rankshift에서는 아무 작업도 하지 않아요. 데이터를 읽기만 하고 프롬프트, 브랜드 또는 설정을 변경하지 않아요.

## 필요한 항목

Rankshift API 토큰이 필요해요. 토큰 하나로 프로젝트 하나의 데이터를 읽어요. API 액세스는 Rankshift 유료 요금제에 포함돼요.

## 연결하기

1. Rankshift에서 **통합**, **API**를 선택해요. 토큰을 만든 다음 복사해요.
2. 대시보드에서 **연결**, **분석**, Rankshift를 선택해요. 내 컴퓨터에서는 `assistant connect rankshift`에서도 토큰을 요청해요.
3. 토큰을 붙여 넣고 **업무**를 그대로 사용하거나 **개인**을 선택한 다음 **연결**을 눌러요.

토큰을 바로 확인하고 브랜드 이름으로 연결을 표시해요. 프로젝트에서 아직 내 브랜드를 지정하지 않았다면 Rankshift에서 먼저 지정하라고 안내해요. 나중에 Rankshift에서 토큰을 거부하면 **연결**의 Rankshift 항목에서 새 토큰을 요청해요.

## 연결 해제하기

대시보드에서 **연결**을 열고 Rankshift를 선택한 다음 **세부 정보**, **연결 해제**를 선택해요. 이미 가져온 데이터는 그대로 남아요.
