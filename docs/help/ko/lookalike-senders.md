---
title: 발신자 사칭
area: security
summary: 거래하는 사람의 주소를 흉내 낸 주소에서 온 메일은 할 일에 표시되고, 초안은 그 주소로 보내지지 않아요.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## 감지하는 항목

아는 주소와 비슷한 주소에서 사기가 오기도 해요. 예를 들어 `example.com` 대신 `examp1e.com`을 쓰거나, `example-billing.com`처럼 글자 하나가 다르거나 두 글자의 순서가 바뀐 주소예요. The Machine은 발신자의 도메인을 이미 거래한 주소의 도메인과 비교해요.

비슷한 주소가 두 개라면, 먼저 메일을 보냈거나 만나거나 직접 설정한 쪽이 진짜예요. 다른 쪽에서 먼저 메일을 보냈더라도 마찬가지예요. 어느 쪽도 그런 특징이 없다면 나중에 나타난 주소를 사칭 주소로 봐요.

`example.com` 옆에 있는 `example.nl`처럼 도메인 끝부분만 다른 주소는 사칭 주소가 아니라 같은 조직이에요. gmail.com 같은 무료 메일 주소는 절대 사칭 주소로 보지 않아요.

## 할 일에서

이런 메일에 관한 할 일에는 그 사실이 분명하게 표시돼요. 예를 들면 “이건 Alex가 아니에요. example.com이 아니라 examp1e.com에서 온 메일이에요.”라고 표시돼요. 발신자는 사진이나 사칭 대상의 프로필 링크 없이 주소만 표시돼요.

## The Machine이 하지 않는 일

- 사칭 발신자에게 Graph에서 역할을 부여하지 않고, 해당 도메인을 프로젝트의 조직으로 지정하지 않아요.
- 같은 이름으로 같은 대화에서 메일을 보내더라도 사칭 대상과 합치지 않으며, **같은 사람인가요?** 아래에 추천하지 않아요.
- 답장을 작성할 때 사칭 주소가 아니라 등록된 주소로 보내요.

직접 선택한 내용이 항상 우선이에요. 그래도 사칭 발신자에게 역할을 부여하거나, 합치거나, 어떤 주소로든 메일을 보낼 수 있어요.
