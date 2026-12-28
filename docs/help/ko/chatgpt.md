---
title: ChatGPT
area: connections
summary: ChatGPT로 로그인하면 내 ChatGPT 요금제로 Machine을 실행하고, ChatGPT 스킬을 가져올 수 있어요.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## 용도

ChatGPT로 로그인하면 내 Machine이 내 ChatGPT 요금제로 ChatGPT를 사용해 내용을 읽고 초안을 작성해요. 저희는 AI 모델을 학습시키지 않아요. 요청은 계정과 OpenAI 약관에 따라 OpenAI로 바로 전송돼요.

## 로그인

호스팅된 Machine에서는 설정 페이지에서 **ChatGPT로 로그인**을 누르세요.

나중에 로그아웃되었나요? 할 일 상단이나 관련 이메일 또는 Telegram 메시지에서 **다시 로그인**을 누르세요. 한 창에서 모두 진행돼요. **코드 복사하고 OpenAI 열기**를 누르고, OpenAI 페이지에 코드를 붙여 넣은 다음 돌아오세요. 그러면 내 Machine이 ChatGPT에 짧은 질문을 보내고 작동 여부를 알려줘요. 코드가 만료되면 **새 코드 받기**를 누르세요. 새 로그인이 승인될 때까지 기존 로그인은 유지돼요.

할 일 상단의 카드에 **ChatGPT로 로그인**하라는 안내가 표시되나요? 이 방법은 코드를 사용하지 않아요. 내 Machine 앱에서는 ChatGPT 페이지에서 승인한 다음 돌아오면 돼요. 브라우저에서는 열리지 않는 페이지로 이동해요. 주소를 복사해 돌아온 다음 **주소를 붙여 넣으세요**를 누르세요. 유료 요금제가 필요해요.

기본 제공 AI를 선택했다면 계속 작업을 처리해요. 전환하려면 **내 ChatGPT 사용하기**를 누르세요.

처음 로그인할 때:

**1단계.** [ChatGPT 보안 설정](https://chatgpt.com/settings/security)을 여세요. 맨 아래에서 "Codex, Excel, PowerPoint 및 Word의 기기 코드 로그인 사용"을 켜세요. 이미 켜져 있다면 2단계로 넘어가세요. 해당 설정이 보이지 않나요? 업무용 요금제를 사용 중인 거예요. 아래 내용을 확인하세요.

**2단계.** **코드 복사하고 OpenAI 열기**를 누른 다음, OpenAI 페이지에 코드를 붙여 넣으세요. 나중에 OpenAI가 코드를 거부하면 **OpenAI가 코드를 거부하나요?**에서 같은 설정을 확인할 수 있어요. ChatGPT를 사용하지 않으려면 **다른 옵션 사용하기**를 누르세요.

1분쯤 지났는데도 기다리고 있나요? [ChatGPT 보안 설정](https://chatgpt.com/settings/security)에서 설정을 다시 확인하세요. 코드가 만료되면 **새 코드 받기**를 누르세요.

페이지에 **기본 제공 AI 사용하기**가 표시되면 눌러서 로그인 없이 시작하세요. 기본 제공 AI는 Microsoft Azure OpenAI에서 실행돼요. 요청은 EU 밖에서 처리될 수도 있어요. 코드는 **ChatGPT도 연결하기** 아래에서 계속 사용할 수 있어요. 승인하면 ChatGPT가 작업을 이어받아요. 코드가 만료되어도 기본 제공 AI는 계속 실행되며, 새 코드를 받을 수 있어요.

내 컴퓨터에서는 **설정**의 **모델** 아래에서 **ChatGPT로 계속하기**를 누르세요. 내 Machine이 그곳에서 OpenClaw와 함께 작동한다면 터미널에서 `openclaw models auth login`을 실행하세요.

## 업무용 요금제

ChatGPT Business, Enterprise 또는 Edu에서는 워크스페이스에서 멤버의 코드 로그인을 허용할지 정해요. 허용되기 전에는 OpenAI 페이지에 워크스페이스 관리자에게 문의하라는 메시지가 표시되고, 설정 페이지의 코드는 만료돼요.

워크스페이스 소유자나 관리자는 ChatGPT에서 다음 설정을 켜야 해요.

1. [워크스페이스 설정, 권한 및 역할](https://chatgpt.com/admin/permissions)을 여세요.
2. "Codex Local"을 찾으세요. 일부 워크스페이스에서는 "Codex and Work Local"로 표시돼요.
3. "멤버의 로컬 Codex 사용 허용" 또는 "멤버의 로컬 Codex 및 Work 사용 허용"과 "Codex CLI의 기기 코드 인증 사용"을 켜세요.

그런 다음 코드를 입력하세요. 코드가 만료됐다면 **새 코드 받기**를 누르세요. 관리자가 아니라면 이 단계를 관리자에게 보내세요. 설정 페이지에 표시된다면, 로그인하지 않고 시작할 수 있도록 **기본 제공 AI 사용하기**를 선택할 수도 있어요.

## 사용량 한도

ChatGPT 요금제에는 5시간 한도와 주간 한도가 있어요. **설정**의 **모델**에서 각 한도의 사용량과 초기화 시점을 확인할 수 있어요. 개인 채팅을 위한 여유를 남겨 두기 위해 백그라운드 작업은 한도에 도달하기 훨씬 전에 일시 중지돼요. 한도에 도달하면 대시보드 상단에 초기화 시점이 표시돼요. [모델](model.md)을 참고하세요.

## ChatGPT 스킬 가져오기

**배운 점**의 **스킬**에서 **가져오기**를 누르고, **ChatGPT에서**를 선택한 다음 **내 스킬 찾기**를 누르세요. 스킬의 지침만 가져와요. [스킬](skills.md)을 참고하세요.

## 연결 해제

설정 페이지에서 다른 모델을 선택하세요. 내 컴퓨터에서는 같은 방법으로 다른 제공업체에 로그인하면 돼요. OpenAI 쪽에서 접근을 차단하려면 ChatGPT 보안 설정에서 세션을 로그아웃하세요.
