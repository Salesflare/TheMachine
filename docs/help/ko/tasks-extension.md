---
title: The Machine: Tasks
area: connections
summary: 웹에서 Todoist, Microsoft To Do, Google Tasks의 작업에 The Machine을 추가하는 브라우저 확장 프로그램이에요.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## 주요 기능

웹에서 Todoist, Microsoft To Do, Google Tasks의 작업에 작은 버튼이 추가돼요.

- 내 Machine의 할 일인 작업에는 **The Machine**이 표시돼요. 누르면 초안, 발견한 내용, **실행**이 있는 할 일이 열려요.
- 아직 할 일이 아닌 내 작업에는 **The Machine에 맡기기**가 표시돼요. 내 Machine이 해당 작업을 할 일로 가져와 마감이 다가온 작업처럼 준비해요.

아무것도 자동으로 전송되거나 실행되지 않아요. 내 Machine에서 각 단계를 직접 승인해야 해요.

열어 둔 작업에도 오른쪽 아래에 버튼이 표시돼요. Microsoft To Do에서는 이 버튼만 표시돼요.

연결한 작업 앱인 [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) 또는 [Google Tasks](google-tasks.md)에서 작동해요. 내 Machine으로 아직 가져오지 않은 작업에는 버튼이 표시되지 않아요. 작업을 추가한 뒤 몇 분 후에 다시 확인해 보세요.

## 읽는 정보

해당 페이지에 있는 작업의 ID와 열어 둔 작업의 주소만 읽어요. 작업 제목이나 메모, 페이지의 다른 정보는 읽지 않아요. ID는 내 Machine에만 전송하고, 어떤 Machine에 연결되어 있는지만 저장해요.

[브라우저 방문 기록](browser.md)과는 별도의 확장 프로그램이며, 기록에 대한 접근 권한을 요청하지 않아요.

## 연결하기

1. Chrome 웹 스토어에서 [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)를 추가해요. Edge, Brave, Arc에서도 여기서 설치할 수 있어요. 설치하면 설정 페이지가 열려요.
2. 같은 브라우저에서 내 Machine에 로그인해요.
3. 내 Machine의 주소를 입력하고 **연결**을 눌러요.

내 컴퓨터에서 실행하는 Machine에는 `https` 주소가 필요해요. 연결할 때 확장 프로그램이 해당 주소에 대한 접근 권한을 요청해요.

연결을 중단하려면 확장 프로그램의 설정 페이지에서 **연결 해제**를 누르거나 확장 프로그램을 삭제하세요.

스토어에 등록되기 전에 ZIP 파일에서 직접 설치했나요? 기존 확장 프로그램을 삭제하고 스토어에서 다시 추가하세요. 스토어 버전만 자동으로 업데이트돼요.
