---
title: The Machine: Tasks
area: connections
summary: 웹에서 Todoist, Microsoft To Do, Google Tasks의 할 일에 내 Machine을 연결해 주는 브라우저 확장 프로그램이에요.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## 할 수 있는 일

웹에서 Todoist, Microsoft To Do, Google Tasks를 사용할 때 할 일에 작은 버튼이 추가돼요.

- 내 Machine의 할 일인 항목에는 **The Machine** 버튼이 표시돼요. 누르면 초안, 찾은 내용, **실행**이 표시된 해당 할 일이 열려요.
- 아직 할 일이 아닌 내 할 일에는 **내 Machine에 넘기기** 버튼이 표시돼요. 내 Machine이 이 항목을 할 일로 가져와 준비해요. 마감이 다가오는 할 일과 같은 방식이에요.

아무것도 자동으로 전송하거나 실행하지 않아요. 내 Machine에서 각 단계를 계속 승인해야 해요.

열어 둔 할 일의 오른쪽 아래에도 버튼이 표시돼요. Microsoft To Do에서는 이 버튼만 표시돼요.

연결한 할 일 앱인 [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) 또는 Google Tasks에서 작동해요. 내 Machine이 아직 가져오지 않은 할 일에는 버튼이 표시되지 않아요. 할 일을 추가한 뒤 몇 분 후에 다시 확인해 보세요.

## 읽는 정보

해당 페이지에 있는 할 일의 ID와 열어 둔 할 일의 주소만 읽어요. 할 일 제목이나 메모, 페이지의 다른 내용은 전혀 읽지 않아요. ID는 내 Machine에만 전송하고, 어떤 Machine에 연결했는지만 저장해요.

[브라우저 기록](browser.md) 확장 프로그램과는 별개이며, 인터넷 사용 기록에 대한 접근 권한을 요청하지 않아요.

## 연결하기

1. Chrome 웹 스토어에서 [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)를 추가해요. Edge, Brave, Arc에서도 이 스토어를 통해 설치할 수 있어요. 그러면 설정 페이지가 열려요.
2. 같은 브라우저에서 내 Machine에 로그인해요.
3. 내 Machine 주소를 입력하고 **연결**을 눌러요.

내 컴퓨터에서 실행하는 Machine에는 `https` 주소가 필요해요. 연결할 때 확장 프로그램이 해당 주소에 대한 접근 권한을 요청해요.

연결을 중단하려면 확장 프로그램의 설정 페이지에서 **연결 해제**를 누르거나 확장 프로그램을 삭제해요.

스토어에 등록되기 전에 ZIP 파일에서 직접 설치했나요? 직접 설치한 버전을 삭제하고 스토어에서 추가해 주세요. 스토어에서 설치한 버전만 자동으로 업데이트돼요.
