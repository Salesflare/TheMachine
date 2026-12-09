---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 The Machine을 사용해 보세요. 별도 창에서 대시보드를 열고 화면 한쪽 구석에 로봇을 띄울 수 있어요.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
데스크톱 앱은 별도 창에서 대시보드를 열어요. 화면 한쪽 구석에는 작은 로봇이 표시돼요. 로봇을 클릭하면 할 일을 추가하거나, 메시지에 관해 질문하거나, 나를 위한 내용을 확인할 수 있어요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 다운로드할 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 실행하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215). macOS 13을 사용하거나 스토어를 이용할 수 없는 경우: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu 및 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), 또는 Arch 및 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 확인할 수 있어요. 컴퓨터에서 **설정**, **앱**을 열면 세 가지 앱이 모두 표시되고, 사용 중인 컴퓨터에는 **이 컴퓨터**가 표시돼요. Mac용 앱을 선택하면 Mac App Store가 열려요. **The Machine 더 알차게 사용하기** 할 일에는 **데스크톱 앱 다운로드**가 있어요. 이 항목을 선택하면 컴퓨터에 맞는 앱을 다운로드하거나 아래의 Linux 설치 방법을 볼 수 있어요. 앱에서 Machine에 로그인하면 이 항목은 사라져요. 휴대폰이나 데스크톱 앱에서는 둘 다 표시되지 않아요.

## Windows

설치 프로그램을 열어 주세요. 관리자 권한 없이 본인만 사용할 수 있도록 설치되며, Salesflare가 서명했어요. WebView2를 사용한 적 없는 컴퓨터에서는 준비에 몇 초 더 걸리고, 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 아래의 업데이트 섹션을 참고하세요.

## Mac

Apple silicon 또는 Intel이 탑재된 Mac에서 macOS 14 이상을 사용한다면 Mac App Store에서 다운로드할 수 있어요. 스토어에서 최신 버전으로 자동 업데이트돼요.

zip 파일에는 macOS 13 이상에서 사용할 수 있는 동일한 앱이 들어 있어요. 압축을 풀고 The Machine을 Applications로 옮긴 다음 그곳에서 열어 주세요. macOS에서 인터넷에서 다운로드한 앱을 열지 묻는 메시지가 한 번 표시돼요. **열기**를 선택해 주세요. 앱은 서명 및 공증을 거쳤으며 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 실행해 AppImage에 실행 권한을 부여한 다음 시작하세요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치하세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`을 실행하세요. WebKitGTK와 gtk-layer-shell이 함께 설치돼요.
- Arch 및 Omarchy: PKGBUILD를 빈 폴더에 넣고 그 폴더에서 `makepkg -si`를 실행하세요. 해당 버전을 다운로드하고 파일에 있는 체크섬과 비교한 다음 설치해요. Omarchy의 기본 설정처럼 Hyprland를 사용하면 로봇이 별도 창 없이 다른 창 위에 표시돼요.

AppImage를 ~/Applications 같은 내 폴더에 두면 자동으로 업데이트돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 새 버전이 나오면 **설정**에 표시되며, .deb 또는 PKGBUILD를 다운로드할 수 있어요. 폴더에 압축을 푼 AppImage는 자동으로 업데이트되지 않아요. AppImage를 압축을 풀지 않은 상태로 사용하세요.

## 업데이트

Windows, 스토어 외부에서 사용하는 Mac, AppImage에서는 앱이 몇 시간마다 새 버전을 확인하고 다운로드해요. 앱 사용을 방해하지 않는 시점에 설치돼요. 앱을 종료할 때, 앱이 시작된 직후, 또는 앱 창을 30분 동안 열지 않았을 때 설치돼요. 창이 열려 있는 동안에는 업데이트를 설치하지 않아요.

바로 설치하려면 시계 옆의 앱 아이콘이나 앱의 **설정**을 사용하세요. 업데이트가 끝나면 앱의 **설정**에 표시돼요.

## 다운로드 확인

모든 파일에는 GitHub 빌드 출처 정보가 포함돼 있어요. 이 정보로 The Machine 자체 워크플로에서 The Machine 코드를 빌드했는지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용하려면 다음을 실행하세요. `gh attestation verify <file> -R Salesflare/TheMachine`.

## 로그인

처음 실행하면 로그인 화면이 열려요. 호스팅된 Machine이나 The Machine Network의 Machine을 사용하는 경우 브라우저에서 계정이 열리고, 로그인 후 앱으로 돌아와요. 셀프 호스팅 Machine을 사용하려면 Tailscale 네트워크에 연결된 컴퓨터에서 해당 Machine의 주소를 입력해야 해요.

내 Machine의 페이지에 전용 링크를 추가하면 앱을 앞으로 가져올 수 있어요. 링크는 `computer.themachine.desktop://open`예요. 이 링크를 열면 앱이나 앱에 있는 할 일 하나만 열려요.

Todoist, Microsoft To Do 또는 Google Tasks의 할 일에서 **The Machine에서 열기** 또는 **채팅**을 선택하면 브라우저에서 열려요. 데스크톱 앱을 사용하는 컴퓨터라면 페이지에 **이 할 일을 데스크톱 앱에서 열까요?**라고 표시돼요. **열기**를 선택하면 데스크톱 앱에서 열려요. 브라우저 페이지도 계속 사용할 수 있어요.

대신 Chrome이나 Edge에서 대시보드를 앱으로 사용하려면 [앱 설치](phone-app.md)를 참고하세요.

## 로봇

앱 창이 앞으로 나오면 로봇이 사라졌다가 다른 창이 앞으로 나오거나 앱을 최소화 또는 닫으면 다시 나타나요. 모니터가 여러 대라면 앱 창이 있는 모니터에 표시돼요. 원하는 위치로 드래그할 수도 있어요. Hyprland, Sway, KDE에서는 기본 모니터에 표시돼요. 로봇을 켜거나 끄려면 **설정**(Ctrl+comma, Mac에서는 Command-comma)에서 로봇 표시를 선택하세요.

로봇 상자에는 내 Machine이 다시 시작 중이거나 세 번 연속 응답하지 않을 때 알림이 표시돼요. 응답이 오면 메시지가 사라져요.

## 회의 녹음

Linux에서는 봇을 회의에 참여시키지 않고 앱으로 통화를 녹음할 수 있어요. 마이크와 컴퓨터에서 재생되는 소리를 하나의 트랙에 담아요.

캘린더에 있는 Zoom, Meet 또는 Teams 회의가 진행 중이면 로봇이 녹음할지 물어봐요. 로봇이 없는 경우에는 알림이 표시돼요. **녹음**을 선택하기 전에는 녹음하지 않아요. Zoom, Meet 또는 Teams에서 이미 메모를 가져오는 회의는 녹음 제안이 표시되지 않아요. 로봇 메뉴에서 회의 녹음을 선택하면 어떤 통화든 녹음할 수 있어요.

녹음 중에는 로봇에 빨간 점과 시간이 표시돼요. 클릭하면 일시 중지하거나 중지할 수 있어요. 통화가 끝나면 자동으로 중지되고, 최대 2시간이 지나도 중지돼요. 회의 참석자에게 녹음 중이라고 알려 주세요.

내 Machine은 소리를 30초 단위로 받아 텍스트만 보관하고, [워치](wear-os.md)에서 녹음할 때처럼 메모와 할 일을 만들어요. 연결이 끊기면 클립은 컴퓨터에 저장돼요. 본인만 읽을 수 있으며 연결되면 나중에 전송돼요. 녹음은 녹음 당시 로그인되어 있던 Machine에만 전송돼요.

앱 알림은 대시보드의 **설정**에서 **알림** 아래 **데스크톱** 열 설정을 따라요. [알림](notifications.md)을 참고하세요.
