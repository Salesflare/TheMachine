---
title: Salesforce
area: connections
summary: Salesforce의 거래, 작업, 활동을 인물과 프로젝트에서 확인할 수 있어요. 설정을 켜면 연락처 정보를 최신 상태로 유지할 수도 있어요.
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## 읽어 오는 정보

새 거래, 단계가 바뀌거나 금액이 변경된 거래, 진행 중인 작업, 통화, 메모와 함께 완료로 기록된 다른 작업, 설명이 있는 회의를 읽어 와요. 연결할 때는 최근 7일간의 정보를 읽어 오고, 이후에는 15분마다 새 정보를 가져와요.

각 거래는 Graph의 프로젝트가 되고, 거래에 연결된 연락처는 해당 계정의 Salesforce 연락처로 인물 페이지에 표시돼요.

## 변경할 수 있는 정보

**연락처 정보 업데이트**를 켜기 전까지는 아무것도 변경하지 않아요. Salesforce 로그인 정보는 내 Machine에 저장돼요.

## 연결하기

호스팅된 Machine에서:

1. app.themachine.computer/setup에서 설정 페이지를 열고 **더 많은 소스**로 이동해요.
2. Salesforce를 열고 **Salesforce 연결**을 눌러요.
3. Salesforce에 로그인하고 Salesflare에서 만든 The Machine에 액세스 권한을 허용해요.

또는 대시보드에서 **연결**, **고객**을 열고 Salesforce를 선택한 다음 **Salesforce로 로그인**을 눌러요. 내 컴퓨터에서는 먼저 계정과 페어링해요.

Salesforce 사용자에게 API 액세스 권한이 필요해요. 대부분의 에디션에 포함되어 있어요.

## 연락처 정보 업데이트

내 Machine이 Salesforce 연락처의 최신 정보를 알고 있으면 Salesforce에서 해당 연락처 정보를 업데이트할 수 있어요. 직함, 전화번호, 그리고 조직의 연락처에 LinkedIn 필드가 있는 경우 LinkedIn 링크를 업데이트해요.

1. **연결**에서 Salesforce를 열고 카드의 **연락처 정보 업데이트**를 누른 다음 **변경될 내용 보기**를 눌러요.
2. 목록을 확인한 다음 **켜기** 또는 **나중에**를 눌러요.

적용되는 기준:

- LinkedIn이나 Slack 프로필처럼 당사자가 직접 작성한 정보나 인물 페이지에 설정한 정보만 사용해요. 추측한 정보는 사용하지 않아요.
- Salesforce에서 연락처를 마지막으로 변경한 시점보다 최신인 정보만 사용해요. Salesforce에서 수정한 정보가 우선이에요.
- 값이 다르고 비어 있지 않은 필드만 변경해요. 이메일 주소와 계정은 변경하지 않아요.
- 변경 사항은 인물 페이지에 날짜와 함께 한 줄로 기록돼요.

중지하려면 **끄기**를 눌러요. Fleet에서 공유하는 연결은 읽기만 해요.

## 연결 해제

- 대시보드에서 **연결**을 열고 Salesforce를 선택한 다음 **세부 정보**, **연결 해제**를 눌러요. 이미 가져온 정보는 그대로 남아요.
- 호스팅된 Machine에서는 **연결 해제 ↗**를 누르면 설정 페이지가 열려요. 옆의 **삭제**를 눌러요.

## Salesforce에서 액세스 권한 취소하기

Salesforce에서 개인 설정을 열고 Connected Apps OAuth Usage로 이동하거나 관리자에게 요청해 The Machine의 액세스 권한을 취소해요. 그러면 더 이상 정보를 읽거나 변경할 수 없어요.
