---
title: ChatGPT
area: connections
summary: ChatGPT로 로그인해 ChatGPT 요금제로 내 Machine을 실행하고, ChatGPT 스킬을 가져오세요.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## 용도

ChatGPT로 로그인하면 내 Machine이 내 ChatGPT 요금제를 사용해 읽고 초안을 작성해요. 저희는 AI 모델을 학습시키지 않아요. 요청은 계정과 OpenAI 약관에 따라 OpenAI로 바로 전송돼요.

## 로그인

호스팅된 Machine에서는 설정 페이지에서 **ChatGPT로 로그인**을 눌러요.

나중에 로그아웃됐나요? 할 일 상단이나 관련 이메일 또는 Telegram 메시지에서 **다시 로그인**을 눌러요. 한 창에서 모두 진행돼요. **코드 복사하고 OpenAI 열기**를 누르고, 코드를 붙여 넣은 다음 돌아오세요. 그러면 내 Machine이 ChatGPT에 짧은 질문을 보내고 연결이 되는지 알려줘요. 코드가 만료되면 **새 코드 받기**를 눌러요. 새 로그인이 승인될 때까지 기존 로그인은 유지돼요.

포함된 AI를 선택했다면 계속 포함된 AI가 작업해요. 바꾸려면 **내 ChatGPT 사용하기**를 누르세요.

처음 로그인할 때:

**1단계.** [ChatGPT 보안 설정](https://chatgpt.com/settings/security)을 열어요. 페이지 아래에서 "Codex, Excel, PowerPoint, Word의 기기 코드 로그인을 사용 설정"을 켜요. 이미 켜져 있다면 2단계로 넘어가세요. 이 설정이 보이지 않나요? 업무용 요금제를 사용 중이에요. 아래 내용을 확인하세요.

**2단계.** **코드 복사하고 OpenAI 열기**를 누른 다음 코드를 붙여 넣어요. 나중에 OpenAI에서 코드를 거부하면 **OpenAI가 코드를 거부하나요?**에서 같은 설정을 확인할 수 있어요. ChatGPT를 사용하지 않으려면 **다른 방법 사용하기**를 눌러요.

1분쯤 지났는데도 기다리는 중인가요? [ChatGPT 보안 설정](https://chatgpt.com/settings/security)에서 설정을 다시 확인하세요. 코드가 만료되면 **새 코드**를 눌러요.

페이지에 **기본 제공 AI 사용하기**가 표시되면 눌러서 로그인 없이 시작할 수 있어요. 기본 제공 AI는 Microsoft Azure OpenAI에서 실행돼요. 요청이 EU 외부에서 처리될 수도 있어요. **ChatGPT도 연결하기**에서 코드를 계속 사용할 수 있어요. 코드를 승인하면 ChatGPT로 전환돼요. 코드가 만료돼도 기본 제공 AI는 계속 작동하며, 새 코드를 받을 수 있어요.

내 컴퓨터에서는 **설정**의 **모델**에서 **ChatGPT로 계속하기**를 눌러요. 내 Machine이 그곳에서 OpenClaw와 함께 작동한다면 터미널에서 `openclaw models auth login`을 실행하세요.

## 업무용 요금제

ChatGPT Business, Enterprise 또는 Edu에서는 워크스페이스에서 멤버의 코드 로그인을 허용할지 결정해요. 허용되기 전에는 OpenAI 페이지에서 워크스페이스 관리자에게 문의하라고 안내하고, 설정 페이지의 코드가 만료돼요.

워크스페이스 소유자나 관리자는 ChatGPT에서 다음 설정을 켜야 해요.

1. [워크스페이스 설정, 권한 및 역할](https://chatgpt.com/admin/permissions)을 열어요.
2. "Codex Local"을 찾아요. 일부 워크스페이스에서는 "Codex and Work Local"이라고 표시돼요.
3. "멤버의 로컬 Codex 사용 허용" 또는 "멤버의 로컬 Codex 및 Work 사용 허용"과 "Codex CLI의 기기 코드 인증 사용 설정"을 켜요.

그런 다음 코드를 입력하거나, 만료됐다면 **새 코드**를 눌러요. 관리자가 아닌가요? 이 단계를 관리자에게 보내세요. 그동안 설정 페이지에 **기본 제공 AI 사용하기**가 표시되면 로그인 없이 시작할 수 있어요.

## 사용량 한도

ChatGPT 요금제에는 5시간 한도와 주간 한도가 있어요. **설정**의 **모델**에서 각각 얼마나 사용했는지와 한도가 초기화되는 시간을 확인할 수 있어요. 개인 채팅에 사용할 여유를 남기기 위해 백그라운드 작업은 한도에 훨씬 못 미치는 시점에 일시 중지돼요. 한도에 도달하면 대시보드 상단에 초기화 시간이 표시돼요. [모델](model.md)을 참고하세요.

## ChatGPT 스킬 가져오기

**배운 점**의 **스킬**에서 **가져오기**를 누르고 **ChatGPT에서**를 선택한 다음 **내 스킬 찾기**를 눌러요. 스킬의 지침만 가져와요. [스킬](skills.md)을 참고하세요.

## 연결 해제

설정 페이지에서 다른 모델을 선택하세요. 내 컴퓨터에서는 같은 방법으로 다른 제공업체에 로그인하면 돼요. OpenAI에서 접근 권한을 차단하려면 ChatGPT 보안 설정에서 해당 세션을 로그아웃하세요.
