---
title: ChatGPT
area: connections
summary: ChatGPT로 로그인하면 ChatGPT 요금제로 내 Machine을 실행하고 ChatGPT 스킬을 가져올 수 있어요.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## 용도

ChatGPT로 로그인하면 내 Machine이 내 ChatGPT 요금제로 ChatGPT를 사용해 내용을 읽고 초안을 작성해요. The Machine에는 자체 AI가 없어요. 요청은 내 계정과 OpenAI의 약관에 따라 OpenAI로 직접 전달돼요.

## 로그인

호스팅된 Machine을 사용한다면 설정 화면에서 **ChatGPT로 로그인**을 누르고, ChatGPT에 표시된 코드를 입력하세요. 나중에 로그아웃했다면 **ChatGPT 다시 연결하기**를 누르세요.

OpenAI에서 코드를 거부하나요? [ChatGPT 보안 설정](https://chatgpt.com/settings/security)을 열고 페이지 아래로 스크롤한 다음 "Codex, Excel, PowerPoint, Word의 기기 코드 로그인 사용 설정" 스위치를 켜세요. 그런 다음 코드를 다시 입력하세요.

스위치가 보이지 않나요? 업무용 요금제를 사용 중이에요. 아래 내용을 확인하세요.

내 컴퓨터에서 사용한다면 터미널에서 `openclaw models auth login`을 실행하세요.

## 업무용 요금제

ChatGPT Business, Enterprise 또는 Edu에서는 워크스페이스에서 구성원이 코드로 로그인할 수 있는지 결정해요. 허용되기 전에는 OpenAI 페이지에 워크스페이스 관리자에게 문의하라는 안내가 표시되고, 설정 화면의 코드가 만료돼요.

워크스페이스 소유자 또는 관리자가 ChatGPT에서 이 기능을 켜야 해요.

1. [워크스페이스 설정, 권한 및 역할](https://chatgpt.com/admin/permissions)을 여세요.
2. "Codex 로컬"을 찾으세요. 일부 워크스페이스에서는 "Codex 및 Work 로컬"로 표시돼요.
3. "구성원이 Codex를 로컬에서 사용하도록 허용" 또는 "구성원이 Codex 및 Work를 로컬에서 사용하도록 허용"과 "Codex CLI의 기기 코드 인증 사용 설정"을 켜세요.

그런 다음 설정 화면에서 **새 코드 받기**를 누르세요. 관리자가 아니면 이 단계를 관리자에게 보내세요. 그동안 코드 아래의 **기본 제공 AI 사용하기**를 누르면 로그인 없이 시작할 수 있어요. 코드가 만료된 후에는 **기본 제공 AI 사용하기**를 누르세요. 나중에 ChatGPT로 전환할 수 있어요.

## 사용량 한도

ChatGPT 요금제에는 5시간 한도와 주간 한도가 있어요. **설정**의 **모델**에서 각 한도의 사용량과 초기화 시점을 확인할 수 있어요. 내 채팅을 위한 여유를 남기기 위해 백그라운드 작업은 한도에 도달하기 훨씬 전에 일시 중지돼요. 한도에 도달하면 대시보드 상단에 초기화 시점이 표시돼요. [모델](model.md)을 참고하세요.

## ChatGPT 스킬 가져오기

**설정**에서 **스킬**을 열고 **가져오기**를 누른 다음 **ChatGPT에서**를 선택하고 **내 스킬 찾기**를 누르세요. 스킬 지침만 가져와요. [스킬](skills.md)을 참고하세요.

## 연결 해제

설정 화면에서 다른 모델을 선택하세요. 내 컴퓨터에서 사용한다면 같은 방법으로 다른 제공업체에 로그인하세요. OpenAI 측에서 접근을 차단하려면 ChatGPT 보안 설정에서 세션을 로그아웃하세요.
