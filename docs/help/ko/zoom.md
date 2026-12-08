---
title: Zoom
area: connections
summary: 내가 주최한 회의의 AI Companion 요약과 녹취록, 내 메모를 읽어요. 읽기 전용이에요.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## 읽는 항목

내가 주최한 각 Zoom 회의의 AI Companion 요약과 Zoom에 녹취록이 있는 경우 해당 녹취록을 읽어요. 연결할 때는 지난 7일간의 항목을 읽고, 이후에는 새 항목이 생길 때마다 읽어요. 회의가 누구의 것인지 확인하기 위해 Zoom 이름과 이메일 주소도 읽어요.

요약을 보려면 유료 Zoom 요금제를 사용하고, 회의 중에 AI Companion을 켜 두어야 하며, 종단 간 암호화를 사용하지 않아야 해요.

다른 사람이 주최한 회의의 경우, Zoom은 내 Zoom 계정에 AI 메모(My Notes)를 보관해요. Zoom 로그인을 통해 My Notes 읽기를 허용하면 내 Machine이 캘린더에 있는 Zoom 회의의 메모를 읽어요. 다른 회사가 주최한 회의도 포함돼요.

메모가 준비되면 Zoom에서 이메일도 보내요. 이메일이 실제 Zoom에서 온 것으로 확인되고 요약이 포함되어 있으면 Zoom에 원본이 도착할 때까지 회의에 요약이 표시돼요. 이메일에 링크만 있으면 회의에 **Zoom의 메모**가 표시되고, 이를 누르면 Zoom에서 메모가 열려요.

## 메모를 사용하는 방법

각 요약을 캘린더의 회의와 연결해요. 회의의 **메모**에 요약을, **녹취록**에 녹취록을 표시하고, 각각 **Zoom에서** 가져온 항목으로 표시해 내가 추가한 내용과 구분해요. 내 Machine은 내가 맡은 다음 단계로 할 일을 만들어요. 직접 보내기 전까지는 아무것도 전송되지 않아요.

## 할 수 있는 작업

내 회의의 내용만 읽어요. Zoom에서 항목을 만들거나, 변경하거나, 삭제하지 않아요. Zoom 로그인 정보는 내 Machine에 보관돼요.

## 연결하기

호스팅된 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 열고 **추가 소스**로 이동해요.
2. Zoom을 열고 업무용 또는 개인용을 선택한 다음 **Zoom 연결**을 눌러요.
3. Zoom에 로그인하고 The Machine(Salesflare 제작)이 접근하도록 허용해요.

대시보드에서도 연결할 수 있어요. **연결**에서 **회의**를 열고 Zoom을 선택한 다음 **Zoom으로 로그인**을 눌러요. 완료하면 대시보드로 돌아와요.

내 컴퓨터에서 사용 중이라면 먼저 [계정에 페어링](friends.md#a-machine-on-your-own-computer)한 다음 **연결**을 열고 **회의**로 이동해요. Zoom을 선택하고 **Zoom으로 로그인**을 눌러요.

## 연결 해제하기

- 대시보드에서 **연결**을 열고 Zoom을 선택한 다음 **세부 정보**, **연결 해제**를 차례로 눌러요. 읽기가 중지돼요. 이미 가져온 항목은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 Zoom 옆의 **삭제**를 눌러도 돼요.

## Zoom에서 앱 삭제하기

marketplace.zoom.us에 로그인하고 Manage, Added Apps를 차례로 연 다음 The Machine을 삭제해요. 그러면 더 이상 어떤 항목도 읽을 수 없어요. 이미 가져온 항목은 직접 삭제할 때까지 내 Machine에 남아 있어요. 자세한 내용은 [취소 및 삭제](cancel-and-delete.md)를 참고하세요.
