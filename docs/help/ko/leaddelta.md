---
title: LeadDelta
area: connections
summary: LinkedIn 연결의 이메일 주소, 전화번호, 직함을 이미 알고 있는 사람에게 추가해요. 읽기만 해요.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## 읽는 정보

LeadDelta에 저장된 LinkedIn 연결의 정보예요. 이름, 이메일 주소, 전화번호, 직함, 회사, 위치를 읽어요. 전체 목록은 하루에 한 번 정도 읽어요.

[Graph](graph.md)에 이미 있는 사람에게만 정보를 추가하고, 새로운 사람은 추가하지 않아요. 먼저 이메일 주소로 일치하는 사람을 찾고, 이메일 주소가 없으면 Graph에 같은 이름의 사람이 한 명이고 연결 목록에도 한 명일 때 일치하는 것으로 봐요. 일치하면 직함, 회사, 위치, 전화번호와 이메일 주소를 추가해요. 그래서 나중에 그 사람에게서 이메일이 오면 첫 메시지부터 그 사람으로 표시돼요.

직함이나 회사가 바뀌면 그 사람의 페이지에 변경 사항이 한 번 표시돼요. LinkedIn 연결 목록에 표시되는 문구와 같아요. 메시지는 가져오지 않고 할 일도 만들지 않아요.

## 할 수 있는 작업

LeadDelta에서는 아무 작업도 할 수 없어요. 읽기만 하며 연락처를 수정하거나 태그를 추가하거나 삭제하지 않아요.

## 필요한 항목

유료 요금제의 LeadDelta API 키가 필요해요. LeadDelta에는 앱 전용 로그인이 없고, 이 키만 사용할 수 있어요. 이 키로 LeadDelta 데이터를 변경할 수도 있지만, The Machine은 연락처 목록만 요청해요.

## 연결하기

1. LeadDelta에서 **Integrations**, **API Key**, **Generate API Key**를 차례로 선택하고 키를 복사해요.
2. 대시보드에서 **연결**, **고객**, LeadDelta를 선택해요. 호스팅된 Machine의 설정 페이지(app.themachine.computer/setup)에서는 **More sources**, LeadDelta를 선택해요. 내 컴퓨터에서는 `assistant connect leaddelta`에서도 키를 요청해요.
3. 키를 붙여 넣고 **연결**을 눌러요.

키를 바로 확인해요. 나중에 LeadDelta에서 키를 거부하면 **연결**에서 LeadDelta를 열어 새 키를 요청해요.

## 연결 해제하기

- 대시보드에서 **연결**을 선택하고 LeadDelta를 연 다음 **세부 정보**, **연결 해제**를 선택해요. 이미 추가된 정보는 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 LeadDelta 옆의 **삭제**를 눌러도 돼요.
- 사람 페이지에서 **완전히 삭제**를 누르면 LeadDelta에서 가져온 정보도 삭제돼요. 다음에 목록을 읽을 때도 다시 추가되지 않아요.

## LeadDelta에서 키 해지하기

LeadDelta에서 **Integrations**, **API Key**를 선택한 다음 새 키를 만들거나 기존 키를 삭제해요.
