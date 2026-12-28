---
title: Telegram
area: connections
summary: 대시보드와 같은 버튼으로 Telegram에서 할 일을 받고, 나만의 봇을 통해 The Machine에 무엇이든 물어보세요. 선택 사항이에요.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## 어떤 기능인가요

내 봇을 통해 [근무 시간](work-hours.md)에 Telegram으로 할 일을 받아요. 각 할 일에는 대시보드와 같은 버튼이 있어요: **실행**, **미루기**, **수정 요청**, **완료**, **필요 없음**, 준비된 메시지를 보내는 **보내기**. 대신 The Machine이 Telegram 채팅을 읽게 하려면 [Telegram 채팅](telegram-chats.md)을 참고하세요.

선택 사항이에요. 휴대폰 앱에서도 같은 할 일을 알림으로 보내요.

## 보낼 수 있는 내용

내 봇에서 나에게 보내는 메시지만 보낼 수 있어요. 다른 사람에게 보내는 메시지는 할 일에서 계속 승인을 받아야 해요.

## 연결하기

호스팅된 Machine에서:

1. Telegram에서 @BotFather에게 메시지를 보내고 /newbot을 보내세요. 받은 토큰을 복사하세요.
2. 설정 페이지에서 **언제든 더 추가** 아래의 Telegram을 열고, 토큰을 붙여 넣은 다음 **내 봇 추가**를 누르세요.

원하는 때에 추가하면 돼요.

내 컴퓨터에서는 설치 프로그램에서 토큰을 입력하라는 메시지가 표시돼요. 또는 Telegram 사용자 ID와 함께 `assistant telegram on`을 실행하세요.

## 할 일 전용 봇 만들기

Telegram을 연결하면 The Machine만 사용하는 봇을 만들 수 있어요. 그러면 봇의 버튼이 항상 작동하고, 음성 메시지로도 **수정 요청**을 할 수 있어요.

1. Telegram에서 @BotFather에게 메시지를 보내고 /newbot을 보내세요. 받은 토큰을 복사하세요.
2. 설정에서 **알림**을 열고, Telegram 옆의 **설정하기**를 누른 다음 토큰을 붙여 넣고 **연결**을 누르세요.
3. **Telegram 열기**를 누른 다음 새 봇에서 시작하기를 누르세요. 이 작업은 나만 할 수 있어요. 봇은 다른 사람에게 답하지 않아요.

이제부터 새 할 일, 알림, 질문이 이 봇으로 와요. 기존 봇의 최근 메시지에는 버튼 대신 대시보드 링크가 표시돼요. @BotFather에서 다른 설정을 바꿀 필요는 없어요.

## 무엇이든 물어보기

봇에 알고 싶은 내용을 쓰거나 말해 보세요. 예를 들면 "Sam에게 뭐라고 약속했지?"라고 물어볼 수 있어요. 내 메시지, 회의, 사람, 할 일을 살펴봐요.

- 업무를 부탁하면 할 일로 만들고 바로 시작해요. 예: "Sam에게 금요일 괜찮다고 써 줘." 결과는 Telegram으로 돌아와요. 확인 없이는 아무것도 보내지 않아요.
- 사진과 파일: 질문과 함께 보내거나, 메시지를 전달한 다음 어떻게 처리할지 말해 주세요.
- 내 Machine을 다시 시작 중이거나 Telegram을 사용할 수 없으면, 다시 사용할 수 있게 된 뒤 답변이 와요.
- 계속하려면 메시지를 쓰기만 하면 돼요. 지난 일주일간의 메시지를 기억해요. 처음부터 다시 시작하려면 /new를 보내세요.

같은 곳에서 **연결 해제**를 누르면 기존 봇으로 돌아가고 Machine에서 토큰이 삭제돼요.

## 연결 해제하기

- 호스팅된 Machine: 설정 페이지에서 **Telegram 연결 해제**를 누르세요. Machine에서 봇과 토큰이 삭제돼요.
- 내 컴퓨터: `assistant telegram off`를 실행하세요. 봇 정보도 삭제하려면 `--remove-bot`을 추가하세요.

## Telegram에서 봇 삭제하기

@BotFather에게 메시지를 보내고 /deletebot을 보낸 다음 봇을 선택하세요.
