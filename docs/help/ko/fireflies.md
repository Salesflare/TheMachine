---
title: Fireflies
area: connections
summary: Fireflies가 녹음한 회의의 요약과 녹취록이에요. 읽기만 해요.
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## 읽는 내용

참석한 회의 중 Fireflies가 만든 요약과 녹취록을 읽어요. 연결할 때는 지난 7일간의 내용을 가져오고, 그다음부터는 새 내용이 생길 때마다 가져와요. Fireflies가 아직 요약 중인 회의는 요약이 끝난 뒤 가져와요.

가져온 내용은 캘린더에서 해당 회의에 추가돼요. Fireflies가 회의에 지정한 항목을 우선으로 하고, 그게 없으면 같은 Zoom 또는 Google Meet 링크가 있는 회의, 그다음으로는 같은 시간의 회의에 추가해요. Fireflies의 개요, 실행 항목, 키워드는 메모에, 발표자 정보가 포함된 녹취록은 녹취록에 추가하고 **Fireflies에서 가져옴**으로 표시해요. 직접 추가한 내용은 그대로 유지돼요.

회의가 끝나면 The Machine은 "자료를 보낼게요"처럼 약속한 내용, 결정한 내용, 아직 해야 할 일을 확인하고, 다음 단계가 명확한 경우에만 할 일을 만들어요. 회의 참석자는 이메일 주소를 기준으로 [Graph](graph.md)에 연결돼요.

## 할 수 있는 작업

Fireflies에서는 아무 작업도 하지 않아요. 읽기만 하며 회의를 수정하거나 공유하거나 삭제하지 않아요.

## 필요한 권한

Fireflies API 키가 필요해요. Fireflies에서 볼 수 있는 회의를 읽지만, 참석한 회의만 가져와요. Fireflies 무료 요금제는 하루에 API 요청을 500회까지 허용하므로 충분해요. The Machine은 15분마다 확인하고 회의마다 한 번씩 읽어요.

## 연결하기

1. Fireflies에서 **Integrations**, **Fireflies API**로 이동해 API 키를 복사해요.
2. 대시보드에서 **연결**, **회의**, Fireflies를 선택해요. 호스팅된 Machine의 설정 페이지(app.themachine.computer/setup)에서는 **More sources**, Fireflies를 선택해요. 내 컴퓨터에서는 `assistant connect fireflies`에서도 키를 입력하라는 안내가 나와요.
3. 키를 붙여 넣고 **업무** 또는 **개인**을 선택한 다음 **연결**을 눌러요.

키를 바로 확인하고 Fireflies 계정 주소를 연결 이름으로 표시해요. 나중에 Fireflies가 키를 거부하면 **연결**에서 Fireflies가 새 키를 요청해요. Fireflies가 한동안 바쁘거나 오프라인이면 자동으로 다시 시도해요.

## 연결 해제하기

- 대시보드에서 **연결**을 열고 Fireflies를 선택한 다음 **세부 정보**, **연결 해제**를 눌러요. 이미 가져온 내용은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 Fireflies 옆의 **삭제**를 눌러도 돼요.
