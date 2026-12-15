---
title: 내 컴퓨터에서 실행하기
area: getting-started
summary: Linux, macOS 또는 Windows에 오픈소스 앱을 설치해요. 무료로 사용할 수 있고, 모델과 데이터는 직접 관리해요.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
내 컴퓨터에서 The Machine을 무료로 실행해 보세요. 오픈소스(AGPL)이며, 데이터는 직접 관리해요. 설치하려면 터미널이 필요해요. 계정 연결에는 필요하지 않아요.

## 필요한 항목

- OpenClaw 2026.11.10 이상. The Machine이 사용하는 오픈소스 에이전트예요. 설치 프로그램에서 설치할 수 있어요.
- Python 3.12 이상, Node.js 24(24.22.1 이상) 또는 26.12.1 이상. 25는 사용할 수 없어요.
- 휴대폰에서 대시보드에 접속하려면 Tailscale이 필요해요.
- root가 아닌 일반 사용자 계정

## 설치하기

Linux 또는 macOS에서 설치해요(macOS는 베타 버전이에요).

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windows에서는 베타 버전인 WSL2 안에서 실행돼요. PowerShell에서 `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`을 실행해요. Ubuntu와 앱에 필요한 모든 항목을 WSL2에 설치한 다음 `./install.sh`를 실행해요.

이미 이 환경에서 Claude Code에 로그인했고, 유료 Claude 요금제를 사용 중인가요? 설치 프로그램에서 내 Machine이 해당 요금제를 사용해도 되는지 물어봐요. 그러면 모델에 다시 로그인하지 않아도 돼요.

설치 프로그램이 계정을 찾아 하나씩 연결하고, 기능을 활성화하기 전에 지난주 데이터를 미리 보여 줘요.

## 설치 후

- 메일 연결하기: **할 일** 상단에서 **Gmail**(또는 **Outlook**)을 누른 다음 **이 Machine 연결**을 눌러 계정에 연결해요. 계정이 없다면 바로 아래에 **내 앱 사용**이 있어요.
- 그런 다음 **Google로 로그인**을 눌러요. Outlook을 사용하는 경우 **Microsoft로 로그인**을 눌러요. 메일과 캘린더가 함께 연결돼요.
- 다른 소스를 연결하려면 **연결**을 누른 다음 소스 종류를 선택해요. 직접 만든 Google 클라이언트 또는 Entra 앱을 사용하려면 터미널에서 `assistant connect`를 실행해요.
- 내 Machine이 실행되는 컴퓨터에서 `assistant open`을 실행하면 Tailscale 없이 대시보드를 열 수 있어요. 처음 설치하면 마지막 단계에서 대시보드가 열려요. 브라우저에서는 마지막으로 사용한 시점부터 30일 동안 로그인 상태가 유지돼요. `assistant open --sign-out`을 실행하면 로그아웃돼요. Mac이나 Windows에서는 아직 테스트하지 않았어요.
- `assistant doctor`을 실행해 모든 항목을 확인해요. 문제가 있으면 각각의 해결 방법을 출력해요.
- 최신 서명된 릴리스가 설치되고, 아무 작업도 실행 중이지 않을 때 매일 밤 서명된 릴리스만 자동으로 업데이트돼요. Linux와 Windows에서는 시스템 타이머가, Mac에서는 백그라운드 작업이 업데이트를 처리해요. 밤새 잠자기 상태였던 Mac은 깨어나면 업데이트돼요. 업데이트에 실패하거나 일주일 동안 내 Machine이 최신 상태가 아니면 할 일에 표시돼요. 직접 업데이트하려면 config.json에서 `"auto_update": false`를 설정한 다음 `./install.sh`을 다시 실행해요.
- 계정에 연결하면 로그인 후 휴대폰 앱에서 열려요. 설치 프로그램 마지막 단계에서 연결할 수 있고, 나중에 연결하려면 `assistant pair`을 실행해요. 연결을 취소하려면 `assistant unpair`를 실행해요.

전체 가이드는 저장소에서 확인할 수 있어요: [시작하기](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
