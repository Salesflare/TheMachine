---
title: The Machine: Tasks
area: connections
summary: 웹에서 Todoist, Microsoft To Do, Google Tasks의 할 일에 The Machine을 표시하는 브라우저 확장 프로그램이에요.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## 기능

웹에서 Todoist, Microsoft To Do, Google Tasks를 사용할 때, 확장 프로그램은 할 일 행의 날짜 옆과 할 일을 열었을 때 표시되는 세부 정보에 내 Machine의 상태를 보여 줘요.

- **초안 준비 완료**, **답변이 필요해요**, **상대방 답변 대기** 같은 상태가 표시돼요. 상태를 선택하면 목록을 벗어나지 않고 초안, 결과 또는 질문을 확인할 수 있어요.
- 아직 할 일로 등록되지 않은 내 작업에는 **The Machine에 전달하기**가 표시돼요. 내 Machine이 해당 작업을 할 일로 가져와 마감일이 된 할 일처럼 준비해요.

초안을 읽고, 필요한 경우 끝까지 스크롤하면 **보내기**를 사용할 수 있어요. 제안이 표시되면 **실행**을 눌러 작업을 시작하세요. **수정**을 누르면 내 Machine에서 할 일이 열려 질문에 답하고, 초안을 바꾸고, 더 넓은 화면에서 검토해야 하는 단계를 확인할 수 있어요.

**미루기**를 눌러 다시 표시될 시점을 정하거나, **필요 없음**을 눌러 무시할 수 있어요. **실행 취소**도 사용할 수 있어요. 팝오버를 닫으려면 Escape 키를 누르거나 바깥을 클릭하세요.

연결되어 있으면 할 일의 메모에 있는 **The Machine에서 열기** 문구가 상태로 바뀌어요. 확장 프로그램이 없어도 링크를 누르면 할 일이 열려요. 동기화할 때 이전 문구는 정리되고, 직접 작성한 메모는 그대로 남아요.

연결한 할 일 앱에서 사용할 수 있어요: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) 또는 [Google Tasks](google-tasks.md). 내 Machine이 아직 가져오지 않은 할 일에는 버튼이 표시되지 않아요. 추가하고 몇 분 뒤에 다시 시도해 보세요.

## 읽는 정보

확장 프로그램은 할 일 ID만 내 Machine으로 보내요. 페이지에 표시된 메모에서 링크와 이전 표시 문구를 찾아 로컬에서 숨겨요. 해당 사이트의 메모나 할 일 제목은 보내지 않고, 내 Machine과의 연결 정보만 저장해요.

[브라우저 방문 기록](browser.md)과는 별도의 확장 프로그램이며, 인터넷 사용 기록에 대한 접근 권한을 요청하지 않아요.

## 연결하기

1. Chrome 웹 스토어에서 [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)를 추가하세요. Edge, Brave, Arc에서도 여기서 설치할 수 있어요. 그러면 설정 페이지가 열려요.
2. 같은 브라우저에서 내 Machine에 로그인하세요.
3. 내 Machine 주소를 입력하고 **연결**을 누르세요.

내 컴퓨터에서 실행하는 Machine에는 `https` 주소가 필요해요. 연결할 때 확장 프로그램이 해당 주소에 대한 접근 권한을 요청해요.

연결을 끊으려면 확장 프로그램 설정 페이지에서 **연결 해제**를 누르거나 확장 프로그램을 삭제하세요.

스토어에 등록되기 전에 zip 파일에서 직접 설치했나요? 기존 버전을 삭제하고 스토어에서 설치하세요. 자동 업데이트는 스토어 버전에서만 제공돼요.
