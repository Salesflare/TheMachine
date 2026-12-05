---
title: The Machine: Tasks
area: connections
summary: 웹에서 Todoist, Microsoft To Do, Google Tasks의 할 일에 The Machine을 추가하는 브라우저 확장 프로그램이에요.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## 어떤 기능인가요?

웹에서 Todoist, Microsoft To Do, Google Tasks를 사용하면 할 일에 작은 버튼이 추가돼요.

- 내 Machine에 할 일로 등록된 작업에는 **The Machine**이 표시돼요. 이 버튼을 누르면 초안과 찾은 내용, **실행**이 있는 할 일이 열려요.
- 아직 할 일이 아닌 내 작업에는 **내 Machine에 맡기기**가 표시돼요. 내 Machine이 이 작업을 할 일로 가져와 마감이 있는 할 일처럼 준비해요.

아무것도 자동으로 전송되거나 실행되지 않아요. 내 Machine에서 각 단계를 직접 승인해야 해요.

열어 둔 작업에도 오른쪽 아래에 버튼이 표시돼요. Microsoft To Do에서는 이 버튼만 표시돼요.

연결한 작업 앱에서 사용할 수 있어요. [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) 또는 Google Tasks에서 사용할 수 있어요. 내 Machine이 아직 가져오지 않은 작업에는 버튼이 표시되지 않아요. 작업을 추가한 뒤 몇 분 후에 다시 시도해 보세요.

## 어떤 정보를 읽나요?

해당 페이지에 있는 작업의 ID와 열어 둔 작업의 주소만 읽어요. 작업 제목이나 메모, 페이지의 다른 정보는 읽지 않아요. ID는 내 Machine으로만 전송하고, 연결된 Machine 정보만 저장해요.

[브라우저 방문 기록](browser.md)과는 별개의 확장 프로그램이며, 브라우저 기록에 접근하지 않아요.

## 연결하기

1. Chrome 또는 Edge에 The Machine: Tasks를 설치해요. 설정 페이지가 열려요.
2. 같은 브라우저에서 내 Machine에 로그인해요.
3. 내 Machine의 주소를 입력하고 **연결**을 눌러요.

내 컴퓨터에서 실행하는 Machine에는 `https` 주소가 필요해요. 확장 프로그램을 연결할 때 해당 주소에 대한 접근 권한을 요청해요.

연결을 끊으려면 확장 프로그램의 설정 페이지에서 **연결 해제**를 누르거나 확장 프로그램을 삭제해요.

## 스토어에 등록되기 전

[GitHub](https://github.com/Salesflare/TheMachine/releases)의 최신 릴리스에서 `the-machine-tasks-extension-<version>.zip`를 다운로드하고 압축을 풀어요. `chrome://extensions`을 열어요. Edge에서는 `edge://extensions`를 열어요. 개발자 모드를 켜고, 압축해제된 확장 프로그램 로드를 클릭한 다음 압축을 푼 폴더를 선택해요.
