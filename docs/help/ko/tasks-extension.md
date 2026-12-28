---
title: The Machine: Tasks
area: connections
summary: 웹에서 Todoist, Microsoft To Do, Google Tasks의 할 일에 The Machine을 연결하는 브라우저 확장 프로그램이에요.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## 할 수 있는 일

웹에서 Todoist, Microsoft To Do, Google Tasks를 사용할 때 확장 프로그램은 내 Machine의 상태를 할 일 행의 날짜 옆과 열려 있는 할 일의 세부 정보에 표시해요.

- **초안 준비 완료**, **답변이 필요해요**, **상대방 답변 대기** 같은 상태가 표시돼요. 상태를 선택하면 목록을 나가지 않고 초안, 결과 또는 질문을 볼 수 있어요.
- 아직 할 일이 아닌 내 할 일에는 **The Machine에 전달하기**가 표시돼요. 내 Machine이 이 항목을 할 일로 가져와 마감일이 다가오는 할 일처럼 준비해요.

초안을 읽고, 필요하면 맨 아래까지 스크롤해야 **보내기**를 사용할 수 있어요. 표시되면 **실행**을 눌러 작업을 시작해요. **수정**을 누르면 내 Machine에서 할 일이 열려 질문에 답하고, 초안을 바꾸고, 더 넓은 화면이 필요한 단계를 확인할 수 있어요.

**미루기**를 눌러 다시 표시될 시점을 선택하거나, **필요 없음**을 눌러 무시할 수 있어요. **실행 취소**도 사용할 수 있어요. Escape를 누르거나 팝오버 바깥을 클릭하면 팝오버가 닫혀요.

연결되어 있는 동안 할 일의 메모에 표시된 **Open in The Machine** 줄 대신 상태가 표시돼요. 확장 프로그램이 없어도 링크를 누르면 할 일이 열려요. 이전에 저장된 내용은 동기화될 때 정리돼요. 직접 작성한 메모는 그대로 유지돼요.

연결한 할 일 앱인 [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) 또는 [Google Tasks](google-tasks.md)에서 사용할 수 있어요. 내 Machine이 아직 가져오지 않은 할 일에는 버튼이 표시되지 않아요. 할 일을 추가한 뒤 몇 분 후에 다시 시도해 보세요.

## 읽는 정보

확장 프로그램은 할 일 ID만 내 Machine으로 보내요. 페이지에 표시된 메모에서 링크와 이전 마커를 찾아 로컬에서 숨겨요. 해당 사이트에서 메모나 할 일 제목을 보내지 않으며, 내 Machine과의 연결 정보만 보관해요.

[브라우저 방문 기록](browser.md)과는 별도의 확장 프로그램이며, 방문 기록에 대한 접근 권한을 요청하지 않아요.

## 연결하기

1. Chrome 웹 스토어에서 [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)를 추가해요. Edge, Brave, Arc에서도 여기서 설치할 수 있어요. 확장 프로그램의 설정 페이지가 열려요.
2. 같은 브라우저에서 내 Machine에 로그인해요.
3. 내 Machine의 주소를 입력하고 **연결**을 눌러요.

내 컴퓨터에서 실행 중인 Machine에는 `https` 주소가 필요해요. 연결할 때 확장 프로그램에서 해당 주소에 대한 접근 권한을 요청해요.

연결을 끊으려면 확장 프로그램의 설정 페이지에서 **연결 해제**를 누르거나 확장 프로그램을 삭제해요.

스토어에 등록되기 전에 ZIP 파일에서 직접 설치했나요? 직접 설치한 버전을 삭제하고 스토어 버전을 추가해 주세요. 자동 업데이트는 스토어 버전에서만 제공돼요.
