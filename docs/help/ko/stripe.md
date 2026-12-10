---
title: Stripe
area: connections
summary: 실패한 결제, 분쟁, 취소, 대규모 신규 구독을 확인해요. 읽기만 가능해요.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## 읽는 정보

Stripe 계정에서 확인이 필요한 이벤트를 읽어요. 실패한 결제, 분쟁, 취소, 대규모 신규 구독과 해당 고객을 함께 확인할 수 있어요. 고객의 이메일 주소를 기준으로 이벤트를 해당 고객 및 [Graph](graph.md)의 소속 조직과 연결해요.

실패한 결제에는 결제 용도(첫 결제, 갱신 등)와 Stripe가 다시 시도하는 시점이 표시돼요. 카드가 거절된 이유는 표시되지 않아요. Stripe 이벤트에 이 정보가 없으니 이유를 확인하려면 Stripe에서 이벤트를 열어 보세요.

## 할 수 있는 작업

Stripe에서 아무 작업도 하지 않아요. 환불하거나 결제를 다시 시도하거나 내용을 변경하지 않아요. 읽기 권한만 요청하며, 설치 전에 Stripe에서 권한을 확인할 수 있어요.

## 연결하기

간편하게 Stripe에 로그인하세요.

1. 대시보드에서 **연결**, **고객**, Stripe를 차례로 선택하세요. 호스팅된 Machine의 설정 페이지 app.themachine.computer/setup에서는 **추가 소스**, Stripe를 선택하세요. 내 컴퓨터에서 사용하려면 먼저 계정과 페어링하세요.
2. **Stripe로 로그인**을 누르세요. Stripe에서 계정을 선택하고 The Machine이 읽을 수 있는 정보를 보여 줘요.
3. **설치**를 누르세요. 처음 있던 곳으로 돌아오면 Stripe가 연결돼 있어요.

내 컴퓨터에서는 권한이 제한된 키를 붙여 넣어 연결할 수도 있어요.

1. Stripe에서 Events, Customers, Account에 Read 권한을, 나머지 항목에는 None 권한을 부여한 권한 제한 키를 만드세요.
2. Settings, Business details에서 계정 ID(acct_...)를 찾으세요.
3. 위와 같이 Stripe를 열거나 `assistant connect stripe`을 실행하세요. **또는 권한이 제한된 키를 붙여 넣어요**를 열고 계정 ID와 키를 붙여 넣은 다음 **연결**을 누르세요.

내 컴퓨터에서 아직 Stripe로 로그인할 수 없다면, 연결 화면에 안내가 표시되고 이 양식이 바로 열려요.

## 팀과 한 번만 연결하기

업무 Fleet에서는 소유자나 관리자가 Stripe를 한 번 연결한 다음 팀과 공유해요.

1. 위의 방법으로 내 Machine에서 Stripe를 연결하세요. Fleet 탭의 **공유 연결** 상자에서도 **Stripe 연결**을 선택할 수 있어요.
2. Fleet 탭에서 **Stripe 공유**를 여세요. 모두 선택되어 있어요. 공유 대상에서 제외할 사람은 선택을 해제한 다음 **공유**를 누르세요.

그러면 팀원의 Machine에서도 Stripe 정보를 읽을 수 있어요. 연결 화면에 공유한 사람이 표시되며, 공유를 변경하거나 중지할 수 있는 사람은 Fleet 관리자뿐이에요. 내 Machine은 매시간 팀원의 접근 권한을 갱신하므로, 내 Machine이 꺼져 있는 동안 팀원의 Stripe 연결은 일시 중지돼요. Stripe 로그인 정보 자체는 누구에게도 공유되지 않아요. Stripe에 다시 로그인해도 공유 상태는 유지돼요. 자세한 내용은 [Fleet](fleet.md)을 참고하세요.

붙여 넣은 키를 공유했나요? 팀원이 키를 보관하고 있을 수 있어요. Stripe로 로그인하면 로그인 연결이 키 옆에 추가되고 키도 계속 공유돼요. 전환하려면 **공유 중지**를 누르고 Stripe에서 키를 폐기한 다음 로그인 연결을 공유하세요.

팀원도 같은 Stripe 계정을 직접 연결했다면 공유된 연결은 쉬고, 계정은 한 번만 읽어요.

다른 앱도 열 수 있는 단일 키를 제공하는 서비스를 통해 연결한 Stripe는 공유할 수 없어요. 팀과 공유하려면 Stripe를 직접 연결하세요.

## 연결 해제하기

- 대시보드에서 **연결**을 선택하고 Stripe를 연 다음 **세부 정보**, **연결 해제**를 선택하세요. 이미 가져온 정보는 그대로 남아요.
- 호스팅된 Machine에서 로그인한 Stripe에는 **연결 해제 ↗**가 표시돼요. 이를 누르면 설정 페이지가 열려요. Stripe 옆의 **삭제**를 누르세요.
- Fleet과 공유 중이라면 먼저 Fleet 탭에서 **공유 중지**를 선택하세요.

## Stripe에서 권한 취소하기

- Stripe로 로그인한 경우: Stripe에서 설정, 설치된 앱을 열고 The Machine을 삭제하세요.
- 권한 제한 키를 사용한 경우: Stripe에서 개발자, API 키를 열고 키를 삭제하거나 교체하세요.
