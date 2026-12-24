---
title: Granola
area: connections
summary: Granola 회의 메모와 녹취록을 읽어요.
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## 무엇을 읽나요

참석한 회의의 Granola 메모와 녹취록을 읽어요. 연결할 때는 최근 7일간의 내용을 가져오고, 그 뒤로는 새 내용이 생길 때마다 가져와요. 아직 작성 중인 메모는 Granola에서 작성이 끝난 뒤에 가져와요.

가져온 내용은 캘린더에서 Granola가 이름을 지정한 회의에 연결돼요. 이름이 지정되지 않은 경우에는 같은 시간대의 회의에 연결돼요. Granola 메모는 메모 아래에, 녹취록은 녹취록 아래에 표시되며, **Granola에서**로 표시돼요. 직접 추가한 내용은 그대로 남아요.

회의에서 약속하거나 결정한 내용, 아직 처리하지 않은 일을 읽어요. 예를 들어 “자료를 보낼게요” 같은 내용이에요. 명확한 다음 단계만 할 일로 만들어요. 회의 참석자는 이메일 주소를 기준으로 [Graph](graph.md)에 연결돼요.

## 무엇을 할 수 있나요

Granola에서는 아무 작업도 하지 않아요. 메모를 수정하거나 공유하거나 삭제하지 않고, 읽기만 해요.

## 무엇이 필요한가요

Granola 개인 API 키가 필요해요. Granola의 Business 및 Enterprise 요금제에서 API 키를 사용할 수 있어요. 이 키로 Granola에서 보는 것처럼 내 메모와 공유받은 메모를 읽어요.

## 연결하기

1. Granola 데스크톱 앱에서 **설정**, **커넥터**, **API 키**를 선택해요. Personal notes access 권한으로 키를 만든 다음 복사해요.
2. 대시보드에서 **연결**, **회의**, Granola를 선택해요. 호스팅된 Machine의 설정 페이지(app.themachine.computer/setup)에서는 **더 많은 소스**, Granola를 선택해요. 내 컴퓨터에서는 `assistant connect granola`에서도 키를 요청해요.
3. 키를 붙여 넣고 **업무** 또는 **개인**을 선택한 다음 **연결**을 눌러요.

키는 바로 확인돼요. 나중에 Granola에서 키를 더 이상 허용하지 않으면 **연결**에서 Granola를 열어 새 키를 입력하라는 메시지가 표시돼요.

## 연결 해제하기

- 대시보드에서 **연결**을 열고 Granola를 선택한 다음 **세부 정보**, **연결 해제**를 선택해요. 이미 가져온 내용은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 Granola 옆의 **삭제**를 눌러도 돼요.

## Granola에서 키 해지하기

Granola 데스크톱 앱에서 **설정**, **커넥터**, **API 키**를 선택한 다음 키를 삭제해요.
