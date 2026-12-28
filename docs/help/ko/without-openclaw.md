---
title: 내 컴퓨터에서 OpenClaw 사용 중지하기
area: getting-started
summary: OpenClaw로 설치한 Machine이 기존 모델과 키를 사용해 스스로 작업하도록 설정해요.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
내 컴퓨터에 OpenClaw로 설치한 내 Machine에 관한 안내예요. 모든 작업을 스스로 처리하므로 다시 설정할 필요가 없어요. OpenClaw는 계속 그대로 사용할 수 있어요. OpenClaw 자체의 AI, 키, 도구, 채팅, 파일은 변경되지 않아요. OpenClaw에서는 The Machine의 플러그인만 꺼지고, 저장된 채팅에 키가 남지 않도록 하는 작은 플러그인이 설치돼요. 이전과 같은 방식이에요. 원하지 않으면 3단계에서 `--without-key-guard`을 추가해요.

## OpenClaw를 사용 중이며 The Machine을 OpenClaw 없이 실행하고 싶은 경우

1. 터미널에서 `assistant openclaw unused`를 실행해요. 아직 아무것도 변경되지 않아요. 대신 어떤 항목이 유지되고, 제외되고, 기능이 줄어드는지 목록으로 보여 줘요.
2. 로그인을 요청하면 `assistant openclaw sign-ins`을 실행하고 링크를 열어요. **ChatGPT 요금제**를 사용하려면 The Machine 자체에 로그인해야 하며, **스스로 처리하는 업무에도**를 켜야 해요. **Claude 요금제**는 이 컴퓨터에서 Claude Code를 통해 연결돼요.
3. 목록에 동의하면 `assistant openclaw unused --yes`를 실행해요. 내 Machine에서 각 키와 주소에 대해 짧은 질문을 하나씩 해요. 답변이 없는 항목은 OpenClaw를 계속 사용하고, 이유를 알려 줘요.

주 모델에 문제가 생겼을 때만 사용하는 모델은 여기에서 로그인하지 않았다면 기존 설정 그대로 유지돼요. 목록에 표시돼요.

이제부터는 **설정**의 **모델**에서 AI를 선택해요. OpenClaw에서 변경한 내용은 더 이상 The Machine에 적용되지 않아요.

OpenClaw 폴더 `~/.openclaw`는 그대로 두세요. 어시스턴트의 메모와 스킬, 도구 규칙, 도구 서버는 계속 남아 있어요. OpenClaw 프로그램 자체는 중지될 수 있어요. 폴더가 없으면 대시보드에 누락된 항목이 표시돼요.

## OpenClaw에서 The Machine 사용하기

OpenClaw 채팅에서 The Machine 플러그인의 도구를 사용할 수 없게 돼요. OpenClaw에서 The Machine을 다시 사용하려면 AI로 연결하세요. [AI 연결](ai-connections.md)에서 “OpenClaw에서”를 참고해요.

- 다시 사용할 수 있어요: 할 일, The Machine이 배운 점, 기억해 두기, 루틴, 초안 수정.
- 대시보드에서만 사용할 수 있어요: 기억한 내용 잊기, 웹페이지 확인, 버그 신고.

## 되돌리기

되돌리려면 OpenClaw를 시작한 다음 `assistant openclaw back`을 실행해요. 그러면 OpenClaw에서 The Machine의 플러그인이 다시 켜져요. 내 Machine이 이렇게 시작되지 않으면 이전처럼 OpenClaw 없이 실행돼요. 그렇지 않으면 OpenClaw 설정을 다시 사용하고 키 사본을 삭제해요. 이후 The Machine에서 추가한 키 사본도 삭제돼요.
