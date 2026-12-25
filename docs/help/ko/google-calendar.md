---
title: Google 캘린더
area: connections
summary: 회의를 미리 준비하고 후속 조치할 수 있어요. 직접 탭하지 않으면 아무것도 변경되지 않아요.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## 읽는 정보

지난 7일부터 앞으로 30일까지의 일정이에요. 반복 일정도 포함돼요. 일정은 [캘린더](calendar.md) 탭에 표시되고, 회의와 관련된 할 일을 만드는 데 활용돼요. 초대에 첨부된 파일은 제목과 링크만 보관돼요.

## 할 수 있는 작업

Google Calendar는 스스로 아무 작업도 하지 않아요. 초대를 수락하지 않으며, 직접 지정한 사람만 초대해요.

로그인 권한으로 캘린더를 수정할 수 있다면, 참석자가 없는 일정을 내 캘린더나 수정 권한이 있는 공유 캘린더에 추가하거나 변경하거나 삭제할 수 있어요. 모든 변경은 직접 탭해야 해요. [캘린더](calendar.md)에서 하거나, 변경 기능이 있는 할 일에서 할 수 있어요. **Google 연결**로 로그인하면 읽기만 가능해요.

내 컴퓨터에서는 할 일에서 Google 계정의 다른 캘린더를 변경할 수도 있어요. 그 캘린더가 **연결**에 없어도 돼요. 변경할 캘린더와 계정을 표시하며, 직접 탭하기 전까지는 아무것도 바뀌지 않아요. 직접 변경을 요청하면 내 Machine이 바로 변경할 수도 있어요.

내 캘린더에서는 [캘린더](calendar.md) 양식에서 사람을 초대할 수도 있어요. 버튼에 초대받는 사람 수가 표시되고, 탭하면 Google에서 초대장을 보내요. 할 일에서는 누구도 초대하지 않아요.

## 연결하기

호스팅된 Machine에서는 Gmail과 함께 연결돼요. 설정 페이지의 **메일 및 캘린더**에서 **Google 연결**을 누르세요.

내 컴퓨터에서는 [계정에 페어링한 후](friends.md#a-machine-on-your-own-computer) **연결**을 열고 **캘린더**를 선택한 다음, Google Calendar를 골라 **Google로 로그인**을 누르세요. Gmail과 함께 연결돼요.

내 앱을 사용하려면 `assistant connect calendar`을 실행하거나 여기에서 **내 앱 사용**을 여세요. 읽을 캘린더를 선택하라는 메시지가 표시돼요.

## 연결 해제하기

- 호스팅된 Machine에서는 설정 페이지에서 주소 옆의 **연결 해제**를 누르세요. 해당 주소의 Gmail과 캘린더 연결이 모두 해제돼요.
- 내 컴퓨터에서는 **연결**을 열고 캘린더를 선택한 다음 **세부 정보**에서 **연결 해제**를 누르세요.

## Google에서 연결 삭제하기

Google 계정에서 보안을 열고 타사 앱 및 서비스 연결로 이동한 다음 앱을 삭제하세요. [Gmail](gmail.md) 도움말을 참고하세요.
