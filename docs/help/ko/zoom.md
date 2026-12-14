---
title: Zoom
area: connections
summary: 직접 주최한 회의의 AI Companion 요약과 녹취록, 내 메모를 읽어요. 읽기만 해요.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## 읽는 정보

직접 주최한 Zoom 회의의 AI Companion 요약과 Zoom에 녹취록이 있는 경우 해당 녹취록을 읽어요. 연결할 때는 지난 7일간의 회의를 읽고, 이후에는 새 회의가 들어올 때마다 읽어요. 어떤 회의가 내 회의인지 확인하기 위해 Zoom 이름과 이메일 주소도 읽어요.

요약을 보려면 유료 Zoom 요금제, 회의 중 AI Companion 활성화, 종단 간 암호화 미사용이 필요해요.

다른 사람이 주최한 회의의 경우, Zoom은 AI 메모(My Notes)를 내 Zoom 계정에 저장해요. Zoom 로그인에서 My Notes 읽기를 허용하면, 내 Machine은 캘린더에 있는 Zoom 회의의 메모를 읽어요. 다른 회사가 주최한 회의도 포함돼요.

메모가 준비되면 Zoom에서 이메일도 보내요. 해당 이메일이 Zoom에서 보낸 것으로 확인되고 요약이 포함되어 있으면, Zoom에 원본이 올라올 때까지 회의에 표시돼요. 이메일에 링크만 있으면 회의에 **Zoom의 메모**가 표시되고, 이 항목을 누르면 Zoom에서 메모가 열려요.

## 읽은 정보의 사용 방법

각 요약을 캘린더의 회의와 연결해요. 요약은 해당 회의의 **메모**에, 녹취록은 **녹취록**에 표시되고, 둘 다 **Zoom에서**로 표시돼 직접 추가한 내용과 함께 보여요. 내 Machine은 내가 해야 할 다음 단계로 할 일을 만들어요. 직접 보내기 전까지는 아무것도 전송되지 않아요.

## 할 수 있는 작업

내 회의만 읽고, 읽기만 해요. Zoom에서 항목을 만들거나 변경하거나 삭제하지 않아요. Zoom 로그인 정보는 내 Machine에 저장돼요.

## 연결하기

호스팅된 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 열고 **더 많은 소스**로 이동해요.
2. Zoom을 열고 업무용 또는 개인용을 선택한 다음 **Zoom 연결**을 눌러요.
3. Zoom에 로그인하고 The Machine(Salesflare 제작)이 접근하도록 허용해요.

대시보드에서도 연결할 수 있어요. **연결**, **회의**로 이동해 Zoom을 선택한 다음 **Zoom으로 로그인**을 눌러요. 완료하면 대시보드로 돌아와요.

내 컴퓨터에서는 먼저 [계정과 페어링](friends.md#a-machine-on-your-own-computer)한 다음 **연결**, **회의**를 열고 Zoom을 선택한 뒤 **Zoom으로 로그인**을 눌러요.

기존 Maton 연결은 계속 작동해요. 해당 연결을 열고 **Zoom으로 로그인**을 눌러요. 기록과 설정을 유지하려면 같은 Zoom 계정을 사용하세요.

## 연결 해제하기

- 대시보드에서 **연결**로 이동해 Zoom을 열고 **세부 정보**, **연결 해제**를 차례로 선택해요. 그러면 읽기가 중지돼요. 이미 가져온 내용은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 Zoom 옆의 **삭제**를 눌러도 돼요.

## Zoom에서 앱 삭제하기

marketplace.zoom.us에 로그인하고 Manage를 연 다음 Added Apps에서 The Machine을 삭제해요. 그러면 더 이상 아무것도 읽을 수 없어요. 이미 가져온 내용은 삭제하기 전까지 내 Machine에 남아요. 자세한 내용은 [취소 및 삭제](cancel-and-delete.md)를 참고하세요.
