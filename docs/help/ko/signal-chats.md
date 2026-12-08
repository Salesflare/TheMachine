---
title: Signal 채팅
area: connections
summary: 휴대폰에 연결된 기기로 읽는 Signal 채팅과 그룹이에요. 답장은 승인한 뒤에만 보내요.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## 읽는 내용

휴대폰에 연결된 기기로 Signal Desktop처럼 채팅과 그룹을 읽어요. Signal은 새로 연결한 기기에 이전 메시지를 제공하지 않으므로 연결한 시점부터 읽어요. 새 메시지는 약 15초 안에 내 Machine에 도착해요.

사진, 음성 메시지, 파일은 내용이 아니라 종류만 표시해요(예: "사진을 보냈어요"). 한 번 보기 미디어는 내용을 전혀 저장하지 않아요. 휴대폰에서 수정하거나 삭제한 내용이 그대로 반영되고, 사라지는 메시지는 타이머가 끝나면 내 Machine에서도 사라져요.

스토리, 반응, 통화, Note to Self는 건너뛰어요. 메시지는 읽음으로 표시되지 않아요.

## 보낼 수 있는 내용

이미 있는 채팅에 메시지를 보내요. 할 일에서 승인한 경우에만 보낼 수 있어요. 도움이 될 때는 답장에서 해당 메시지를 인용해요. 메시지는 한 번에 하나씩, 잠시 간격을 두고 보내요.

이메일로 할 일이 들어왔지만 Signal로 그 사람과 대화한다면, 할 일의 채팅에서 알려 주세요. 내 Machine이 기존 채팅을 찾아 초안을 Signal로 바꿔요. 검토한 뒤 보내면 돼요. 새 채팅은 만들지 않아요.

## 연결하기

1. 대시보드에서 **연결**을 열고 **채팅**을 선택한 다음 Signal 채팅을 선택해요.
2. 휴대폰에서 Signal을 열고 설정에서 **연결된 기기**, **새 기기 연결**을 차례로 선택한 다음 코드를 스캔해요.

스캔하려면 두 번째 화면이 필요해요. Signal은 QR 코드로만 기기를 연결할 수 있어요. 또는 터미널에서 `assistant connect signal`을 실행하고 표시되는 코드를 스캔해요.

내 Machine은 연결된 기기의 키를 자체적으로 보관해요. 키는 외부로 전송되지 않아요.

## 연결이 끊기면

비공식 Signal 클라이언트인 signal-cli를 사용해요. 내 Machine은 버전이 고정된 릴리스를 다운로드하고 체크섬을 확인한 다음 실행해요. Signal은 언제든 이 클라이언트를 더 이상 허용하지 않을 수 있어요.

- **Signal에서 이 Machine의 연결을 해제했어요**: 휴대폰에서 연결을 해제했거나 Signal이 연결을 종료했어요. **연결**에서 **다시 연결**을 누르고 새 코드를 스캔해요.
- **Signal용 The Machine 업데이트**: Signal에서 더 이상 이 Machine의 Signal 클라이언트를 허용하지 않아요. The Machine을 업데이트해요.

## 연결 해제하기

**연결**에서 Signal 채팅을 열고 **세부 정보**, **연결 해제**를 차례로 선택해요. 내 Machine에서 키와 Signal 관련 저장 내용을 삭제해요. 휴대폰에서도 연결을 해제해요. Signal에서 설정을 열고 **연결된 기기**를 선택한 다음 The Machine을 누르고 연결을 해제해요.
