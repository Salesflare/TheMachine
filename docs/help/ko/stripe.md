---
title: Stripe
area: connections
summary: 결제 실패, 분쟁, 취소, 신규 대규모 구독을 확인해요. 읽기만 가능해요.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## 읽어오는 정보

Stripe 계정에서 주의가 필요한 이벤트와 해당 고객을 읽어와요. 결제 실패, 분쟁, 취소, 신규 대규모 구독이 여기에 포함돼요. 고객 이메일을 통해 이벤트를 [Graph](graph.md)의 해당 고객 및 조직과 연결해요.

결제 실패 이벤트에는 결제 사유(첫 결제, 갱신 등)와 Stripe가 다시 시도하는 시점이 표시돼요. 카드가 거부된 이유는 표시되지 않아요. Stripe 이벤트에 해당 정보가 없으니 이유를 확인하려면 Stripe에서 이벤트를 열어 보세요.

내 Machine은 15분마다 새 이벤트를 읽어요. 바로 읽으려면 **할 일**에서 **지금 확인**을 눌러요.

## 할 수 있는 작업

Stripe에서 아무 작업도 하지 않아요. 환불하거나 결제를 다시 시도하거나 내용을 변경하지 않아요. 읽기 권한만 요청하며, 설치 전에 Stripe에서 권한을 확인할 수 있어요.

## 연결하기

간편한 방법으로 Stripe에 로그인해요.

1. 대시보드에서 **연결**, **고객**, Stripe를 선택해요. 호스팅된 Machine의 설정 페이지(app.themachine.computer/setup)에서는 **더 많은 소스**, Stripe를 선택해요. 내 컴퓨터에서 사용하려면 먼저 계정과 페어링해요.
2. **Stripe로 로그인**을 눌러요. Stripe에서 계정을 선택하고 The Machine이 읽을 수 있는 정보를 보여 줘요.
3. **설치**를 눌러요. 처음 있던 화면으로 돌아오면 Stripe가 연결돼 있어요.

내 컴퓨터에서는 권한이 제한된 키를 붙여 넣어 연결할 수도 있어요.

1. Stripe에서 Events, Customers, Account에 Read 권한을 주고 나머지 항목은 모두 None으로 설정한 권한 제한 키를 만들어요.
2. **설정**, Business details에서 계정 ID(acct_...)를 찾아요.
3. 위와 같이 Stripe 연결 화면을 열거나 `assistant connect stripe`을 실행하고, **또는 권한이 제한된 키를 붙여 넣어요**를 열어요. 계정 ID와 키를 붙여 넣은 다음 **연결**을 눌러요.

내 컴퓨터에서 아직 Stripe 로그인을 사용할 수 없으면 연결 화면에 안내가 표시되고 이 양식이 바로 열려요.

## 팀에서 한 번만 연결하기

업무 Fleet에서는 소유자나 관리자가 Stripe를 한 번 연결한 뒤 팀과 공유해요.

1. 위 안내에 따라 내 Machine에서 Stripe를 연결해요. Fleet 탭의 **공유 연결** 상자에도 **Stripe 연결**이 있어요.
2. Fleet 탭에서 **Stripe 공유**를 열어요. 모두 선택되어 있으니 공유하면 안 되는 팀원은 선택을 해제하고 **공유**를 눌러요.

이제 팀원들의 Machine에서도 Stripe 정보를 읽을 수 있어요. 연결 화면에는 공유한 사람이 표시되며, 업무 Fleet 관리자만 공유를 변경하거나 중지할 수 있어요. 내 Machine은 매시간 팀원의 접근 권한을 갱신해요. 내 Machine이 꺼져 있으면 팀원의 Stripe 연결은 일시 중지돼요. Stripe 로그인 정보 자체는 공유되지 않아요. Stripe에 다시 로그인해도 공유 상태는 유지돼요. 자세한 내용은 [Fleet](fleet.md)를 참고하세요.

붙여 넣은 키를 공유했나요? 팀원들이 키를 보관하고 있을 수 있으니 Stripe에 로그인하면 로그인 연결이 추가되고 키도 계속 공유돼요. 전환하려면 **공유 중지**를 누르고 Stripe에서 키를 폐기한 다음 로그인 연결을 공유해요.

같은 Stripe 계정을 팀원이 직접 연결한 경우에는 한 번만 읽어요. 공유 연결은 사용되지 않아요.

다른 앱에도 접근할 수 있는 키 하나를 사용하는 서비스를 통해 연결한 Stripe는 공유할 수 없어요. 대신 팀용 Stripe를 직접 연결해요.

## 연결 해제하기

- 대시보드에서 **연결**을 열고 Stripe를 선택한 다음 **세부 정보**, **연결 해제**를 눌러요. 이미 가져온 정보는 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 Stripe 옆에 있는 **삭제**를 눌러도 돼요.
- 업무 Fleet과 공유한 경우 먼저 Fleet 탭에서 **공유 중지**를 눌러요.

## Stripe에서 액세스 권한 취소하기

- Stripe로 로그인한 경우 Stripe에서 **설정**, Installed apps를 열고 The Machine을 삭제해요. 액세스 권한이 즉시 종료돼요. 호스팅된 Machine에서는 보통 몇 분 안에 Stripe 연결도 자동으로 해제돼요. 내 컴퓨터에서 사용하거나 업무 Fleet과 공유한 경우에는 연결을 해제할 때까지 목록에 남아 있으며 다시 로그인하라는 안내가 표시돼요.
- 권한 제한 키를 사용한 경우 Stripe에서 Developers, API keys를 열고 키를 삭제하거나 교체해요.
