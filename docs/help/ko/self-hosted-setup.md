---
title: 내 컴퓨터에서 실행하기
area: getting-started
summary: Linux, macOS 또는 Windows에 오픈 소스 앱을 설치하세요. 무료로 사용할 수 있고, 모델과 데이터는 직접 관리할 수 있어요.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
내 컴퓨터에서 The Machine을 무료로 실행해 보세요. 오픈 소스(AGPL)이며, 데이터는 직접 관리할 수 있어요. 설치하려면 터미널이 필요하지만, 계정 연결에는 필요하지 않아요.

## 필요한 항목

- OpenClaw 2026.11.10 이상. The Machine이 사용하는 오픈 소스 에이전트예요. 설치 프로그램에서 설치할 수 있어요.
- Python 3.12 이상, Node.js 24(24.22.1 이상) 또는 26.12.1 이상. 25는 지원하지 않아요.
- 휴대폰에서 대시보드에 접속할 Tailscale.
- root가 아닌 일반 사용자 계정.

## 설치하기

Linux 또는 macOS(macOS는 베타 버전):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windows(베타)에서는 WSL2 안에서 실행돼요. PowerShell에서 `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`을 실행하세요. Ubuntu와 앱 실행에 필요한 모든 항목을 WSL2에 설정한 다음 `./install.sh`를 실행해요.

설치 프로그램이 계정을 찾아 하나씩 연결하고, 기능을 켜기 전에 지난주 미리보기를 보여 줘요.

## 설치 후

- 메일 연결: **할 일** 상단에서 **Gmail**(또는 **Outlook**)을 누른 다음 **이 Machine 연결**을 눌러 계정과 페어링하세요. 계정이 없다면 바로 아래의 **내 앱 사용**을 선택하세요.
- 그런 다음 **Google로 로그인**(Outlook은 **Microsoft로 로그인**)을 누르세요. 메일과 캘린더가 함께 연결돼요.
- 다른 소스는 **연결**을 누른 다음 소스 유형을 선택하세요. 직접 만든 Google 클라이언트나 Entra 앱을 사용하려면 터미널에서 `assistant connect`를 실행하세요.
- `assistant doctor`으로 모든 항목을 확인하세요. 문제가 있으면 각각 해결 방법을 표시해요.
- 최신 서명 릴리스를 설치하고, 실행 중인 작업이 없을 때 매일 밤 서명된 릴리스만 자동으로 업데이트해요. Linux와 Windows에서는 시스템 타이머가, Mac에서는 백그라운드 작업이 업데이트를 실행해요. 밤새 잠자기 상태였던 Mac은 깨어날 때 업데이트돼요. 업데이트에 실패하거나 내 Machine이 일주일 동안 최신 상태가 아니면 할 일에 표시돼요. 대신 직접 업데이트하려면 config.json에서 `"auto_update": false`을 설정하고 `./install.sh`을 다시 실행하세요.
- 계정과 페어링하면 로그인 후 휴대폰 앱에서 열려요. 설치 마지막 단계에서 페어링할 수 있고, 나중에는 `assistant pair`를 실행하면 돼요. 페어링을 해제하면 연결이 삭제돼요.

전체 가이드는 저장소에서 확인할 수 있어요: [시작하기](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
