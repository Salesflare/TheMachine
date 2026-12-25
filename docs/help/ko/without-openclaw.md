---
title: 내 컴퓨터에서 OpenClaw 사용 중지하기
area: getting-started
summary: OpenClaw로 설치한 Machine이 이미 사용 중인 모델과 키로 알아서 작동하게 해요.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
OpenClaw로 내 컴퓨터에 설치한 Machine에 관한 안내예요. 모든 작업을 스스로 처리할 수 있고, 다시 설정할 필요가 없어요. OpenClaw는 그대로 사용할 수 있어요. 자체 AI, 키, 도구, 채팅, 파일은 모두 그대로 유지돼요. 그곳에서는 The Machine 플러그인만 꺼지고, 저장된 채팅에 키가 포함되지 않도록 작은 플러그인이 대신 설치돼요. 이전과 같은 방식이에요. 원치 않으면 3단계에서 `--without-key-guard`을 추가하세요.

## OpenClaw를 사용 중이고 The Machine을 OpenClaw 없이 작동시키려면

1. 터미널에서 `assistant openclaw unused`를 실행하세요. 아직 아무것도 변경되지 않아요. 함께 가져올 항목, 가져오지 않을 항목, 기능이 축소되는 항목을 보여줘요.
2. 로그인하라는 메시지가 표시되면 `assistant openclaw sign-ins`을 실행하고 링크를 여세요. **ChatGPT 요금제**를 사용하려면 The Machine에 직접 로그인하고 **스스로 처리하는 업무에도**를 켜야 해요. **Claude 요금제**는 해당 컴퓨터의 Claude Code를 통해 연결돼요.
3. 목록이 괜찮으면 `assistant openclaw unused --yes`를 실행하세요. 내 Machine에서 각 키와 주소에 대해 짧은 질문을 하나씩 먼저 해요. 답을 받지 못하면 OpenClaw를 계속 사용하고 이유를 알려줘요.

기본 모델에 문제가 생겼을 때만 대신 작동하고, 여기에서 로그인하지 않은 모델은 그대로 유지돼요. 목록에서 해당 모델을 확인할 수 있어요.

이제부터는 **설정**의 **모델**에서 AI를 선택하세요. OpenClaw에서 변경한 설정은 더 이상 The Machine에 적용되지 않아요.

OpenClaw 폴더 `~/.openclaw`는 그대로 두세요. 어시스턴트의 메모와 스킬, 도구 사용 규칙, 도구 서버는 계속 사용할 수 있어요. OpenClaw 프로그램 자체는 중지될 수 있어요. 폴더가 없으면 대시보드에서 무엇이 없는지 알려줘요.

돌아가려면 OpenClaw를 시작한 다음 `assistant openclaw back`을 실행하세요. 그러면 해당 컴퓨터에서 The Machine 플러그인이 다시 켜져요. 내 Machine이 그런 방식으로 시작되지 않으면 이전처럼 OpenClaw 없이 계속 작동해요. 그렇지 않으면 OpenClaw 설정을 다시 사용하고 자체 키 사본을 삭제해요. 그 사본에는 그사이 The Machine에 추가한 키도 포함돼요.
