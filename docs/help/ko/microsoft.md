---
title: Microsoft Outlook 및 캘린더
area: connections
summary: Microsoft 365 및 Outlook.com의 Outlook 메일과 회의를 연결해요. 승인한 후에만 이메일을 보내요.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## 읽는 항목

- **Outlook**: 모든 메일을 읽어요. 연결할 때는 최근 7일간의 메일을 읽고, 그다음부터는 새 메일을 모두 읽어요.
- **Outlook 캘린더**: 회의를 읽기 전용으로 확인해요.

새 메일은 보통 1분 안에 들어와요. Microsoft가 호스팅 서비스에 받은 편지함에 새 메일이 왔다고 알리고, 메일 내용은 보내지 않아요. 그러면 호스팅 서비스가 내 Machine에 메일을 확인하라고 알려요. 이 설정이 되어 있지 않으면 내 Machine이 5분마다 확인해요.

기타 메일과 뉴스레터는 먼저 보낸 사람, 제목, 몇 단어만 간단히 확인해요. 중요한 내용이면 전체 내용을 읽고 할 일로 만들 수 있어요.

이메일에 첨부된 PDF, Word, Excel, PowerPoint 파일의 텍스트도 지식으로 저장해요. 할 일로 만들지는 않아요. [이메일의 파일](gmail.md#files-in-your-email)을 참고하세요.

## 보낼 수 있는 항목 및 변경할 수 있는 항목

- 할 일에서 이메일을 보낼 수 있어요. 승인한 후에만 전송되며, 별칭이 아닌 메일함 자체 주소로 전송돼요.
- 답장은 답장 대상 이메일이 있는 Outlook 대화에 추가돼요.
- Outlook에서 답장을 확인하면 대화의 받은 편지함 메시지가 며칠 동안 미룬 폴더로 이동해요. 기본 기간은 3일이며, 할 일에 다른 기간이 지정되어 있으면 그 기간을 따라요. 기간이 지나거나 누군가 답장하면 받은 편지함으로 돌아오며, 마감일이 지나도록 미뤄져 있지 않아요.
- Outlook에서 확인하는 동안 할 일은 **내 확인**에 남아 있고 **전송 중…**으로 표시돼요. 이때는 답장을 수정할 수 없어요. Outlook에서 확인하지 못하면 대화는 이동하지 않고 경고가 **내 확인**에 남아 있어요. 다시 보내기 전에 Outlook을 확인하세요. 답장을 처리한 후 **완료로 표시**를 누르세요.

캘린더는 변경하지 않아요.

Gmail 이모지 반응은 이메일에 표시될 수 있어요. Outlook 연결로는 이메일에 반응을 보낼 수 없어요.

## 동료와 연락처의 사진

Microsoft에 조직의 기본 프로필 정보(이름, 이메일, 사진)와 Outlook 연락처도 읽도록 요청해요. 내 Machine은 Graph에 이미 있는 사람의 사진, 직함, 회사 정보에만 사용하며, 하루에 최대 200장의 사진을 확인해요. 사진이 없는 사람은 30일 후에 다시 확인해요.

동료 사진을 확인하려면 조직 관리자의 승인이 필요할 수 있어요. 승인하지 않아도 Outlook은 연결되지만 사진은 표시되지 않아요. 이 기능이 추가되기 전에 연결한 계정에는 할 일이 하나 생겨요. **다시 연결**을 누르거나 **필요 없음**을 눌러 할 일을 완전히 닫으세요. 개인 계정(Outlook.com, Hotmail)에는 동료가 없으므로 연락처 사진만 확인하는 할 일이 표시돼요.

## 연결하기

호스팅된 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 여세요.
2. **Microsoft 연결**을 누르고 로그인하세요.
3. Microsoft에서 관리자 승인을 요청하면 Microsoft 365 관리자에게 링크를 보내세요(**링크 복사**). 관리자가 승인하면 조직의 모든 사용자가 연결할 수 있어요. 관리자인 경우 **관리자예요: 지금 승인**을 누르세요.

대시보드에서도 연결할 수 있어요. **연결**, **이메일**을 차례로 열고 Outlook을 선택한 다음 **Microsoft로 로그인**을 누르세요. 관리자 링크는 버튼 바로 아래에 있어요.

내 컴퓨터에서는 [내 컴퓨터의 Machine](friends.md#a-machine-on-your-own-computer)을 계정에 페어링한 후 **연결**을 열고 **이메일**을 선택하세요. Outlook을 고른 다음 **Microsoft로 로그인**을 누르세요. 메일과 캘린더가 함께 연결돼요. Microsoft 로그인 후 대시보드의 **연결**로 돌아와요.

Microsoft Entra 앱을 직접 사용하는 IT 팀은 **내 앱 사용**을 열거나 `assistant connect outlook`을 실행하세요.

## 연결 해제하기

- 호스팅된 Machine에서는 설정 페이지에서 계정 옆의 **연결 해제**를 누르세요. 연결 페이지에서 **연결 해제 ↗**를 누르면 설정 페이지로 이동해요.
- 내 컴퓨터에서는 **연결**을 열고 계정을 선택한 다음 **세부 정보**, **연결 해제**를 차례로 누르세요.

## Microsoft에서 제거하기

Microsoft에서는 로그인을 취소할 수 없으므로 Microsoft에서도 제거하세요.

- 회사 또는 학교 계정: myapps.microsoft.com
- 개인 계정: account.live.com/consent/Manage
