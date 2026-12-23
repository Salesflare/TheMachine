---
title: Mistral
area: connections
summary: Mistral 모델을 API 키로 내 Machine에서 실행해요. Le Chat Pro에는 API 크레딧이 포함돼요.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## 용도

Mistral은 유럽의 AI 제공업체예요. Mistral API 키를 연결하면 내 Machine이 Mistral 모델로 읽고 초안을 작성해요. 저희는 AI 모델을 학습시키지 않아요. 요청은 계정과 Mistral의 약관에 따라 Mistral로 직접 전송돼요. 대신 포함된 AI를 선택하면 Microsoft Azure OpenAI에서 실행돼요. 요청은 EU 밖에서 처리될 수도 있어요.

## 키 만들기

Mistral은 다른 앱에서 로그인할 수 없어서 API 키로 연결해야 해요. [Mistral 콘솔](https://console.mistral.ai/)에서 API 키를 열고 새 키를 만드세요. Le Chat Pro에는 매월 API 크레딧이 포함돼요. 크레딧을 모두 사용하면 Mistral에서 사용량에 따라 요금을 청구해요.

## 연결하기

호스팅된 Machine에서는 설정 페이지를 열고 내 AI로 이동한 다음 **기타 AI 서비스**를 열어요. 제공업체로 Mistral을 선택하고 키를 붙여 넣은 다음 **키 저장**을 눌러요. 먼저 Mistral에서 키를 확인한 뒤 내 Machine이 아주 작은 요청 하나로 키를 시험해요. 키가 잘못되면 바로 표시되고, 아무것도 저장되지 않아요.

Mistral Large가 기본 모델이 돼요. 더 저렴한 Mistral Small도 채팅이나 대체 모델로 사용할 수 있어요.

내 컴퓨터에서 실행하는 방법은 [모델 안내서](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)를 참조하세요.

## 사용량

**설정**의 **모델**에 "Mistral API 키 사용 중"이라고 표시돼요. API 키에는 사용량 제한이 없어서 백그라운드 작업이 멈추지 않아요. 자세한 내용은 [모델](model.md)을 참조하세요.

## 삭제하기

설정 페이지의 내 AI에서 **키**에 있는 Mistral 옆의 **삭제**를 눌러요. 키가 내 Machine에서 삭제돼요. Mistral이 기본 모델이었다면 연결된 다른 모델이 대신 사용돼요. API 키 자체를 해지하려면 Mistral 콘솔에서 삭제하세요.
