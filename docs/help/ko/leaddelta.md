---
title: LeadDelta
area: connections
summary: 이미 알고 있는 LinkedIn 인맥의 이메일 주소, 전화번호, 직함을 가져와요. 읽기 전용이에요.
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## 읽어 오는 정보

LeadDelta에 저장된 내 LinkedIn 인맥 정보예요. 이름, 이메일 주소, 전화번호, 직함, 회사, 위치를 읽어 와요. 목록 전체를 하루에 한 번 정도 읽어요.

내 [Graph](graph.md)에 이미 있는 사람에게만 정보를 추가하고, 새 사람은 추가하지 않아요. 먼저 이메일 주소로 일치하는 사람을 찾고, 이메일 주소가 없으면 Graph에 있는 사람 한 명과 인맥 한 명의 이름이 같을 때 일치하는 것으로 봐요. 일치하는 사람에게 직함, 회사, 위치, 전화번호와 이메일 주소를 추가해요. 그러면 나중에 그 사람에게서 이메일이 오면 첫 메시지부터 누구인지 알 수 있어요.

직함이나 회사가 바뀌면 그 사람의 페이지에 한 번 표시해요. LinkedIn 인맥에 변경 사항을 표시하는 것과 같은 방식이에요. 메시지는 가져오지 않고 할 일도 만들지 않아요.

## 할 수 있는 작업

LeadDelta에서는 아무 작업도 하지 않아요. 정보만 읽고 연락처를 변경하거나 태그를 달거나 삭제하지 않아요.

## 필요한 정보

유료 요금제에서 발급받을 수 있는 LeadDelta API 키가 필요해요. LeadDelta는 앱 로그인을 지원하지 않고 이 키만 제공해요. 이 키로 내 LeadDelta 데이터를 변경할 수도 있지만, The Machine은 연락처 목록만 요청해요.

## 연결하기

1. LeadDelta에서 **통합**, **API 키**, **API 키 생성**을 차례로 선택해 키를 복사해요.
2. 대시보드에서 **연결**, **고객**, LeadDelta를 선택해요. 호스팅된 Machine의 설정 페이지(app.themachine.computer/setup)에서는 **추가 소스**, LeadDelta를 선택해요. 내 컴퓨터에서는 `assistant connect leaddelta`에서도 키를 요청해요.
3. 키를 붙여 넣고 **연결**을 눌러요.

키를 바로 확인해요. 나중에 LeadDelta에서 키를 거부하면 **연결**에서 LeadDelta를 열어 새 키를 입력하라는 메시지가 표시돼요.

## 연결 해제하기

- 대시보드에서 **연결**을 선택하고 LeadDelta를 연 다음 **세부 정보**, **연결 해제**를 선택해요. 이미 추가된 정보는 그대로 남아요.
- 호스팅된 Machine에서는 설정 페이지에서 LeadDelta 옆의 **삭제**를 눌러도 돼요.
- 사람의 프로필에서 **영구 삭제**를 선택하면 LeadDelta에서 가져온 정보도 삭제돼요. 다음에 정보를 읽어 올 때도 다시 추가되지 않아요.

## LeadDelta에서 키 폐기하기

LeadDelta에서 **통합**, **API 키**를 선택한 다음 새 키를 만들거나 기존 키를 삭제해요.
