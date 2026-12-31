---
title: Microsoft Outlook 및 캘린더
area: connections
summary: Microsoft 365 및 Outlook.com용 Outlook 메일과 회의예요. 승인한 후에만 이메일을 보내요.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b300978d022b8565
---
## 읽는 항목

- **Outlook**: 연결할 때 최근 7일간의 메일을 읽고, 이후에는 새로 도착하는 메일을 모두 읽어요.
- **Outlook 캘린더**: 회의를 읽기만 해요.

새 메일은 보통 1분 안에 도착해요. Microsoft가 메일 내용은 보내지 않고 호스팅 서비스에 받은 편지함에 새 메일이 있다고 알리면, 호스팅 서비스가 내 Machine에 확인하라고 알려요. 이 기능이 설정되어 있지 않으면 내 Machine이 5분마다 확인해요.

기타 메일과 뉴스레터는 먼저 보낸 사람, 제목, 몇 단어만 빠르게 확인해요. 중요한 메일은 전체 내용을 읽고 할 일로 만들 수 있어요.

이메일에 첨부된 PDF, Word, Excel, PowerPoint 파일의 텍스트도 지식으로 저장해요. 할 일로 만들지는 않아요. [이메일의 파일](gmail.md#files-in-your-email)을 참고하세요.

## 보낼 수 있는 항목 및 변경할 수 있는 항목

- 할 일에서 이메일을 보낼 수 있어요. 승인한 후에만 전송돼요. 별칭이 아닌 메일함 자체의 주소로 보내요.
- 답장은 답장 대상 이메일이 있는 Outlook 대화에 들어가요.
- 파일을 함께 보낼 수 있고, 전체 용량은 최대 18 MB예요. 파일 하나라도 첨부할 수 없으면 아무것도 보내지 않아요.
- Outlook에서 답장을 확인하면 해당 대화의 받은 편지함 메시지가 며칠 동안 미룬 편지함으로 이동해요. 기본은 3일이며, 할 일에 다른 기간이 지정되어 있으면 그 기간을 따릅니다. 기간이 지나거나 누군가 답장하면 받은 편지함으로 돌아오며, 기한이 지나도록 미뤄진 상태로 남아 있지 않아요.
- Outlook에서 확인하는 동안 할 일은 **내 확인**에 남아 있고 **전송 중…**으로 표시돼요. 이때는 답장을 수정할 수 없어요. Outlook에서 확인하지 못하면 대화는 이동하지 않고, 경고는 **내 확인**에 남아요. 다시 보내기 전에 Outlook에서 확인하세요. 답장을 처리한 후 **완료로 표시**를 누르세요.

캘린더는 변경하지 않아요.

Gmail 이모지 반응은 이메일에 표시될 수 있어요. Outlook 연결로는 이메일 반응을 보낼 수 없어요.

## 동료 및 연락처 사진

Microsoft에 조직 내 기본 프로필 정보(이름, 이메일, 사진)와 Outlook 연락처도 읽도록 요청해요. 내 Machine은 Graph에 이미 있는 사람의 사진, 직함, 회사 정보를 표시할 때만 이 정보를 사용하며, 하루에 최대 200장의 사진을 확인해요. 사진이 없는 사람은 30일 후에 다시 확인해요.

동료 사진을 사용하려면 조직 관리자의 승인이 필요할 수 있어요. 승인하지 않아도 Outlook은 연결되지만 사진은 표시되지 않아요. 이 설정 전에 연결한 계정에는 할 일이 하나 생겨요. **다시 연결**을 누르거나 **필요 없음**을 눌러 영구적으로 닫으세요. 개인 계정(Outlook.com, Hotmail)에는 동료가 없으므로 연락처 사진에 관한 할 일만 표시돼요.

## 연결하기

호스팅 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 여세요.
2. **Microsoft 연결**을 누르고 로그인하세요.
3. Microsoft에서 관리자 승인을 요청하면 Microsoft 365 관리자에게 링크(**링크 복사**)를 보내세요. 승인 후에는 조직 내 누구나 연결할 수 있어요. 관리자라면 **관리자예요: 지금 승인**을 누르세요.

또는 대시보드에서 **연결**, **이메일**을 열고 Outlook을 선택한 다음 **Microsoft로 로그인**을 누르세요. 관리자 링크는 버튼 바로 아래에 있어요.

개인 컴퓨터에서는 먼저 [계정과 페어링](friends.md#a-machine-on-your-own-computer)한 다음 **연결**을 열고 **이메일**을 선택하세요. Outlook을 선택하고 **Microsoft로 로그인**을 누르세요. 메일과 캘린더가 함께 연결돼요. Microsoft 로그인 후 대시보드의 **연결**로 돌아와요.

자체 Microsoft Entra 앱을 사용하는 IT 팀은 여기서 **내 앱 사용**을 열거나 `assistant connect outlook`을 실행하세요.

## 조직에서 차단하는 경우

연결에 **조직에서 차단했어요**가 표시되면 회사의 Microsoft 규칙에 따라 The Machine의 연결이 차단된 거예요. 다시 연결해도 해결되지 않아요. 관리자에게 허용해 달라고 요청하세요. 내 Machine은 15분마다 다시 시도하고 자동으로 누락된 내용을 가져와요.

관리자는 Microsoft Entra에서 다음을 확인하세요.

1. 사용자의 로그인 로그를 열고 비대화형 로그인에서 **The Machine** 앱을 찾으세요.
2. 로그인 실패 기록에 차단한 조건부 액세스 정책이 표시돼요. 해당 정책에서 앱이나 사용자를 허용하세요.
3. 정책 이름이 표시되지 않나요? 엔터프라이즈 애플리케이션에서 The Machine이 켜져 있고 사용자가 사용할 수 있는지 확인하세요.

The Machine은 회사 컴퓨터가 아니라 자체 컴퓨터나 서버에서 메일을 읽어요. 회사 기기나 사무실 네트워크를 요구하는 정책이 있으면 연결이 차단돼요.

## 연결 해제

- 호스팅된 Machine에서는 **연결**에서 해당 계정을 열고, **세부 정보**, **연결 해제**를 누르세요. 그러면 해당 계정의 Outlook 메일과 캘린더 연결이 해제돼요.
- 개인 컴퓨터에서는 **연결**을 열고 계정을 선택한 다음 **세부 정보**, **연결 해제**를 누르세요.

## Microsoft에서 제거하기

Microsoft에서는 로그인을 취소할 수 없으므로 Microsoft에서도 앱을 제거하세요.

- 회사 또는 학교 계정: myapps.microsoft.com
- 개인 계정: account.live.com/consent/Manage
