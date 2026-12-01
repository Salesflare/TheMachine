---
title: Android 알림
area: connections
summary: The Machine 앱을 통해 Android 휴대전화의 알림과 통화를 확인해요. 읽기만 해요.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## 읽는 항목

The Machine 앱을 통해 Android 휴대전화의 알림을 확인해요. 일회용 코드나 음악처럼 계속 표시되는 알림은 들어오지 않아요. Gmail, Slack, Signal처럼 내 Machine이 자체 연결을 통해 이미 읽는 앱의 새 메일 및 채팅 알림도 해당 연결이 작동하는 동안에는 들어오지 않아요. 해당 앱의 통화, 알림, 일정은 계속 들어와요.

Gmail이나 Slack처럼 계정이 여러 개인 앱에서는 알림의 계정란에 해당 계정의 주소나 워크스페이스가 정확히 표시된 경우에만 연결된 계정의 알림이 들어오지 않아요. 연결이 없거나 문제가 생기면 알림이 들어와요. 이미 들어온 알림은 그대로 남아요.

연결에서 알림의 일부만 읽거나 알림이 어느 계정에 해당하는지 알 수 없는 다른 앱의 알림은 항상 들어와요. 여기에는 WhatsApp, Teams, LinkedIn, X, Salesflare, Google Calendar가 포함돼요. OpenClaw 앱을 통해 연결하면 WhatsApp, Telegram, Signal, Discord 알림은 들어오지 않아요.

### 통화

The Machine 앱은 수신, 발신, 부재중, 거절한 통화도 가져올 수 있어요. 전화번호와 국가, 발신번호 표시 여부, 휴대전화에 표시되는 연락처 이름, 통화 시간과 길이, 기본 전화 앱이 아닌 경우 통화에 사용한 앱을 가져와요. 알림 접근을 허용한 뒤 앱에서 한 번 요청하고, Android에서 통화 기록 접근을 허용하라는 메시지가 표시돼요.

최근 30일간의 통화를 먼저 가져온 다음, 새 통화를 백그라운드에서 가져와요. 통화는 타임라인에 표시되고 전화번호를 기준으로 사람과 연결돼요. 통화 정보는 내 Machine에만 전송되며 Network에는 전송되지 않아요.

중지하려면 Android 설정에서 The Machine 앱의 통화 기록 접근을 끄거나 휴대전화를 삭제해요. 이미 가져온 통화는 그대로 남아요.

## 할 수 있는 작업

휴대전화에서 아무 작업도 하지 않아요. 알림을 읽기만 하고, 허용한 경우에만 통화를 읽어요.

## 연결하기

1. Google Play에서 The Machine 앱을 설치하고 로그인해요.
2. 앱에서 **연결**을 열고 **기타**를 선택한 다음 Android 알림을 골라 **알림 접근 허용**을 눌러요.
3. Android의 알림 접근 화면에서 The Machine을 켠 다음 앱으로 돌아와요.

이제 알림이 도착하는 대로 들어와요. 휴대전화가 오프라인이면 앱에서 알림을 보관했다가 나중에 전송해요.

### OpenClaw 앱으로 연결하기

호스팅된 Machine에서:

1. 휴대전화의 Google Play에서 OpenClaw를 설치해요.
2. 대시보드에서 **연결**을 열고 **기타**를 선택한 다음 Android 알림을 골라 **대신 OpenClaw 앱을 사용해요**를 누르고 **설정 코드 표시**를 눌러요.
3. OpenClaw 앱에서 Gateway를 추가하고 코드를 스캔해요. 대시보드로 돌아와 **승인**을 눌러요.
4. 앱에서 요청하면 알림 접근을 허용해요. 그런 다음 앱 설정에서 알림 이벤트 전달을 켜면 알림이 10분마다 확인될 때만이 아니라 도착하는 대로 들어와요.

컴퓨터에서 휴대전화를 OpenClaw 앱과 페어링한 다음 `assistant connect android`을 실행해요.

## 휴대전화 삭제하기

대시보드에서 **연결**을 열고 Android를 선택한 다음 휴대전화 옆의 **삭제**를 눌러요. 전송이 즉시 중지되고, 이미 전송했지만 아직 읽지 않은 내용도 삭제돼요. 이미 가져온 내용은 그대로 남아요.

## 휴대전화가 연결되지 않음

휴대전화에서 The Machine 앱을 열어요. 카드에 알림 접근이 꺼져 있다고 표시되면 앱에서 **알림 접근 허용**을 다시 눌러요.

OpenClaw 앱으로 페어링한 휴대전화라면 OpenClaw 앱을 열어요. 새 휴대전화는 먼저 페어링해야 해요.

- 호스팅된 Machine: **설정 코드 표시**를 누르고 연결하기 단계와 같이 OpenClaw 앱에서 코드를 스캔해요.
- 컴퓨터에서 직접 설정하는 경우: 터미널에서 `openclaw qr`를 실행한 다음 OpenClaw 앱에서 코드를 스캔해요.

## 연결 해제하기

- 대시보드에서 **연결**을 열고 Android를 선택한 다음 **세부 정보**, **연결 해제**를 차례로 눌러요. 모든 휴대전화에서 전송이 중지돼요.
- 호스팅된 Machine에서는 설정 페이지에서 해당 휴대전화 옆의 **삭제**를 눌러도 돼요.

## 휴대전화에서 연결 해제하기

Android 설정에서 The Machine 앱의 알림 접근을 끄거나 OpenClaw 앱의 알림 접근을 끄거나 OpenClaw 앱에서 휴대전화의 페어링을 해제해요. 통화의 경우 The Machine 앱의 통화 기록 접근을 꺼요.
