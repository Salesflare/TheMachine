---
title: Mistral
area: connections
summary: Mistral의 API 키로 내 Machine에서 Mistral 모델을 사용해요. Le Chat Pro에는 API 크레딧이 포함돼요.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## 용도

Mistral은 유럽의 AI 제공업체예요. Mistral API 키를 사용하면 내 Machine이 Mistral 모델로 읽고 초안을 작성해요. The Machine에는 자체 AI가 없어요. 요청은 내 계정으로 Mistral에 직접 전송되며, Mistral의 약관이 적용돼요.

## 키 만들기

Mistral은 다른 앱에 로그인하는 방식을 지원하지 않아서 API 키가 필요해요. [Mistral 콘솔](https://console.mistral.ai/)을 열고 API 키 메뉴에서 키를 만드세요. Le Chat Pro에는 매월 API 크레딧이 포함돼요. 크레딧을 모두 사용하면 Mistral에서 사용량에 따라 요금을 청구해요.

## 연결하기

호스팅된 Machine에서는 설정 페이지를 열고 내 AI로 이동한 다음 **기타 AI 서비스**를 여세요. 제공업체로 Mistral을 선택하고 키를 붙여 넣은 뒤 **키 저장**을 누르세요. 먼저 Mistral에서 키를 확인하고, 내 Machine이 아주 작은 요청을 하나 보내 키를 시험해요. 키가 잘못되면 그 자리에서 오류가 표시되고 저장되지 않아요.

Mistral Large가 기본 모델이 돼요. 더 저렴한 Mistral Small도 있어요. 채팅에 사용하거나 대체 모델로 설정할 수 있어요.

내 컴퓨터에서 사용하려면 [모델 가이드](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)를 참고하세요.

## 사용량

**설정**의 **모델**에는 "내 Mistral API 키 사용"이라고 표시돼요. API 키에는 사용량 제한이 없어서 백그라운드 작업이 멈추지 않아요. [모델](model.md)을 참고하세요.

## 연결 해제

설정 페이지의 내 AI에서 **키** 아래에 있는 Mistral 옆 **삭제**를 누르세요. 키가 내 Machine에서 삭제돼요. Mistral이 기본 모델이었다면 연결된 다른 모델이 이어서 사용돼요. API 키 자체를 취소하려면 Mistral 콘솔에서 삭제하세요.
