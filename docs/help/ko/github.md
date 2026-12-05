---
title: GitHub
area: connections
summary: 검토 요청, 멘션, 할당된 항목, 실패한 CI 실행을 확인해요. 확인을 눌러야 이슈를 등록해요.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: d58f37a28346ee35
---
## 읽는 정보

GitHub 알림을 확인해요. 검토 요청, 멘션, 할당된 항목, 답글, 실패한 CI 실행이 포함돼요. 알림을 읽음으로 표시하지는 않아요.

## 할 수 있는 일

읽기만 할 때는 GitHub의 내용을 변경하지 않아요. 이슈 등록처럼 할 일에 GitHub 단계가 포함되면 할 일에 표시되고, **확인**을 누르거나 채팅에서 해당 작업을 정확히 요청한 경우에만 실행돼요. 스크린샷은 내 Machine의 브라우저를 통해 들어와요. GitHub가 연결되어 있지 않으면 할 일에서 브라우저를 사용한다고 안내하고 **GitHub 연결**을 표시해요.

## 연결하기

호스팅된 Machine에서:

1. **연결**을 열고 **코드**를 선택한 다음 GitHub를 선택해요.
2. **업무** 또는 **개인**을 선택하고 **GitHub로 로그인**을 눌러요.
3. **GitHub 열기 ↗**를 누르고 표시된 코드를 입력한 다음 액세스를 허용해요. 자동으로 연결돼요.

app.themachine.computer/setup의 설정 페이지에서도 **더 많은 소스** 아래에서 같은 방식으로 로그인할 수 있어요.

내 컴퓨터에서:

1. **연결**을 열고 **코드**를 선택한 다음 GitHub를 선택해요.
2. 회사 계정이 있는 경우 **업무**를 선택하고, 그렇지 않으면 **개인**을 선택한 다음 **연결**을 눌러요.
3. 요청이 표시되면 **GitHub 열기 ↗**를 누르고 코드를 입력한 다음 액세스를 허용해요. 자동으로 연결돼요.

또는 `assistant connect github`을 실행하고 GitHub 로그인을 확인해요.

## 연결 해제하기

- **연결**을 열고 GitHub에서 **세부 정보**, **연결 해제**를 차례로 선택해요. 더 이상 정보를 읽지 않아요. 이미 가져온 내용은 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 GitHub 옆의 **삭제**를 눌러도 돼요.

## GitHub에서 제거하기

GitHub에서 Settings, Applications, Authorized OAuth Apps를 차례로 열고 GitHub CLI 액세스를 취소해요. 내 컴퓨터에서는 `gh auth logout`를 실행해도 로그아웃돼요.
