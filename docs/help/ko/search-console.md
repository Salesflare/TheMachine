---
title: Google Search Console
area: connections
summary: Google Search Console에서 사이트의 Google 검색 실적을 확인해요. 읽기만 해요.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## 읽는 정보

추적하는 각 사이트의 일일 클릭수, 노출수, 클릭률, 평균 게재순위를 읽어요. 연결할 때 최근 30일의 데이터를 가져오고, 이후에는 매일 새 데이터를 가져와요. Google에서 하루치 데이터를 확정하는 데 2~3일이 걸려서 가장 최근 수치는 며칠 전 데이터예요.

매일 새 데이터를 가져올 때 최근 28일을 이전 28일과 비교한 요약도 새로고침해요. 가장 많이 검색된 검색어와 페이지, 클릭수가 크게 늘거나 줄어든 검색어와 페이지도 확인할 수 있어요. Google은 드물게 검색된 검색어를 제외하므로 검색어별 수치를 합해도 전체 수치보다 적어요.

채팅에서 이 수치에 관해 질문하거나 검색에서 확인할 수 있어요. 할 일은 만들지 않아요.

## 할 수 있는 작업

Search Console에서는 아무 작업도 하지 않아요. 읽기만 하며 사이트, 사이트맵, 사용자를 변경하지 않아요.

## 필요한 권한

선택한 Google 계정의 Search Console 데이터를 볼 수 있는 권한이 필요해요. 별도로 로그인하므로 해당 계정으로 여기서 이미 사용하는 메일이나 캘린더 같은 기능은 그대로 유지돼요.

내 컴퓨터의 Machine에서는 Gmail 또는 Google 캘린더를 내 Google 앱으로 연결하면 사용할 수 있어요. 저희가 호스팅하는 Machine에서는 아직 사용할 수 없어요.

## 연결하기

1. 대시보드에서 **연결**, **분석**, Google Search Console을 선택해요. 내 컴퓨터에서는 `assistant connect search_console`로도 같은 작업을 할 수 있어요.
2. **업무**를 그대로 사용하거나 **개인**을 선택하고 **연결**을 눌러요.
3. Search Console에 로그인할 때 사용하는 Google 계정을 선택하고 Google 페이지에서 액세스를 허용해요.
4. 사이트를 선택해요. Search Console에 전체 도메인이 등록되어 있으면 개별 주소는 해당 도메인에 포함되므로 목록에 표시되지 않아요.

Google Cloud 프로젝트에서 Search Console API가 사용 중지되어 있다는 메시지가 표시되면 **Google Cloud 열기**를 눌러요. Google 앱을 만든 계정으로 로그인하고 **사용 설정**을 누른 다음 1분 정도 기다렸다가 **다시 시도**를 눌러요. 나중에 Google에서 로그아웃되면 **연결**의 Search Console에서 다시 로그인하라고 안내해요.

다른 사이트를 추가하려면 **연결**에서 Search Console을 열고 **세부 정보**를 선택한 다음 **다시 연결**을 눌러요.

## 연결 해제하기

대시보드에서 **연결**을 열고 Search Console을 선택한 다음 **세부 정보**, **연결 해제**를 차례로 눌러요. Machine에서 로그인이 삭제돼요. 이미 가져온 데이터는 그대로 남아요.
