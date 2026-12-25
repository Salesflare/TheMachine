---
title: Mistral
area: connections
summary: Mistral의 API 키로 내 Machine에서 Mistral 모델을 사용해요. Le Chat Pro에는 API 크레딧이 포함돼요.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## 용도

Mistral은 유럽의 AI 제공업체예요. Mistral API 키를 사용하면 내 Machine에서 Mistral 모델로 읽고 초안을 작성해요. 저희는 AI 모델을 학습시키지 않아요. 요청은 계정과 Mistral의 약관에 따라 Mistral로 바로 전송돼요. 대신 포함된 AI를 선택하면 Microsoft Azure OpenAI에서 실행돼요. 요청이 EU 외부에서 처리될 수도 있어요.

## 키 만들기

Mistral은 다른 앱에 로그인하는 기능을 제공하지 않으므로 API 키를 사용해요. [Mistral 콘솔](https://console.mistral.ai/)에서 API 키를 열고 새 키를 만들어요. Le Chat Pro에는 매월 API 크레딧이 포함돼요. 크레딧을 다 쓰면 Mistral에서 사용량에 따라 요금을 청구해요.

## 연결하기

호스팅된 Machine에서는 설정 페이지를 열고, 내 AI로 이동한 다음 **기타 AI 서비스**를 열어요. 제공업체로 Mistral을 선택하고 키를 붙여 넣은 다음 **키 저장**을 눌러요. 먼저 Mistral에서 키를 확인한 후, 내 Machine에서 아주 작은 요청을 하나 보내 테스트해요. 키가 잘못된 경우 바로 표시되며 저장되지 않아요.

Mistral Large가 기본 모델이 돼요. 채팅에 사용하거나 대체 모델로 쓸 수 있는 저렴한 Mistral Small도 있어요.

내 컴퓨터에서 실행하는 방법은 [모델 안내](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)를 참고하세요.

## 사용량

**설정**의 **모델**에 "Mistral API 키를 사용해요"라고 표시돼요. API 키에는 사용량 제한이 없으므로 백그라운드 작업이 멈추지 않아요. 자세한 내용은 [모델](model.md)을 참고하세요.

## 삭제하기

설정 페이지의 내 AI에서 **키** 아래에 있는 Mistral 옆의 **삭제**를 눌러요. 키가 내 Machine에서 삭제되고, Mistral이 기본 모델이었다면 연결된 다른 모델이 대신 사용돼요. API 키 자체를 취소하려면 Mistral 콘솔에서 삭제하세요. 삭제하기 전까지 키는 계속 작동하며, 만료 전까지 내 Machine의 오래된 암호화 백업에 키가 남아 있을 수 있어요.
