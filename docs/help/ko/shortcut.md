---
title: Shortcut
area: connections
summary: 상태가 바뀐 스토리와 담당자, 마감일을 읽어요. 읽기만 해요.
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## 무엇을 읽나요

Shortcut 워크스페이스에서 상태가 바뀐 스토리와 담당자, 마감일을 읽어요.

## 무엇을 할 수 있나요

Shortcut에서 아무 작업도 하지 않아요. 읽기만 해요.

## 연결하기

1. 대시보드에서 **연결**, **프로젝트와 할 일**, Shortcut을 차례로 선택하세요. 호스팅된 Machine의 설정 페이지 app.themachine.computer/setup에서는 **더 많은 소스**, Shortcut을 선택하세요. 개인 컴퓨터에서는 먼저 계정을 연결하세요.
2. **Shortcut으로 로그인**을 누르고 읽기 권한을 허용하세요. Shortcut에는 읽기 권한만 요청해요.
3. The Machine으로 돌아오면 로그인 상태를 바로 확인하고, 어느 계정으로 어떤 워크스페이스에 연결했는지 보여 줘요.

Shortcut 워크스페이스가 여러 개 있나요? 먼저 Shortcut에서 원하는 워크스페이스로 전환하세요. 다른 워크스페이스에 연결하려면 Shortcut을 다시 추가하세요.

## 토큰 붙여 넣기

**또는 API 토큰을 붙여 넣으세요** 아래에서 **토큰 받기**를 누르세요. Shortcut에서 새 탭으로 API 토큰 페이지가 열려요. 토큰을 만든 다음 복사해 붙여 넣고 **연결**을 누르세요. 개인 컴퓨터에서도 `assistant connect shortcut`에서 토큰을 요청해요. 토큰을 사용하면 계정에 모든 권한으로 접근할 수 있지만, The Machine은 토큰으로 읽기만 해요.

## 연결 해제하기

- 대시보드에서 **연결**을 선택하고 Shortcut을 연 다음 **세부 정보**, **연결 해제**를 차례로 선택하세요. 이미 가져온 내용은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 Shortcut 옆의 **삭제**를 눌러도 돼요.

## Shortcut에서 액세스 취소하기

붙여 넣은 토큰은 API 토큰 페이지에서 삭제하세요. 로그인으로 연결했다면 여기서 연결을 해제하면 읽기가 모두 중단돼요.
