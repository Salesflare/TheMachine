---
title: Google Search Console
area: connections
summary: Google Search Console에서 Google 검색 실적을 확인해요. 데이터만 읽고 변경하지 않아요.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: a7ca5d96adecf19f
---
## 읽어 오는 데이터

팔로우하는 각 사이트의 일일 클릭수, 노출수, 클릭률, 평균 게재순위를 읽어 와요. 연결할 때 최근 30일 데이터를 가져오고, 이후에는 매일 새 데이터를 가져와요. Google에서 하루치 데이터를 확정하는 데 2~3일이 걸려서 가장 최근 데이터도 며칠 전 것이에요.

매일 새 데이터를 가져올 때 최근 28일의 개요도 새로 업데이트해요. 이전 28일과 비교한 결과, 인기 검색어와 페이지, 클릭수가 크게 늘거나 줄어든 검색어와 페이지를 확인할 수 있어요. Google은 검색 빈도가 낮은 검색어를 제외하므로 검색어별 수치를 더해도 전체 수치보다 적어요.

채팅에서 이 수치에 관해 질문하거나 검색에서 확인할 수 있어요. 이 데이터로 할 일을 만들지는 않아요.

## 할 수 있는 작업

Search Console에서는 아무 작업도 할 수 없어요. 데이터를 읽기만 하며 사이트, 사이트맵, 사용자를 변경하지 않아요.

## 요청하는 권한

선택한 Google 계정의 Search Console 데이터를 볼 수 있는 권한을 요청해요. 별도로 로그인하므로 해당 계정에서 이미 사용 중인 메일이나 캘린더 등의 연결은 그대로 유지돼요.

내 컴퓨터에서 실행하는 Machine에서는 Gmail이나 Google Calendar를 내 Google 앱으로 연결하면 사용할 수 있어요. 저희가 호스팅하는 Machine에서는 아직 사용할 수 없어요.

## 연결하기

1. 대시보드에서 **연결**, **분석**, Google Search Console을 차례로 선택해요. 내 컴퓨터에서는 `assistant connect search_console`로도 같은 작업을 할 수 있어요.
2. **업무**를 그대로 사용하거나 **개인**을 선택한 다음 **연결**을 눌러요.
3. Search Console에 로그인할 때 사용하는 Google 계정을 선택하고 **Google 열기**를 누른 다음, Google에서 액세스를 허용해요.
4. 사이트를 선택해요. Search Console에 전체 도메인이 등록되어 있으면 개별 주소는 도메인에 포함되므로 목록에 표시되지 않아요.

Machine이 설치된 컴퓨터의 브라우저에서 진행하면 액세스를 허용한 뒤 자동으로 연결돼요. 휴대전화나 다른 컴퓨터에서 진행하면 브라우저에 열리지 않는 페이지가 표시돼요. 정상이에요. 페이지 주소를 복사하고 대시보드로 돌아가 **붙여넣기**를 눌러요. Google 페이지를 닫았거나 돌아오는 데 시간이 오래 걸렸나요? 설정은 계속 열려 있으니 **Google 다시 열기**를 누르면 돼요.

Google Cloud 프로젝트에서 Search Console API가 사용 중지되어 있다는 메시지가 표시되면 **Google Cloud 열기**를 눌러요. Google 앱을 만든 계정으로 로그인하고 **사용 설정**을 누른 다음, 1분 정도 기다렸다가 **다시 시도**를 눌러요. 나중에 Google 로그인이 만료되면 **연결**에서 Search Console을 다시 로그인하라는 메시지가 표시돼요.

다른 사이트를 팔로우하려면 **연결**에서 Search Console을 열고 **세부 정보**를 선택한 다음 **다시 연결**을 눌러요.

## 연결 해제하기

대시보드에서 **연결**을 선택하고 Search Console을 연 다음 **세부 정보**, **연결 해제**를 차례로 선택해요. 로그인 연결이 내 Machine에서 해제돼요. 이미 가져온 데이터는 그대로 남아요.
