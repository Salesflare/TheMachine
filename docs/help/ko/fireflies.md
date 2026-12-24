---
title: Fireflies
area: connections
summary: Fireflies가 녹음한 회의의 요약과 녹취록이에요. 읽기만 해요.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## 읽는 내용

참석한 회의 중 Fireflies가 요약한 내용을 읽어요. 연결할 때는 지난 7일간의 회의를 읽고, 그다음부터는 새 회의가 들어오는 대로 읽어요. Fireflies가 아직 요약 중인 회의는 요약이 끝나면 가져와요.

각 회의 내용은 캘린더에서 해당 회의에 추가돼요. Fireflies가 회의 이름을 지정했다면 그 회의에 추가하고, 그렇지 않으면 Zoom 또는 Google Meet 링크가 같은 회의, 그것도 없으면 시간이 같은 회의에 추가해요. Fireflies의 개요, 할 일, 키워드는 메모에, 발표자가 표시된 녹취록은 **녹취록**에 추가하고 **Fireflies에서**라고 표시해요. 직접 추가한 내용은 그대로 남아요.

회의가 끝나면 The Machine은 "자료를 보낼게요" 같은 약속이나 결정 사항, 아직 처리되지 않은 일을 확인하고, 분명한 다음 단계만 할 일로 만들어요. 회의 참석자는 이메일 주소를 기준으로 [Graph](graph.md)에 연결돼요.

## 할 수 있는 작업

Fireflies에서는 아무 작업도 하지 않아요. 읽기만 하며 회의를 변경하거나 공유하거나 삭제하지 않아요.

## 요청하는 권한

Fireflies API 키가 필요해요. Fireflies에서 볼 수 있는 회의를 읽지만, 참석한 회의만 가져와요. Fireflies 무료 요금제는 하루 API 요청 500회를 허용하는데, 충분해요. The Machine은 15분마다 확인하고 회의마다 한 번씩 읽어요.

## 연결하기

1. Fireflies에서 **Integrations**, **Fireflies API**를 열고 API 키를 복사해요.
2. 대시보드에서 **연결**, **회의**, Fireflies를 선택해요. 또는 호스팅된 Machine의 설정 페이지 app.themachine.computer/setup에서 **More sources**, Fireflies를 선택해요. 내 컴퓨터에서는 `assistant connect fireflies`에서도 키를 입력하라고 안내해요.
3. 키를 붙여 넣고 **업무** 또는 **개인**을 선택한 다음 **연결**을 눌러요.

키를 바로 확인하고 Fireflies 계정 이메일 주소를 연결 이름으로 사용해요. 나중에 Fireflies에서 키를 거부하면 **연결**에서 Fireflies를 열어 새 키를 입력하라는 안내가 표시돼요. Fireflies가 한동안 바쁘거나 오프라인이면 자동으로 다시 시도해요.

## 연결 해제하기

- 대시보드에서 **연결**을 열고 Fireflies를 선택한 다음 **세부 정보**, **연결 해제**를 선택해요. 이미 가져온 내용은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 Fireflies 옆의 **삭제**를 눌러도 돼요.
