---
title: The Machine: Tasks
area: connections
summary: 웹에서 Todoist, Microsoft To Do, Google Tasks의 할 일에 The Machine을 연결하는 브라우저 확장 프로그램이에요.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## 하는 일

웹의 Todoist, Microsoft To Do, Google Tasks에서 할 일에 작은 버튼을 추가해요.

- 내 Machine의 할 일인 작업에는 **The Machine** 버튼이 표시돼요. 누르면 해당 할 일과 초안, 찾은 내용, **실행**을 확인할 수 있어요.
- 아직 할 일이 아닌 내 작업에는 **The Machine에 맡기기** 버튼이 표시돼요. 내 Machine에서 이 작업을 할 일로 가져와, 마감이 있는 작업처럼 준비해요.

아무것도 자동으로 전송하거나 실행하지 않아요. 내 Machine에서 각 단계를 계속 승인해야 해요.

Microsoft To Do에서는 열어 둔 작업에만 버튼이 표시돼요.

연결한 할 일 앱에서 작동해요. [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) 또는 Google Tasks에서 사용할 수 있어요. 내 Machine에 아직 가져오지 않은 작업에는 버튼이 표시되지 않아요. 작업을 추가한 뒤 몇 분 후에 다시 확인해 보세요.

## 읽는 정보

해당 페이지에 있는 작업의 ID와 열어 둔 작업의 주소만 읽어요. 작업 제목이나 메모, 페이지의 다른 정보는 읽지 않아요. ID는 내 Machine으로만 보내고, 연결된 Machine 정보만 저장해요.

[브라우저 방문 기록](browser.md)과는 별도의 확장 프로그램이며, 방문 기록에 대한 접근 권한을 요청하지 않아요.

## 연결하기

1. Chrome 또는 Edge에 The Machine: Tasks를 설치해요. 설정 페이지가 열려요.
2. 같은 브라우저에서 내 Machine에 로그인해요.
3. 내 Machine의 주소를 입력하고 **연결**을 눌러요.

내 컴퓨터에서 실행하는 Machine은 `https` 주소가 필요해요. 연결할 때 확장 프로그램에서 해당 주소에 대한 접근 권한을 요청해요.

연결을 끊으려면 확장 프로그램의 설정 페이지에서 **연결 해제**를 누르거나 확장 프로그램을 삭제해요.

## 스토어에 등록되기 전 설치하기

[GitHub](https://github.com/Salesflare/TheMachine/releases)의 최신 릴리스에서 `the-machine-tasks-extension-<version>.zip`를 다운로드한 다음 압축을 풀어요. `chrome://extensions`을 열고(Edge에서는 `edge://extensions`), 개발자 모드를 켜고, 압축해제된 확장 프로그램을 로드를 클릭한 다음 압축을 푼 폴더를 선택해요.
