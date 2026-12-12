---
title: Microsoft Outlook 및 캘린더
area: connections
summary: Microsoft 365와 Outlook.com의 Outlook 메일과 회의를 연결해요. 이메일은 승인한 후에만 발송돼요.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## 읽는 항목

- **Outlook**: 모든 메일을 읽어요. 연결할 때는 최근 7일간의 메일을 읽고, 그 이후에는 새 메일을 모두 읽어요.
- **Outlook 캘린더**: 회의를 읽기만 해요.

새 메일은 보통 1분 안에 들어와요. Microsoft가 호스팅 서비스에 받은편지함에 새 메일이 있다는 사실만 알리고, 메일 내용은 보내지 않아요. 그러면 호스팅 서비스가 내 Machine에 확인을 요청해요. 이 설정이 되어 있지 않으면 내 Machine이 5분마다 확인해요.

기타 메일함과 뉴스레터는 먼저 보낸 사람, 제목, 몇 단어만 빠르게 확인해요. 중요한 메일은 전체 내용을 읽고 할 일이 될 수 있어요.

## 보내거나 변경할 수 있는 항목

- 할 일에서 이메일을 보낼 수 있어요. 승인한 후에만 발송돼요. 별칭이 아닌 메일함 자체 주소에서 발송돼요.
- 답장은 답장하려는 이메일의 Outlook 대화에 추가돼요.
- Outlook에서 답장을 확인하면 대화의 받은편지함 메시지가 며칠 동안 미루기 폴더로 이동해요. 할 일에 따로 적혀 있지 않으면 3일 동안 이동해요. 그 후 또는 누군가 답장하면 메시지가 돌아오며, 기한이 지나도록 계속 이동된 상태로 남아 있지 않아요.
- Outlook에서 확인하는 동안 할 일은 **내 확인**에 남고 **전송 중…**으로 표시돼요. 이때는 답장을 수정할 수 없어요. Outlook에서 확인할 수 없으면 대화는 이동하지 않고 경고는 **내 확인**에 남아요. 다시 보내기 전에 Outlook을 확인하세요. 답장이 처리되면 **완료로 표시**를 눌러요.

캘린더는 변경되지 않아요.

Gmail 이모지 반응이 이메일에 표시될 수 있어요. Outlook 연결로는 이메일에 반응을 보낼 수 없어요.

## 동료와 연락처 사진

Microsoft에 조직의 기본 프로필 정보(이름, 이메일, 사진)와 Outlook 연락처도 읽도록 요청해요. 내 Machine은 이미 내 Graph에 있는 사람의 사진, 직책, 회사 정보에만 이 정보를 사용하며, 하루에 사진을 최대 200장까지 확인해요. 사진이 없는 사람은 30일 후에 다시 확인해요.

동료 사진을 사용하려면 조직 관리자의 승인이 필요할 수 있어요. 승인하지 않아도 Outlook은 연결되지만 사진은 표시되지 않아요. 이 기능이 추가되기 전에 연결한 계정에는 할 일이 하나 표시돼요. **다시 연결**을 누르거나 **필요 없음**을 눌러 할 일을 닫으세요. 개인 계정(Outlook.com, Hotmail)에는 동료가 없으므로, 할 일에서 연락처 사진만 요청해요.

## 연결하기

호스팅된 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 열어요.
2. **Microsoft 연결**을 누르고 로그인해요.
3. Microsoft에서 관리자 승인을 요청하면 Microsoft 365 관리자에게 링크를 보내세요(**링크 복사**). 승인 후에는 조직의 모든 구성원이 연결할 수 있어요. 관리자라면 **관리자예요: 지금 승인하기**를 누르세요.

또는 대시보드에서 **연결**, **이메일**을 열고 Outlook을 선택한 다음 **Microsoft로 로그인**을 누르세요. 관리자 링크는 버튼 바로 아래에 있어요.

내 컴퓨터에서는 [계정과 페어링한 후](friends.md#a-machine-on-your-own-computer) **연결**을 열고 **이메일**을 선택한 다음 Outlook을 고르고 **Microsoft로 로그인**을 누르세요. 메일과 캘린더가 함께 연결돼요. Microsoft에 로그인한 후 대시보드의 **연결**로 돌아와요.

자체 Microsoft Entra 앱을 사용하는 IT 팀은 여기에서 **내 앱 사용**을 열거나 `assistant connect outlook`을 실행하세요.

## 연결 해제하기

- 호스팅된 Machine에서: 설정 페이지의 계정 옆에 있는 **연결 해제**를 누르세요. 연결 페이지의 **연결 해제 ↗**를 누르면 설정 페이지로 이동해요.
- 내 컴퓨터에서: **연결**을 열고 계정을 선택한 다음 **세부 정보**, **연결 해제**를 누르세요.

## Microsoft에서 앱 제거하기

Microsoft에서는 로그인을 취소할 수 없으므로, Microsoft에서도 앱을 제거하세요.

- 회사 또는 학교 계정: myapps.microsoft.com
- 개인 계정: account.live.com/consent/Manage
