---
title: 내 컴퓨터에서 실행하기
area: getting-started
summary: Linux, macOS 또는 Windows에 오픈소스 앱을 설치하세요. 직접 선택한 모델과 내 데이터를 사용하며 무료예요.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
내 컴퓨터에서 The Machine을 무료로 실행해 보세요. 오픈소스(AGPL)이며, 데이터는 내 컴퓨터에 보관돼요. 설치하려면 터미널이 필요하지만, 계정을 연결할 때는 필요 없어요.

## 필요한 항목

- AI: ChatGPT 또는 Claude 요금제, 아니면 API 키
- Python 3.12 이상, Node.js 24(24.16 이상) 또는 26.1 이상. 25는 지원하지 않아요.
- 휴대폰에서 대시보드에 접속하려면 Tailscale이 필요해요.
- 일반 사용자 계정(root 계정 제외)

## 설치하기

Linux 또는 macOS에서 설치하세요(macOS는 베타 버전이에요).

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

Windows에서는(베타 버전) WSL2에서 실행돼요. PowerShell에서 `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`을 실행하세요. Ubuntu와 앱에 필요한 항목을 WSL2에 설치한 다음 `./install.sh`를 실행해요.

유료 Claude 요금제를 사용하고 있고, 여기에서 Claude Code에 이미 로그인했나요? 설치 프로그램에서 내 Machine이 해당 계정을 사용해도 되는지 물어봐요. 허용하면 모델에 다시 로그인할 필요가 없어요. 그렇지 않으면 대시보드에서 AI를 선택하세요. [AI 선택하기](choose-your-ai.md)를 참고하세요.

이 컴퓨터에서 이미 OpenClaw를 사용하고 있나요? 내 Machine이 OpenClaw와 연동되며, OpenClaw의 모델과 로그인 정보를 사용해요.

설치 프로그램이 계정을 찾아 하나씩 연결하고, 기능을 켜기 전에 지난주 기록을 미리 보여줘요.

## 설치 후

- 메일 연결하기: **할 일** 맨 위에서 **Gmail**(또는 **Outlook**)을 누른 다음 **이 Machine 페어링**을 눌러 계정을 연결하세요. 계정이 없다면 바로 아래에 **내 앱 사용**이 있어요.
- 그런 다음 **Google로 로그인**을 누르세요(Outlook은 **Microsoft로 로그인**). 메일과 캘린더가 함께 연결돼요.
- 미리 보기를 건너뛰었다면 AI가 간단한 테스트를 통과하고 첫 번째 메일이 도착하는 즉시 내 Machine이 처음으로 살펴보기 시작해요. **할 일**에서 진행 상황을 확인할 수 있고, 완료되면 읽은 내용도 볼 수 있어요.
- 다른 소스를 연결하려면 **연결**을 누른 다음 소스 종류를 선택하세요. 직접 만든 Google 클라이언트나 Entra 앱을 사용하려면 터미널에서 `assistant connect`를 실행하세요.
- 내 Machine이 실행되는 컴퓨터에서 `assistant open`을 실행하면 Tailscale 없이 대시보드를 열 수 있어요. 처음 설치할 때는 마지막에 대시보드가 자동으로 열려요. 브라우저는 마지막으로 사용한 뒤 30일 동안 로그인 상태를 유지해요. `assistant open --sign-out`을 실행하면 로그아웃돼요. 아직 Mac이나 Windows에서는 테스트하지 않았어요.
- `assistant doctor`을 실행해 전체 상태를 확인하세요. 문제가 있으면 각각 해결 방법을 표시해요.
- 최신 서명 릴리스를 설치하고, 아무 작업도 실행 중이지 않을 때 매일 밤 서명된 릴리스만으로 업데이트해요. Linux와 Windows에서는 시스템 타이머를, Mac에서는 백그라운드 작업을 사용해요. 밤새 잠자기 상태였던 Mac은 깨어나면 업데이트돼요. 업데이트에 실패하거나 내 Machine이 일주일 동안 최신 상태가 아니면 할 일에 표시돼요. 직접 업데이트하려면 config.json에서 `"auto_update": false`를 설정한 다음 `./install.sh`을 다시 실행하세요.
- 계정에 연결하면 로그인 후 휴대폰 앱에서 내 Machine을 열 수 있어요. 설치 프로그램 마지막에 휴대폰 앱을 안내하고, 나중에 설치하려면 `assistant pair`을 실행하세요. 연결을 해제하려면 `assistant unpair`를 실행하세요.

전체 안내는 저장소에서 확인할 수 있어요. [시작하기](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
