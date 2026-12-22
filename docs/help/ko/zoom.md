---
title: Zoom
area: connections
summary: 직접 주최한 회의의 AI Companion 요약과 녹취록, 내 메모를 읽어요. 읽기만 해요.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## 읽는 항목

직접 주최한 Zoom 회의의 AI Companion 요약과 Zoom에 녹취록이 있는 경우 해당 녹취록을 읽어요. 연결할 때는 최근 7일간의 회의 내용을 읽고, 이후에는 새 내용이 들어올 때마다 읽어요. 회의 주최자가 누구인지 확인하기 위해 Zoom 이름과 이메일도 읽어요.

요약을 사용하려면 유료 Zoom 요금제가 필요하고, 회의 중에 AI Companion이 켜져 있어야 하며, 종단 간 암호화가 적용되지 않아야 해요.

다른 사람이 주최한 회의의 AI 메모(My Notes)는 Zoom 계정에 저장돼요. Zoom 로그인에서 내 메모를 읽도록 허용하면, 내 Machine은 캘린더에 있는 Zoom 회의의 메모를 읽어요. 다른 회사에서 주최한 회의도 포함돼요.

메모가 준비되면 Zoom에서 이메일도 보내요. 이메일이 실제 Zoom에서 보낸 것으로 확인되고 요약이 포함돼 있으면, Zoom에 저장된 원본이 들어올 때까지 회의에 표시돼요. 이메일에 링크만 있으면 회의에 **Zoom의 메모**가 표시되고, 이 링크를 누르면 Zoom에서 메모가 열려요.

## 메모를 사용하는 방법

각 요약을 캘린더의 회의와 연결해요. 요약은 회의의 **메모**에, 녹취록은 **녹취록**에 표시되고, 둘 다 **Zoom에서** 가져온 항목으로 표시돼요. 직접 추가한 내용이 있으면 그 옆에 표시돼요. 내 Machine은 내 다음 할 일을 바탕으로 할 일을 만들어요. 직접 보내기 전까지는 아무것도 전송되지 않아요.

## 할 수 있는 작업

내 회의만 읽고, 읽기만 해요. Zoom에서 항목을 만들거나 변경하거나 삭제하지 않아요. Zoom 로그인 정보는 내 Machine에 저장돼요.

## 연결하기

호스팅된 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 열고 **추가 소스**로 이동해요.
2. Zoom을 열고 업무용 또는 개인용을 선택한 다음 **Zoom 연결**을 눌러요.
3. Zoom에 로그인하고 The Machine(Salesflare 제작)이 접근하도록 허용해요.

대시보드에서 연결할 수도 있어요. **연결**, **회의**로 이동해 Zoom을 선택하고 **Zoom으로 로그인**을 눌러요. 완료하면 대시보드로 돌아와요.

내 컴퓨터에서는 먼저 [계정과 페어링한 다음](friends.md#a-machine-on-your-own-computer) **연결**을 열고 **회의**로 이동해 Zoom을 선택한 뒤 **Zoom으로 로그인**을 눌러요.

기존 Maton 연결은 계속 사용할 수 있어요. 연결을 열고 **Zoom으로 로그인**을 누르세요. 기록과 설정을 유지하려면 같은 Zoom 계정을 사용하세요.

## 연결 해제하기

- 대시보드에서 **연결**을 열고 Zoom을 선택한 다음 **세부 정보**, **연결 해제**를 눌러요. 읽기가 중지돼요. 이미 가져온 내용은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 옆에 있는 **삭제**를 눌러도 돼요.

## Zoom에서 앱 삭제하기

marketplace.zoom.us에 로그인하고 Manage를 연 다음 Added Apps에서 The Machine을 삭제해요. 이제 아무것도 읽을 수 없어요. 이미 가져온 내용은 삭제할 때까지 내 Machine에 남아 있어요. [취소 및 삭제](cancel-and-delete.md)를 참고하세요.
