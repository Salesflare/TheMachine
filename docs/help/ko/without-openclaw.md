---
title: 내 컴퓨터에서 OpenClaw 사용 중단하기
area: getting-started
summary: OpenClaw를 설치한 내 Machine이 이미 사용 중인 모델과 키로 스스로 작업하게 해요.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
OpenClaw를 설치한 내 컴퓨터의 Machine을 위한 안내예요. Machine이 모든 작업을 스스로 처리하도록 설정할 수 있고, 따로 다시 설정할 필요는 없어요. OpenClaw는 그대로 사용할 수 있고, 자체 AI, 키, 도구, 채팅, 파일도 모두 그대로 유지돼요. 여기서는 The Machine 플러그인만 꺼져요.

## OpenClaw를 사용하면서 The Machine이 OpenClaw 없이 작동하길 원한다면

1. 터미널에서 `assistant openclaw unused`을 실행해요. 아직 아무것도 바뀌지 않아요. 함께 가져오는 항목, 가져오지 않는 항목, 기능이 줄어드는 항목을 보여줘요.
2. 로그인을 요청하면 `assistant openclaw sign-ins`를 실행하고 링크를 열어요. **ChatGPT 요금제**를 사용하려면 The Machine에 직접 로그인하고 **스스로 처리하는 업무에도**를 켜야 해요. **Claude 요금제**는 해당 컴퓨터에서 Claude Code를 통해 연결해요.
3. 목록을 확인했으면 `assistant openclaw unused --yes`을 실행해요. 내 Machine이 각 키와 주소에 대해 먼저 짧은 질문을 하나씩 해요. 답이 없으면 OpenClaw를 계속 사용하고 이유를 알려줘요.

주 모델이 실패할 때만 대신 사용되는 모델 중 여기서 로그인하지 않은 모델은 가져오지 않아요. 목록에 해당 모델이 표시돼요.

그다음부터는 **설정**에서 **모델**을 선택해 사용할 AI를 정해요. OpenClaw에서 변경한 설정은 더 이상 The Machine에 적용되지 않아요.

OpenClaw 폴더 `~/.openclaw`는 그대로 두세요. 어시스턴트의 메모와 스킬, 도구 사용 규칙과 내 도구 서버는 그대로 남아요. OpenClaw 프로그램 자체는 중지될 수 있어요. 폴더가 없으면 대시보드에 누락된 항목이 표시돼요.

원래대로 되돌리려면 OpenClaw를 시작한 다음 `assistant openclaw back`를 실행해요. 그러면 해당 컴퓨터에서 The Machine 플러그인이 다시 켜져요. 내 Machine이 이렇게 시작되지 않으면 이전처럼 OpenClaw 없이 계속 작동해요. 그렇지 않으면 OpenClaw 설정을 다시 사용하고 자체 키 복사본을 삭제해요. 여기에는 그사이 The Machine에 추가한 키도 포함돼요.
