---
title: Telegram
area: connections
summary: Telegram에서 할 일을 받고, 대시보드와 같은 버튼으로 처리하고, The Machine에 무엇이든 물어보세요. 선택 사항이에요.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## 어떤 기능인가요?

[근무 시간](work-hours.md)에 Telegram으로 할 일을 받아요. 각 할 일에는 대시보드와 같은 버튼이 있어요: **실행**, **미루기**, **수정 요청**, **완료**, **필요 없음**, 준비된 메시지를 보내는 **보내기**. The Machine이 Telegram 채팅을 읽게 하려면 [Telegram 채팅](telegram-chats.md)을 확인하세요.

선택 사항이에요. 휴대폰 앱에서도 같은 할 일을 알림으로 받아요.

## 보낼 수 있는 내용

나에게 보내는 메시지만 바로 처리돼요. 다른 사람에게 보내는 메시지는 할 일에서 여전히 승인이 필요해요.

## 연결하기

따로 만들거나 복사할 필요 없어요. The Machine은 누구나 사용할 수 있는 봇을 제공해요.

1. 설정에서 **알림**으로 이동해 Telegram 옆의 **연결**을 누르세요. Telegram에서 The Machine의 봇이 열려요.
2. 10분 안에 **시작하기**를 누르세요.
3. 설정에서 이름을 확인하세요. 내 이름이 아니면 **실행 취소**를 누르세요.

호스팅된 Machine에서는 설정 페이지에서도 **연결**을 누를 수 있어요. 내 컴퓨터에서는 먼저 [Machine을 계정과 페어링하세요](friends.md#a-machine-on-your-own-computer). **연결**이 보이지 않나요? Machine 업데이트가 필요할 수 있어요. 어느 경우든 직접 만든 봇을 사용할 수 있어요.

Telegram 계정 하나는 Machine 하나에 연결돼요. 다른 Machine에 연결하면 이전 Machine에서는 더 이상 메시지를 보내지 않아요.

The Machine의 봇은 내 메시지를 저희 서버를 통해 전달해요. 보낸 메시지는 내 Machine용으로 암호화되고, 내 Machine에 전달되면 삭제돼요. 최대 24시간 안에는 삭제돼요. 내 Machine이 보내는 메시지는 전달만 되고 저장되지 않아요. 내 Machine이 꺼져 있으면 봇이 메시지가 대기 중이라고 알려 줘요. 직접 만든 봇을 사용하면 메시지가 내 Machine에서 Telegram으로 바로 전송돼요. Telegram은 어떤 봇에 보내거나 봇에서 받은 메시지든 읽을 수 있어요.

## 직접 만든 봇에서 전환하기

직접 만든 봇은 계속 작동하고, 직접 전환하기 전까지는 아무것도 바뀌지 않아요. 전환하려면 설정의 **알림**에서 Telegram 옆에 있는 **The Machine의 봇 사용하기**를 누른 다음 **시작**을 누르세요. Telegram에 **연결**이 표시되면 그걸 누르세요.

이제 새 할 일은 The Machine의 봇에서 와요. 이전 봇의 최신 메시지에는 버튼 대신 대시보드 링크가 표시돼요. 처음 10분 안에 **실행 취소**를 누르면 이전 봇으로 돌아가요. 그 이후에는 **연결 해제**를 눌러 The Machine의 봇을 끈 다음, 토큰을 사용해 직접 만든 봇을 다시 추가하세요.

## 대신 직접 만든 봇 사용하기

호스팅된 Machine에서:

1. Telegram에서 @BotFather에게 메시지를 보내고 /newbot을 전송하세요. 받은 토큰을 복사하세요.
2. 설정 페이지에서 **언제든 추가** 아래의 Telegram을 열고 **내 봇 사용하기**를 누르세요. 토큰을 붙여 넣고 **내 봇 추가**를 누르세요.

원하는 때에 추가할 수 있어요.

내 컴퓨터에서는 설치 프로그램에서 토큰을 입력하라고 안내해요. 또는 Telegram 사용자 ID와 함께 `assistant telegram on`을 실행하세요.

## 내 OpenClaw에서 달라지는 점

내 컴퓨터에서만, 그리고 할 일이 OpenClaw 봇을 통해 들어오는 동안에만 적용돼요. 설치 프로그램은 직접 설정한 값이 없는 두 항목을 OpenClaw에서 한 번 설정하고, 그 사실을 알려 줘요:

- 링크 미리보기 끄기 (`channels.telegram.linkPreview`). 끄지 않으면 Telegram에서 메시지의 첫 링크 미리보기가 탭하기도 전에 자동으로 표시돼요.
- 답장을 받은 메시지가 무엇인지 기록하기 (`logging.audit.messages`). [Machine 상태](gateway-log.md)을 연결한 경우에만 적용돼요. 메시지 내용은 저장하지 않고 기록은 내 컴퓨터에 남아요. 답변을 받지 못한 메시지가 있는지도 알 수 있어요.

원하는 때에 언제든 원래대로 되돌릴 수 있어요. The Machine이 이 설정을 다시 적용하지는 않아요. 아래의 The Machine 전용 봇을 사용하면 이 두 설정은 필요하지 않고, 설정하지도 않아요.

## 할 일 전용 봇 만들기

OpenClaw의 봇으로 Telegram을 연결하면 The Machine만 사용하는 봇을 만들 수 있어요. 그러면 봇의 버튼이 항상 작동하고, 음성 메시지로 **수정 요청**에 답할 수도 있어요.

1. Telegram에서 @BotFather에게 메시지를 보내고 /newbot을 전송하세요. 받은 토큰을 복사하세요.
2. 설정의 **알림**에서 Telegram 옆에 있는 **설정하기** 또는 **내 봇 사용하기**를 누르세요. 토큰을 붙여 넣고 **연결**을 누르세요.
3. **Telegram 열기**를 누른 다음 새 봇에서 시작을 누르세요. 봇은 나에게만 답하고 다른 사람에게는 답하지 않아요.

이제부터 새 할 일, 알림, 질문이 이 봇으로 와요. 이전 봇의 최신 메시지에는 버튼 대신 대시보드 링크가 표시돼요. @BotFather에서 다른 설정을 바꿀 필요는 없어요.

## 무엇이든 물어보기

The Machine의 봇이나 직접 만든 봇에 알고 싶은 내용을 쓰거나 말해 보세요. 예: "Sam에게 뭐라고 약속했지?" 메시지, 회의, 사람, 할 일을 찾아봐요.

- 업무 요청은 할 일이 되고 바로 시작돼요. 예: "Sam에게 금요일 괜찮다고 써 줘." 결과는 Telegram으로 돌아와요. 승인 없이는 아무것도 보내지 않아요.
- 사진과 파일은 질문과 함께 보내거나, 메시지를 전달하고 어떻게 처리할지 알려 주세요.
- 스티커: 하트 스티커나 하트 이모지를 보내면 The Machine의 로봇 스티커 팩에서 스티커를 보내 줘요. 또는 “파티 스티커 보내 줘”라고 요청해도 돼요. 맞는 스티커를 찾지 못하거나 답변을 기다리는 동안 보낸 스티커는 채팅으로 전달돼요. 직접 입력한 👍은 여기서 승낙으로 처리될 수 있지만, 스티커는 승낙으로 처리되지 않아요.
- 반응: 일부 사람에게 시험적으로 제공돼요. 답변에 반응하면 앱에도 표시돼요. 질문에 반응하면 그 반응이 답변이 돼요. 앱에서 추가한 반응은 Telegram에 표시되지 않아요. [이모지로 반응하기](main-chat.md#react-with-an-emoji)를 확인하세요.
- 내 Machine이 재시작 중이거나 Telegram에 문제가 있으면, 다시 작동할 때 답변을 받을 수 있어요. 답변이 전송 중에 잘린 경우에는 내 Machine이 답변이 도착하지 않았을 수도 있다고 알려 줘요.
계속하려면 메시지를 보내기만 하면 돼요. 앱의 [채팅](main-chat.md)과 같은 대화이며, 삭제할 때까지 여기에 보관돼요. 처음부터 다시 시작하려면 /new를 보내세요.

질문할 수 있는 내용과 예시는 [Slack과 Telegram에서 The Machine에 질문하기](ask-in-chat.md)를 확인하세요.

같은 위치의 **연결 해제**를 누르면 이전 봇으로 돌아가고 내 Machine에서 토큰이 삭제돼요.

## 연결 해제하기

- The Machine의 봇: 설정의 **알림**에서 Telegram 옆에 있는 **연결 해제**를 누르거나 봇에 /disconnect를 보내세요.
- 호스팅된 Machine에서 직접 만든 봇을 사용하는 경우: 설정 페이지에서 **Telegram 연결 해제**를 누르세요. 봇과 토큰이 Machine에서 삭제돼요.
- 내 컴퓨터에서 직접 만든 봇을 사용하는 경우: `assistant telegram off`. 봇 정보도 삭제하려면 `--remove-bot`를 추가하세요.

## Telegram에서 직접 만든 봇 삭제하기

@BotFather에게 메시지를 보내고 /deletebot을 전송한 다음 봇을 선택하세요.
