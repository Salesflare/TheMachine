---
title: 내 컴퓨터에서 실행하기
area: getting-started
summary: Linux, macOS 또는 Windows에 오픈 소스 앱을 설치하세요. 무료이며, 모델과 데이터는 직접 관리할 수 있어요.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
내 컴퓨터에서 The Machine을 무료로 실행해 보세요. 오픈 소스(AGPL)이며, 데이터는 내 컴퓨터에 보관돼요. 설치하려면 터미널을 사용해야 하지만 계정 연결에는 필요하지 않아요.

## 필요한 항목

- The Machine이 사용하는 오픈 소스 에이전트인 OpenClaw 2026.11.10 이상. 설치 프로그램에서 설치할 수 있어요.
- Python 3.12 이상, Node.js 24(24.22.1 이상) 또는 26.12.1 이상. 25는 지원하지 않아요.
- 휴대폰에서 대시보드에 접속하려면 Tailscale이 필요해요.
- 일반 사용자 계정이 필요해요. root 계정은 사용할 수 없어요.

## 설치

Linux 또는 macOS에서 설치하세요(macOS는 베타 버전이에요).

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windows에서는 베타 버전인 WSL2 안에서 실행돼요. PowerShell에서 `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`을 실행하세요. Ubuntu와 앱에 필요한 모든 항목을 WSL2에 설정한 다음 `./install.sh`를 실행해요.

이미 이 환경에서 Claude Code에 로그인했고 유료 Claude 요금제를 사용 중인가요? 설치 프로그램에서 내 Machine이 이를 사용해도 되는지 물어봐요. 허용하면 모델에 다시 로그인하지 않아도 돼요.

설치 프로그램이 계정을 찾아 하나씩 연결하고, 기능을 켜기 전에 지난주 미리보기를 보여줘요.

## 설치 후

- 이메일을 연결하려면 **할 일** 상단에서 **Gmail**(또는 **Outlook**)을 누른 다음 **이 Machine 연결**을 눌러 계정과 연결하세요. 계정이 없다면 바로 아래에 **내 앱 사용**이 있어요.
- 그런 다음 **Google로 로그인**(Outlook은 **Microsoft로 로그인**)을 누르세요. 이메일과 캘린더가 함께 연결돼요.
- 다른 소스를 연결하려면 **연결**에서 해당 소스 유형을 선택하세요. 직접 만든 Google 클라이언트나 Entra 앱을 사용하려면 터미널에서 `assistant connect`를 실행하세요.
- `assistant doctor`으로 전체 상태를 확인하세요. 문제가 있으면 각각 해결 방법을 표시해요.
- 최신 서명된 릴리스를 설치하며, 실행 중인 작업이 없을 때 매일 밤 서명된 릴리스만 설치해 자동 업데이트해요. Linux와 Windows에서는 시스템 타이머를, Mac에서는 백그라운드 작업을 사용해요. 밤새 잠자기 상태였던 Mac은 깨어날 때 업데이트돼요. 업데이트에 실패하거나 내 Machine이 일주일 동안 최신 상태가 아니면 할 일에 표시돼요. 직접 업데이트하려면 config.json에서 `"auto_update": false`을 설정한 다음 `./install.sh`을 다시 실행하세요.
- 계정에 페어링하면 로그인 후 휴대폰 앱에서 내 Machine이 열려요. 설치가 끝날 때 설치 프로그램에서 페어링을 제안해요. 나중에 페어링하려면 `assistant pair`를 실행하세요. 페어링을 취소하려면 `assistant unpair`을 실행하세요.

전체 안내는 저장소에서 확인할 수 있어요: [시작하기](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
