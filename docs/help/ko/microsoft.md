---
title: Microsoft Outlook 및 캘린더
area: connections
summary: Microsoft 365 및 Outlook.com용 Outlook 메일과 회의예요. 승인한 뒤에만 이메일을 보내요.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## 읽는 항목

- **Outlook**: 모든 메일을 읽어요. 연결할 때는 최근 7일간의 메일을 읽고, 이후에는 새 메일을 모두 읽어요.
- **Outlook 캘린더**: 회의를 읽기만 해요.

새 메일은 보통 1분 안에 들어와요. Microsoft는 받은 편지함에 새 메일이 있다고 메일 내용 없이 호스팅 서비스에 알리고, 호스팅 서비스는 내 Machine에 확인하라고 알려요. 이 알림이 설정되어 있지 않으면 내 Machine이 5분마다 확인해요.

기타 폴더의 메일과 뉴스레터는 먼저 발신자, 제목, 몇 단어만 빠르게 확인해요. 중요한 메일은 전체 내용을 읽고 할 일이 될 수 있어요.

## 보낼 수 있는 항목 및 변경 사항

- 할 일에서 이메일을 보내요. 승인한 뒤에만 보내며, 별칭이 아닌 메일함 자체의 주소로 발송해요.
- 답장은 해당 이메일이 포함된 Outlook 대화에 들어가요.
- 답장을 보내면 해당 대화의 메일이 Outlook의 미뤄 둔 폴더로 며칠간 이동해요. 할 일에 별도 기간이 없으면 3일 후 받은 편지함으로 돌아오고, 누군가 답장하면 더 일찍 돌아와요. 할 일의 기한이 지나도록 메일이 계속 이동된 상태로 남지는 않아요. 보내기 전에 검토 화면에 이 내용이 표시돼요.

캘린더는 변경하지 않아요.

## 동료 및 연락처 사진

Microsoft에 조직 내 기본 프로필 정보(이름, 이메일, 사진)와 Outlook 연락처를 읽도록 요청해요. 내 Machine은 이미 내 Graph에 있는 사람의 사진, 직책, 회사 정보에만 이를 사용하고, 하루에 사진을 최대 200장까지 확인해요. 사진이 없는 사람은 30일 후에 다시 확인해요.

동료 사진을 사용하려면 조직 관리자의 승인이 필요할 수 있어요. 승인을 받지 않아도 Outlook은 연결되지만 사진은 표시되지 않아요. 이전에 연결한 계정에는 할 일이 하나 생겨요. **다시 연결**을 누르거나, 완전히 닫으려면 **필요 없음**을 눌러요. 개인 계정(Outlook.com, Hotmail)에는 동료가 없으므로 연락처 사진에 관한 할 일만 표시돼요.

## 연결하기

호스팅 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 열어요.
2. **Microsoft 연결**을 누르고 로그인해요.
3. Microsoft에서 관리자 승인을 요청하면 Microsoft 365 관리자에게 링크를 보내요(**링크 복사**). 승인되면 조직의 모든 구성원이 연결할 수 있어요. 관리자라면 **관리자예요: 지금 승인하기**를 눌러요.

또는 대시보드에서 **연결**, **이메일**을 차례로 열고 Outlook을 선택한 다음 **Microsoft로 로그인**을 눌러요. 관리자 링크는 버튼 바로 아래에 있어요.

내 컴퓨터에서는 계정과 [페어링한 후](friends.md#a-machine-on-your-own-computer) **연결**을 열고 **이메일**을 선택한 다음 Outlook을 골라 **Microsoft로 로그인**을 눌러요. 메일과 캘린더가 함께 연결돼요. Microsoft 로그인을 마치면 대시보드의 **연결**로 돌아와요.

자체 Microsoft Entra 앱을 사용하는 IT 팀은 여기서 **내 앱 사용**을 열거나 `assistant connect outlook`을 실행해요.

## 연결 해제하기

- 호스팅 Machine에서: 설정 페이지의 계정 옆에 있는 **연결 해제**를 눌러요. 연결 페이지에서 **연결 해제 ↗**를 누르면 설정 페이지로 이동해요.
- 내 컴퓨터에서: **연결**을 열고 계정을 선택한 다음 **세부 정보**, **연결 해제**를 차례로 눌러요.

## Microsoft에서 앱 제거하기

Microsoft에서는 로그인을 취소할 수 없으므로 Microsoft에서도 앱을 제거해요.

- 회사 또는 학교 계정: myapps.microsoft.com
- 개인 계정: account.live.com/consent/Manage
