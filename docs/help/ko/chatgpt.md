---
title: ChatGPT
area: connections
summary: ChatGPT로 로그인해 ChatGPT 요금제로 Machine을 실행하고, ChatGPT 스킬을 가져와요.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## 용도

ChatGPT로 로그인하면 내 ChatGPT 요금제로 Machine에서 글을 읽고 초안을 작성할 수 있어요. 저희는 AI 모델을 학습시키지 않아요. 요청은 계정과 OpenAI 약관에 따라 OpenAI로 바로 전달돼요.

## 로그인

호스팅된 Machine에서는 설정 페이지에서 **ChatGPT로 로그인**을 눌러요. 나중에 로그아웃했나요? **ChatGPT 다시 연결**을 눌러요.

**1단계.** [ChatGPT 보안 설정](https://chatgpt.com/settings/security)을 열어요. 맨 아래에서 “Codex, Excel, PowerPoint, Word의 기기 코드 로그인 사용”을 켜요. 이미 켜져 있다면 2단계로 넘어가요. 이 옵션이 보이지 않나요? 업무용 요금제를 사용 중이에요. 아래 내용을 확인해 보세요.

**2단계.** **코드 복사 후 OpenAI 열기**를 누르고, 표시된 곳에 코드를 붙여 넣어요. ChatGPT를 사용하지 않으려면 **다른 방법 사용**을 눌러요.

1분쯤 지났는데도 계속 기다리는 중인가요? [ChatGPT 보안 설정](https://chatgpt.com/settings/security)에서 스위치를 다시 확인해요. 코드가 만료되면 **새 코드 받기**를 눌러요.

페이지에 **기본 제공 AI 사용하기**가 표시되면 눌러서 로그인 없이 시작할 수 있어요. 기본 제공 AI는 EU에서 Microsoft Azure OpenAI를 통해 실행돼요. 코드는 **ChatGPT도 연결** 아래에 계속 표시돼요. 코드를 승인하면 ChatGPT가 이어서 실행돼요. 코드가 만료되더라도 기본 제공 AI는 계속 실행되며, 새 코드를 받을 수 있어요.

내 컴퓨터에서는 터미널에서 `openclaw models auth login`을 실행해요.

## 업무용 요금제

ChatGPT Business, Enterprise 또는 Edu에서는 워크스페이스에서 구성원이 코드로 로그인할 수 있는지 결정해요. 허용되기 전까지 OpenAI 페이지에는 워크스페이스 관리자에게 문의하라는 메시지가 표시되고, 설정 페이지의 코드는 만료돼요.

워크스페이스 소유자나 관리자가 ChatGPT에서 다음 설정을 켜요.

1. [워크스페이스 설정, 권한 및 역할](https://chatgpt.com/admin/permissions)을 열어요.
2. “Codex 로컬”(일부 워크스페이스에서는 “Codex 및 Work 로컬”)을 찾아요.
3. “구성원의 Codex 로컬 사용 허용”(또는 “구성원의 Codex 및 Work 로컬 사용 허용”)과 “Codex CLI의 기기 코드 인증 사용”을 켜요.

그런 다음 코드를 입력해요. 코드가 만료됐다면 **새 코드 받기**를 눌러요. 관리자가 아니라면 이 단계를 관리자에게 보내 주세요. 설정 페이지에 **기본 제공 AI 사용하기**가 표시되면, 로그인 없이 바로 시작할 수 있어요.

## 사용 한도

ChatGPT 요금제에는 5시간 한도와 주간 한도가 있어요. **설정**의 **모델**에서 각 한도의 사용량과 초기화 시점을 확인할 수 있어요. 직접 채팅할 여유를 남기도록 백그라운드 작업은 한도에 도달하기 훨씬 전에 일시 중지돼요. 한도에 도달하면 대시보드 상단에 초기화 시점이 표시돼요. [모델](model.md)을 참고하세요.

## ChatGPT 스킬 가져오기

**배운 점**에서 **스킬**을 열고 **가져오기**를 누른 다음 **ChatGPT에서**를 선택하고 **내 스킬 찾기**를 눌러요. 스킬의 지침만 가져와요. [스킬](skills.md)을 참고하세요.

## 연결 해제

설정 페이지에서 다른 모델을 선택해요. 내 컴퓨터에서는 같은 방법으로 다른 제공업체에 로그인하면 돼요. OpenAI 쪽에서 접근 권한을 차단하려면 ChatGPT 보안 설정에서 세션을 로그아웃해요.
