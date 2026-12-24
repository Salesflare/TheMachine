---
title: 내 컴퓨터에서 사용할 AI 선택하기
area: getting-started
summary: 직접 실행하는 내 Machine에서 ChatGPT 요금제, Claude 요금제 또는 API 키를 사용해요.
covers: self-hosted
code: machine/engine/own_ai.py, machine/app/own_ai.py, dashboard/settings-own-ai.js
order: 3
translated: 4e92441e62c97326
---
OpenClaw 없이 직접 실행하는 내 Machine에서는 **설정**의 **모델**에서 AI를 선택해요. 아직 AI를 선택하지 않았다면 대시보드에 **AI 선택하기**가 표시돼요.

- **ChatGPT로 계속하기**: ChatGPT 요금제를 사용해요. **스스로 처리하는 업무에도** 사용하려면 이 옵션도 켜세요. 이 옵션을 켜지 않으면 대신 확인하거나 준비하는 일이 없어요.
- **Claude 사용하기**: 내 Machine의 컴퓨터에서 Claude Code를 통해 Claude 요금제를 사용해요. 먼저 해당 컴퓨터에 설치하고 로그인하세요.
- **API 키**: Anthropic, OpenAI, Google Gemini, Mistral 또는 OpenRouter에서 발급받은 키를 사용해요. 제공업체를 선택하고 키를 붙여 넣은 다음 **이 키 사용하기**를 누르세요. 내 Machine에서 사용하는 만큼 제공업체에 비용을 내요. 키는 해당 컴퓨터에 저장되며 다시 표시되지 않아요.

내 Machine은 새로 선택한 AI가 작동하는지 짧은 질문으로 먼저 확인해요. 답변이 없으면 이유를 알려 주고 기존 AI를 계속 사용해요.

터미널에서 `assistant ai`을 실행해도 같은 작업을 할 수 있어요.
