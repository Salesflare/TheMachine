---
title: ChatGPT
area: connections
summary: ChatGPT로 로그인해 ChatGPT 요금제로 내 Machine을 실행하고, ChatGPT 스킬을 가져와요.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## 용도

ChatGPT로 로그인하면 내 Machine에서 ChatGPT 요금제를 사용해 읽고 초안을 작성해요. 저희는 AI 모델을 학습시키지 않아요. 요청은 계정과 OpenAI 약관에 따라 OpenAI로 바로 전송돼요.

## 로그인

호스팅된 Machine에서 설정 페이지의 **ChatGPT로 로그인**을 누르세요. 나중에 로그아웃했나요? **ChatGPT 다시 연결**을 누르세요.

**1단계.** [ChatGPT 보안 설정](https://chatgpt.com/settings/security)을 여세요. 아래쪽에서 "Enable device code sign-in for Codex, Excel, PowerPoint, and Word"를 켜세요. 이미 켜져 있다면 2단계로 넘어가세요. 이 항목이 보이지 않나요? 업무용 요금제를 사용 중이에요. 아래 내용을 확인하세요.

**2단계.** **코드 복사하고 OpenAI 열기**를 누른 다음, 코드를 붙여 넣으세요. ChatGPT를 사용하지 않으려면 **다른 방법 사용하기**를 누르세요.

1분쯤 지났는데도 기다리는 중인가요? [ChatGPT 보안 설정](https://chatgpt.com/settings/security)에서 스위치를 다시 확인하세요. 코드가 만료되면 **새 코드 생성**을 누르세요.

페이지에 **기본 제공 AI 사용하기**가 표시되면 눌러서 로그인 없이 시작하세요. 기본 제공 AI는 Microsoft Azure OpenAI에서 실행돼요. 요청은 EU 밖에서 처리될 수도 있어요. **ChatGPT도 연결**을 누르면 코드가 계속 표시돼요. 코드를 승인하면 ChatGPT로 전환돼요. 코드가 만료되더라도 기본 제공 AI는 계속 실행되며, 새 코드를 만들 수 있어요.

내 컴퓨터에서 터미널에 `openclaw models auth login`을 실행하세요.

## 업무용 요금제

ChatGPT Business, Enterprise 또는 Edu에서는 워크스페이스에서 코드 로그인을 허용할지 결정해요. 허용되기 전까지 OpenAI 페이지에는 워크스페이스 관리자에게 문의하라는 안내가 표시되고, 설정 페이지의 코드는 만료돼요.

워크스페이스 소유자나 관리자가 ChatGPT에서 다음 설정을 켜야 해요.

1. [워크스페이스 설정, 권한 및 역할](https://chatgpt.com/admin/permissions)을 여세요.
2. "Codex Local"을 찾으세요. 일부 워크스페이스에서는 "Codex and Work Local"로 표시돼요.
3. "Allow members to use Codex locally"(또는 "Allow members to use Codex and Work Locally")와 "Enable device code authentication for Codex CLI"를 켜세요.

그런 다음 코드를 입력하세요. 코드가 만료됐다면 **새 코드 생성**을 누르세요. 관리자가 아니라면 이 단계를 관리자에게 보내세요. 설정 페이지에 **기본 제공 AI 사용하기**가 표시되는 경우, 로그인 없이 바로 시작할 수 있어요.

## 사용량 한도

ChatGPT 요금제에는 5시간 한도와 주간 한도가 있어요. **설정**의 **모델**에서 각 한도의 사용량과 초기화 시점을 확인할 수 있어요. 백그라운드 작업은 한도에 도달하기 훨씬 전에 일시 중지돼 직접 채팅할 여유를 남겨 둬요. 한도에 도달하면 대시보드 상단에 초기화 시점이 표시돼요. [모델](model.md)을 참고하세요.

## ChatGPT 스킬 가져오기

**배운 점**에서 **스킬**을 열고 **가져오기**를 누른 다음 **ChatGPT에서**를 선택하고 **내 스킬 찾기**를 누르세요. 스킬의 지침만 가져와요. [스킬](skills.md)을 참고하세요.

## 연결 해제

설정 페이지에서 다른 모델을 선택하세요. 내 컴퓨터에서는 같은 방법으로 다른 제공업체에 로그인하면 돼요. OpenAI 측에서 접근 권한을 차단하려면 ChatGPT 보안 설정에서 세션에서 로그아웃하세요.
