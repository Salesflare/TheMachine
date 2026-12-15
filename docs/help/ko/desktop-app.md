---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 사용하는 The Machine이에요. 별도 창에서 대시보드를 열고, 화면 한쪽 구석에 로봇을 띄워요.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f50c30793d8fa77c
---
데스크톱 앱은 별도 창에서 대시보드를 열어요. 화면 한쪽 구석에는 작은 로봇이 있어요. 로봇을 클릭해 할 일을 추가하거나, 메시지에 관해 질문하거나, 나를 위한 내용을 확인할 수 있어요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 다운로드할 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 실행하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215). macOS 13을 사용하거나 App Store를 이용할 수 없는 경우: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu 및 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch 및 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**의 **앱**을 열면 세 가지 버전이 모두 표시되고, 사용 중인 컴퓨터에는 **이 컴퓨터**라고 표시돼요. Mac에서는 Mac App Store가 열려요. **The Machine 더 알차게 사용하기** 할 일에는 **데스크톱 앱 다운로드**가 있어요. 사용 중인 컴퓨터에 맞는 앱을 다운로드하거나, 아래 Linux 설치 방법을 열 수 있어요. 앱에서 내 Machine에 로그인하면 이 할 일이 사라져요. 휴대폰이나 데스크톱 앱에서는 표시되지 않아요.

## Windows

설치 프로그램을 열어 주세요. 관리자 권한 없이 내 계정에만 설치되고, Salesflare에서 서명한 앱이에요. WebView2를 사용한 적 없는 컴퓨터에서는 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 아래 업데이트 내용을 참고해 주세요.

## Mac

Apple silicon 또는 Intel이 탑재된 Mac에서 macOS 14 이상을 사용한다면 Mac App Store에서 다운로드해 주세요. App Store에서 최신 상태로 유지해요.

zip 파일에는 macOS 13 이상에서 사용할 수 있는 같은 앱이 들어 있어요. 압축을 풀고 The Machine을 Applications로 옮긴 다음 그곳에서 열어 주세요. macOS에서 인터넷에서 다운로드한 앱을 열지 한 번 물어봐요. 열기를 선택해 주세요. 앱은 서명 및 공증을 거쳤고, 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 실행해 AppImage에 실행 권한을 부여한 다음 시작해 주세요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치해 주세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`을 실행해 주세요. WebKitGTK와 gtk-layer-shell이 함께 설치돼요.
- Arch 및 Omarchy: 빈 폴더에 PKGBUILD를 넣고 그 폴더에서 `makepkg -si`를 실행해 주세요. 해당 버전을 다운로드하고 파일에 있는 체크섬으로 확인한 다음 설치해요. Omarchy처럼 Hyprland를 사용하는 경우 로봇은 별도 창 없이 다른 창 위에 표시돼요.

AppImage를 ~/Applications 같은 내 폴더에 두면 자동으로 업데이트돼요. .deb와 Arch 패키지는 apt와 pacman을 통해 관리돼요. 새 버전이 나오면 설정에 표시되고, .deb 또는 PKGBUILD를 다운로드할 수 있어요. 폴더에 압축을 푼 AppImage는 자동으로 업데이트되지 않아요. AppImage를 그대로 사용해 주세요.

## 업데이트

Windows, App Store를 거치지 않고 설치한 Mac, AppImage에서는 앱이 몇 시간마다 새 버전을 확인하고 다운로드해요. 앱을 종료할 때, 시작 직후 또는 앱 창이 30분 동안 하나도 열려 있지 않을 때처럼 방해가 되지 않는 시점에 설치해요. 창이 하나라도 열려 있으면 설치하지 않아요.

바로 설치하려면 시계 옆에 있는 앱 아이콘이나 앱의 설정을 사용해 주세요. 업데이트가 끝나면 앱의 설정에 안내가 표시돼요.

## 다운로드 확인하기

모든 파일에는 GitHub 빌드 출처 정보가 있어요. 이 정보로 The Machine의 코드에서 자체 워크플로를 통해 빌드된 파일인지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용한다면 `gh attestation verify <file> -R Salesflare/TheMachine`를 실행해 주세요.

## 로그인

처음 실행하면 로그인 화면이 열려요. 호스팅된 Machine이나 The Machine Network의 Machine을 사용하면 브라우저에서 계정이 열리고, 로그인 후 앱으로 돌아와요. 직접 호스팅하는 Machine은 Tailscale 네트워크에 연결된 컴퓨터에서 Machine의 주소를 입력해야 해요. 내 Machine이 실행 중인 컴퓨터(Linux 또는 macOS)에서는 Tailscale 없이 앱에 자동으로 로그인돼요.

내 Machine의 페이지에 앱을 앞으로 불러오는 전용 링크를 추가할 수 있어요. `computer.themachine.desktop://open` 링크를 열면 앱이나 앱에 있는 할 일 하나만 열려요.

Todoist, Microsoft To Do 또는 Google Tasks의 작업에서 **The Machine에서 열기** 또는 **채팅**을 눌렀을 때 브라우저에서 열리면, 데스크톱 앱을 사용하는 컴퓨터에서는 페이지에 **이 할 일을 데스크톱 앱에서 열까요?**라고 표시돼요. **열기**를 누르면 앱에서 열려요. 브라우저 페이지도 계속 사용할 수 있어요.

Chrome이나 Edge에서 대시보드를 앱처럼 사용하려면 [앱 설치](phone-app.md)를 참고해 주세요.

## 로봇

앱 창이 앞에 있으면 로봇이 사라지고, 다른 창이 앞에 오거나 앱을 최소화하거나 닫으면 다시 나타나요. 모니터가 여러 대라면 로봇은 앱 창이 있는 모니터에 표시돼요. 로봇을 다른 곳으로 끌어 옮길 수도 있어요. Hyprland, Sway, KDE에서는 기본 모니터에 표시돼요. 로봇을 표시하거나 숨기려면 설정(Ctrl+쉼표, Mac에서는 Command-쉼표)에서 로봇 표시를 선택해 주세요.

내 Machine이 다시 시작 중이거나 세 번 연속 응답하지 않으면 로봇의 상자에 안내가 표시돼요. Machine이 응답하면 안내가 사라져요.

## 회의 녹음

Linux에서는 봇이 회의에 참여하지 않아도 통화를 녹음할 수 있어요. 마이크 소리와 컴퓨터에서 재생되는 소리를 하나의 트랙으로 녹음해요.

캘린더에 있는 Zoom, Meet 또는 Teams 회의가 진행 중이면 로봇이 녹음할지 물어봐요. 로봇이 없으면 알림이 표시돼요. 녹음을 선택하기 전에는 절대 녹음하지 않아요. Zoom, Meet 또는 Teams에서 이미 메모를 가져오는 회의는 녹음 옵션으로 제공되지 않아요. 로봇 메뉴에서 회의 녹음을 선택하면 어떤 통화든 녹음할 수 있어요.

녹음 중에는 로봇에 빨간 점과 시간이 표시돼요. 클릭하면 일시 중지하거나 중지할 수 있어요. 통화가 끝나거나 2시간이 지나면 자동으로 중지돼요. 회의에 참석한 사람들에게 녹음 중이라고 알려 주세요.

내 Machine은 30초 분량의 소리를 받아 텍스트만 보관하고, [워치](wear-os.md)에서 녹음한 경우와 마찬가지로 메모와 할 일을 만들어요. 인터넷에 연결되지 않으면 클립은 컴퓨터에 저장돼요. 나만 읽을 수 있고, 연결되면 전송돼요. 녹음은 녹음할 때 로그인되어 있던 Machine으로만 전송돼요.

앱 알림은 대시보드의 **설정**에서 **알림**을 열고 **데스크톱** 열을 확인해 주세요. [알림](notifications.md)을 참고해 주세요.
