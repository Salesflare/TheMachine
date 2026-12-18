---
title: ChatGPT
area: connections
summary: ChatGPT 요금제로 내 Machine을 실행하고 ChatGPT 스킬을 가져오려면 ChatGPT로 로그인하세요.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f4047f1564407303
---
## 용도

ChatGPT로 로그인하면 내 Machine이 ChatGPT를 사용해 내용을 읽고 초안을 작성해요. ChatGPT 요금제는 직접 사용해요. 저희는 AI 모델을 학습시키지 않아요. 요청은 계정과 OpenAI 약관에 따라 OpenAI로 바로 전송돼요.

## 로그인

호스팅된 Machine에서는 설정 페이지에서 **ChatGPT로 로그인**을 누르세요. 나중에 로그아웃된 경우 **ChatGPT 다시 연결**을 누르세요.

**1단계.** [ChatGPT 보안 설정](https://chatgpt.com/settings/security)을 여세요. 페이지 아래에서 "Codex, Excel, PowerPoint, Word의 기기 코드 로그인을 사용 설정"을 켜세요. 이미 켜져 있다면 2단계로 넘어가세요. 이 항목이 보이지 않나요? 업무용 요금제를 사용 중이에요. 아래 내용을 확인하세요.

**2단계.** **코드 복사하고 OpenAI 열기**를 누른 다음, 코드를 입력하세요. ChatGPT를 사용하지 않으려면 **다른 방법 사용하기**를 누르세요.

1분쯤 지나도 계속 기다리는 중인가요? [ChatGPT 보안 설정](https://chatgpt.com/settings/security)에서 스위치를 다시 확인하세요. 코드가 만료되면 **새 코드**를 누르세요.

페이지에 **기본 제공 AI 사용하기**가 표시되면 눌러서 로그인 없이 시작하세요. 기본 제공 AI는 EU의 Microsoft Azure OpenAI에서 실행돼요. 코드 입력 화면은 **ChatGPT도 연결** 아래에 계속 열려 있어요. 승인을 마치면 ChatGPT로 전환돼요. 코드가 만료되더라도 기본 제공 AI는 계속 실행되며, 새 코드를 받을 수 있어요.

내 컴퓨터에서는 터미널에서 `openclaw models auth login`을 실행하세요.

## 업무용 요금제

ChatGPT Business, Enterprise 또는 Edu에서는 워크스페이스에서 멤버의 코드 로그인을 허용할지 결정해요. 허용하기 전에는 OpenAI 페이지에 워크스페이스 관리자에게 문의하라는 메시지가 표시되고, 설정 페이지의 코드가 만료돼요.

워크스페이스 소유자나 관리자는 ChatGPT에서 다음 설정을 켜면 돼요.

1. [워크스페이스 설정, 권한 및 역할](https://chatgpt.com/admin/permissions)을 여세요.
2. "Codex Local"을 찾으세요. 일부 워크스페이스에서는 "Codex and Work Local"로 표시돼요.
3. "멤버가 Codex를 로컬에서 사용하도록 허용" 또는 "멤버가 Codex와 Work를 로컬에서 사용하도록 허용"과 "Codex CLI의 기기 코드 인증 사용 설정"을 켜세요.

그런 다음 코드를 입력하세요. 코드가 만료됐다면 **새 코드**를 누르세요. 관리자가 아닌가요? 관리자에게 이 단계를 보내세요. 설정 페이지에 **기본 제공 AI 사용하기**가 표시된다면, 로그인하지 않고도 그동안 사용할 수 있어요.

## 사용 한도

ChatGPT 요금제에는 5시간 한도와 주간 한도가 있어요. **설정**에서 **모델**을 보면 각 한도의 사용량과 재설정 시점을 확인할 수 있어요. 백그라운드 작업은 한도에 도달하기 훨씬 전에 일시 중지돼요. 직접 채팅할 여유를 남겨 두기 위해서예요. 한도에 도달하면 대시보드 상단에 재설정 시점이 표시돼요. [모델](model.md) 도움말을 확인하세요.

## ChatGPT 스킬 가져오기

**설정**에서 **스킬**을 열고 **가져오기**를 누른 다음 **ChatGPT에서**를 선택하고 **내 스킬 찾기**를 누르세요. 스킬의 지침만 가져와요. [스킬](skills.md) 도움말을 확인하세요.

## 연결 해제

설정 페이지에서 다른 모델을 선택하세요. 내 컴퓨터에서는 같은 방법으로 다른 제공업체에 로그인하면 돼요. OpenAI 쪽에서 접근 권한을 끊으려면 ChatGPT 보안 설정에서 해당 세션에서 로그아웃하세요.
