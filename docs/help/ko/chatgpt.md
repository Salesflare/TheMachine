---
title: ChatGPT
area: connections
summary: ChatGPT로 로그인해 ChatGPT 요금제로 Machine을 실행하고 ChatGPT 스킬을 가져오세요.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## 용도

ChatGPT로 로그인하면 Machine에서 내 ChatGPT 요금제로 읽고 초안을 작성할 수 있어요. The Machine에는 자체 AI가 없어요. 요청은 계정과 OpenAI의 약관에 따라 OpenAI로 바로 전송돼요.

## 로그인

호스팅된 Machine에서는 설정 페이지에서 **ChatGPT로 로그인**을 누르고 ChatGPT에 표시된 코드를 입력해요. 나중에 로그아웃했나요? **ChatGPT 다시 연결**을 누르세요.

OpenAI에서 코드를 거부하나요? [ChatGPT 보안 설정](https://chatgpt.com/settings/security)을 열고 페이지 맨 아래로 내려가 **Codex, Excel, PowerPoint, Word의 기기 코드 로그인 사용 설정**을 켜세요. 그런 다음 코드를 다시 입력해요.

해당 설정이 보이지 않나요? 업무용 요금제를 사용 중이에요. 아래 내용을 확인하세요.

내 컴퓨터에서는 터미널에서 `openclaw models auth login`을 실행해요.

## 업무용 요금제

ChatGPT Business, Enterprise 또는 Edu에서는 워크스페이스에서 구성원이 코드로 로그인할 수 있는지 결정해요. 허용되기 전까지는 OpenAI 페이지에 워크스페이스 관리자에게 문의하라는 안내가 표시되고, 설정 페이지의 코드는 만료돼요.

워크스페이스 소유자 또는 관리자가 ChatGPT에서 다음 설정을 켜요.

1. [워크스페이스 설정, 권한 및 역할](https://chatgpt.com/admin/permissions)을 열어요.
2. **Codex Local**을 찾아요. 일부 워크스페이스에서는 **Codex and Work Local**로 표시돼요.
3. **구성원이 Codex를 로컬에서 사용하도록 허용** 또는 **구성원이 Codex와 Work를 로컬에서 사용하도록 허용**을 켜고, **Codex CLI의 기기 코드 인증 사용 설정**도 켜요.

그런 다음 설정 페이지에서 **새 코드 받기**를 누르세요. 관리자가 아니라면 이 단계를 관리자에게 보내세요. 그동안 같은 단계에서 **포함된 AI 사용**을 눌러 로그인 없이 시작하고, 나중에 ChatGPT로 전환할 수 있어요.

## 사용량 한도

ChatGPT 요금제에는 5시간 한도와 주간 한도가 있어요. **설정**의 **모델**에서 각 한도를 얼마나 사용했는지, 언제 초기화되는지 확인할 수 있어요. 직접 채팅할 여유를 남겨두도록 백그라운드 작업은 한도에 도달하기 한참 전에 일시 중지돼요. 한도에 도달하면 대시보드 상단에 초기화 시간이 표시돼요. [모델](model.md)을 참고하세요.

## ChatGPT 스킬 가져오기

**설정**에서 **스킬**을 열고 **가져오기**를 누른 다음 **ChatGPT에서**를 선택하고 **내 스킬 찾기**를 누르세요. 스킬의 지침만 가져와요. [스킬](skills.md)을 참고하세요.

## 연결 해제

설정 페이지에서 다른 모델을 선택하세요. 내 컴퓨터에서는 같은 방법으로 다른 제공업체에 로그인하면 돼요. OpenAI 측의 접근 권한을 끊으려면 ChatGPT 보안 설정에서 세션을 로그아웃하세요.
