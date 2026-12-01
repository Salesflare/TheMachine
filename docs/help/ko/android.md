---
title: Android 알림
area: connections
summary: The Machine 앱으로 Android 휴대전화의 알림과 통화를 받아요. 읽기만 해요.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## 읽는 항목

The Machine 앱을 통해 Android 휴대전화의 알림을 받아요. 일회용 코드는 들어오지 않고, 음악처럼 계속 표시되는 알림도 들어오지 않아요. 내 Machine이 자체 연결로 이미 읽는 앱의 새 메일 및 채팅 알림도 들어오지 않아요. 예를 들면 Gmail, Slack, Signal이 있어요. 단, 해당 연결이 정상 작동하는 동안에만 제외돼요. 이러한 앱의 통화, 알림, 일정은 계속 들어와요.

Gmail이나 Slack처럼 계정이 여러 개인 앱에서는 알림의 계정 줄에 해당 계정의 주소나 워크스페이스가 정확히 표시된 경우에만 연결된 계정의 알림이 제외돼요. 연결이 없거나 연결에 문제가 있는 동안에는 알림이 들어와요. 이미 들어온 알림은 그대로 남아요.

WhatsApp, Teams, LinkedIn, X, Salesflare, Google Calendar 등 다른 앱의 알림은 항상 들어와요. 이러한 서비스는 연결로 알림 내용의 일부만 읽을 수 있거나 알림이 어느 계정에 관한 것인지 확인할 수 없기 때문이에요. OpenClaw 앱을 사용하면 WhatsApp, Telegram, Signal, Discord 알림은 들어오지 않아요.

### 통화

The Machine 앱은 수신, 발신, 부재중, 거절한 통화도 가져올 수 있어요. 전화번호와 국가, 발신자가 번호를 숨겼는지 여부, 휴대전화에 표시되는 연락처 이름, 통화 시간과 길이, 기본 전화 앱이 아닌 경우 통화에 사용한 앱을 가져와요.

통화는 알림과 별개의 연결이에요. 앱에서 **연결**을 열고 **기타**를 선택한 다음 Android 통화를 선택하고 **통화 기록 접근 허용**을 눌러요. 앱에서 정보가 어디로 전송되는지 안내한 다음 Android에서 통화 기록 접근을 요청해요. 통화만 보내는 휴대전화에서는 알림이 꺼진 것으로 표시되며, 내 Machine에서 알림을 켜도록 요청하지 않아요.

최근 30일간의 통화 내역을 먼저 가져온 뒤 새 통화를 백그라운드에서 가져와요. 통화는 타임라인에 표시되고 전화번호로 사람과 연결돼요. 통화는 내 Machine으로만 전송되며, Network에는 절대 전송되지 않아요.

중지하려면 Android 설정에서 The Machine 앱의 통화 기록 접근을 끄거나 휴대전화를 삭제해요. 이미 들어온 통화는 그대로 남아요.

## 할 수 있는 작업

휴대전화에서 아무 작업도 하지 않아요. 알림을 읽기만 하고, 허용하면 통화도 읽어요.

## 연결하기

1. Google Play에서 The Machine 앱을 설치하고 로그인해요.
2. 앱에서 **연결**을 열고 **기타**를 선택한 다음 Android 알림을 선택하고 **알림 접근 허용**을 눌러요.
3. Android의 알림 접근 화면에서 The Machine을 켠 다음 앱으로 돌아와요. 페이지에 연결됨이라고 표시돼요.

알림은 도착하는 대로 들어와요. 휴대전화가 오프라인이면 앱에서 알림을 보관했다가 나중에 보내요. 카드 이름에는 휴대전화 모델이 표시되고, 휴대전화에서 처음 데이터를 보내기 전까지 휴대전화 연결 대기 중이라고 표시돼요.

### 또는 OpenClaw 앱 사용하기

호스팅된 Machine에서:

1. 휴대전화의 Google Play에서 OpenClaw를 설치해요.
2. 대시보드에서 **연결**을 열고 **기타**를 선택한 다음 Android 알림을 선택해요. **대신 OpenClaw 앱을 사용해요**를 누른 다음 **설정 코드 표시**를 눌러요.
3. OpenClaw 앱에서 Gateway를 추가하고 코드를 스캔해요. 대시보드로 돌아와 **승인**을 눌러요.
4. 앱에서 요청하면 알림 접근을 허용해요. 그런 다음 앱 설정에서 알림 이벤트 전달을 켜요. 그래야 10분마다 확인할 때만이 아니라 알림이 도착하는 대로 받을 수 있어요.

내 컴퓨터에서는 OpenClaw 앱에서 휴대전화를 페어링한 다음 `assistant connect android`을 실행해요.

## 휴대전화 삭제하기

대시보드에서 **연결**을 열고 Android를 선택한 다음 휴대전화 옆의 **삭제**를 눌러요. 즉시 전송이 중단되고, 이미 전송됐지만 아직 읽지 않은 항목도 삭제돼요. 이미 가져온 항목은 그대로 남아요.

## 휴대전화가 연결되지 않음

휴대전화에서 The Machine 앱을 열어요. 카드에 알림 접근이 꺼져 있다고 표시되면 앱에서 **알림 접근 허용**을 다시 눌러요.

OpenClaw 앱으로 페어링한 휴대전화라면 휴대전화에서 OpenClaw 앱을 열어요. 새 휴대전화는 먼저 페어링해야 해요.

- 호스팅된 Machine에서: **설정 코드 표시**를 누른 다음 연결하기의 안내에 따라 OpenClaw 앱에서 코드를 스캔해요.
- 내 컴퓨터에서: 터미널에서 `openclaw qr`를 실행한 다음 OpenClaw 앱에서 코드를 스캔해요.

## 연결 삭제하기

- 대시보드에서 **연결**을 열고 Android를 선택한 다음 **세부 정보**, **연결 해제**를 차례로 눌러요. 모든 휴대전화의 전송이 중단돼요.
- 호스팅된 Machine에서는 설정 페이지에서 휴대전화 옆의 **삭제**를 눌러도 돼요.

## 휴대전화에서 연결 삭제하기

Android 설정에서 The Machine 앱의 알림 접근을 끄거나 OpenClaw 앱의 알림 접근을 끄거나 OpenClaw 앱에서 휴대전화 페어링을 해제해요. 통화의 경우 The Machine 앱의 통화 기록 접근을 꺼요.
