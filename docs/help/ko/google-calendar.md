---
title: Google 캘린더
area: connections
summary: 회의를 미리 준비하고 후속 조치를 할 수 있도록 일정을 확인해요. 직접 탭하지 않으면 아무것도 바뀌지 않아요.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## 읽는 정보

반복 일정을 포함해 과거 7일부터 앞으로 30일까지의 일정을 읽어요. 일정은 [캘린더](calendar.md) 탭에 표시되고, 회의와 관련된 할 일을 도와줘요. 초대에 첨부된 파일은 제목과 링크만 보관해요.

## 할 수 있는 작업

자동으로는 아무것도 하지 않아요. 초대에 절대 응답하지 않고, 직접 목록에 추가한 사람만 초대해요.

로그인에 캘린더 수정 권한이 포함되어 있으면, 내 캘린더나 수정 권한이 있는 공유 캘린더에서 참석자 없이 일정을 추가하거나 변경하거나 삭제할 수 있어요. [캘린더](calendar.md)에서 직접 탭하거나 해당 기능을 제공하는 할 일에서 탭해야 변경돼요. **Google 연결**로 로그인하면 읽기만 가능해요.

내 캘린더에서는 [캘린더](calendar.md) 양식으로 사람을 초대할 수도 있어요. 버튼에 초대받는 사람 수가 표시되고, 탭하면 Google에서 초대장을 보내요. 할 일에서는 누구도 초대하지 않아요.

## 연결하기

호스팅된 Machine에서는 Gmail과 함께 연결해요. 설정 페이지의 **메일 및 캘린더**에서 **Google 연결**을 눌러요.

내 컴퓨터에서는 [계정과 페어링](friends.md#a-machine-on-your-own-computer)한 다음 **연결**을 열고 **캘린더**를 선택한 뒤 Google 캘린더를 골라 **Google로 로그인**을 눌러요. Gmail과 함께 연결돼요.

내 앱을 사용하려면 `assistant connect calendar`을 실행하거나 여기서 **내 앱 사용**을 열어요. 읽을 캘린더를 선택하라는 메시지가 표시돼요.

## 연결 해제하기

- 호스팅된 Machine에서는 설정 페이지에서 주소 옆의 **연결 해제**를 눌러요. 해당 주소의 Gmail과 캘린더 연결이 모두 해제돼요.
- 내 컴퓨터에서는 **연결**을 열고 캘린더를 선택한 다음 **세부 정보**, **연결 해제**를 차례로 눌러요.

## Google에서 삭제하기

Google 계정에서 보안으로 이동한 다음 타사 앱 및 서비스 연결을 열고 앱을 삭제해요. [Gmail](gmail.md)을 참고하세요.
