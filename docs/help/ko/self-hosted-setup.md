---
title: 내 컴퓨터에서 실행하기
area: getting-started
summary: Linux, macOS 또는 Windows에 오픈 소스 앱을 설치해요. 무료로 사용할 수 있고, 모델과 데이터는 직접 관리해요.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
내 컴퓨터에서 The Machine을 무료로 실행할 수 있어요. 오픈 소스(AGPL)이며 데이터는 내 컴퓨터에 보관돼요. 설치할 때는 터미널이 필요해요. 계정을 연결할 때는 필요하지 않아요.

## 필요한 항목

- OpenClaw 2026.11.10 이상. The Machine이 사용하는 오픈 소스 에이전트예요. 설치 프로그램에서 설치할 수 있어요.
- Python 3.12 이상, Node.js 24(24.22.1 이상) 또는 26.12.1 이상. 25는 지원하지 않아요.
- 휴대폰에서 대시보드에 접속하려면 Tailscale이 필요해요.
- root가 아닌 일반 사용자 계정이 필요해요.

## 설치하기

Linux 또는 macOS(macOS는 베타)에서:

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windows(베타)에서는 WSL2 안에서 실행돼요. PowerShell에서 `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`을 실행해요. WSL2와 Ubuntu, 앱에 필요한 항목을 설정한 다음 `./install.sh`를 실행해요.

유료 Claude 요금제를 사용 중이고, 해당 환경에서 이미 Claude Code에 로그인했나요? 설치 프로그램에서 내 Machine이 Claude Code를 사용하도록 허용할지 물어봐요. 허용하면 모델에 다시 로그인할 필요가 없어요.

설치 프로그램이 계정을 찾아 하나씩 연결해요. 기능을 켜기 전에 지난주 기록을 미리 보여 줘요.

## 설치한 후

- 메일 연결하기: **할 일** 상단에서 **Gmail**(또는 **Outlook**)을 누른 다음 **이 Machine 연결**을 눌러 계정에 연결해요. 계정이 없으면 바로 아래에 **내 앱 사용**이 표시돼요.
- 그런 다음 **Google로 로그인**을 눌러요. Outlook을 사용하는 경우 **Microsoft로 로그인**을 눌러요. 메일과 캘린더가 함께 연결돼요.
- 미리 보기를 건너뛰었다면 AI가 간단한 테스트를 통과하고 첫 메일이 들어오는 즉시 내 Machine이 첫 분석을 시작해요. **할 일**에서 진행 상황을 확인할 수 있고, 분석이 끝나면 읽은 내용을 볼 수 있어요.
- 다른 소스는 **연결**에서 소스 종류를 선택해 연결해요. 직접 만든 Google 클라이언트나 Entra 앱을 사용하려면 터미널에서 `assistant connect`를 실행해요.
- 내 Machine을 실행하는 컴퓨터에서 `assistant open`을 실행하면 Tailscale 없이 대시보드를 열 수 있어요. 처음 설치할 때는 마지막 단계에서 대시보드가 자동으로 열려요. 해당 브라우저는 마지막으로 사용한 뒤 30일 동안 로그인 상태를 유지해요. `assistant open --sign-out`을 실행하면 로그아웃돼요. Mac과 Windows에서는 아직 테스트하지 않았어요.
- `assistant doctor`을 실행해 전체 항목을 확인해요. 문제가 있으면 각각 해결 방법이 표시돼요.
- 가장 최신 서명된 릴리스를 설치하고, 실행 중인 작업이 없을 때 매일 밤 서명된 릴리스만으로 자동 업데이트해요. Linux와 Windows에서는 시스템 타이머를 사용하고, Mac에서는 백그라운드 작업을 사용해요. 밤새 잠자기 상태였던 Mac은 깨어날 때 업데이트돼요. 업데이트에 실패하거나 내 Machine이 일주일 동안 최신 상태가 아니면 할 일로 알려 줘요. 직접 업데이트하려면 config.json에서 `"auto_update": false`를 설정한 다음 `./install.sh`을 다시 실행해요.
- 계정에 연결하면 휴대폰 앱에서 로그인한 뒤 내 Machine을 열 수 있어요. 설치 프로그램 마지막 단계에서 연결할 수 있고, 나중에 연결하려면 `assistant pair`을 실행해요. 연결을 해제하려면 `assistant unpair`를 실행해요.

전체 가이드는 저장소에서 확인할 수 있어요: [시작하기](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
