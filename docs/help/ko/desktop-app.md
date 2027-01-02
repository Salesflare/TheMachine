---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 The Machine을 사용할 수 있어요. 별도 창으로 대시보드를 열고 화면 구석에 로봇을 표시해요.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
데스크톱 앱은 별도 창으로 대시보드를 열어요. 화면 구석에는 작은 로봇이 있어요. 로봇을 클릭하면 할 일을 추가하고, 메시지에 관해 물어보거나, 나에게 필요한 내용을 확인할 수 있어요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 받을 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 사용하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215). macOS 13을 사용하거나 스토어를 이용할 수 없는 경우: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu와 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch와 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**의 **앱**을 열면 세 가지 앱이 모두 표시되고, 사용 중인 컴퓨터에는 **이 컴퓨터**라고 표시돼요. Mac용은 Mac App Store를 열어요. **The Machine 더 알차게 사용하기** 할 일에는 **데스크톱 앱 다운로드**가 있어요. 사용 중인 컴퓨터에 맞는 앱을 다운로드하거나, Linux 설치 방법을 열어요. Machine에 앱으로 로그인하면 이 할 일이 사라져요. 휴대폰이나 데스크톱 앱 안에서는 이 항목이 표시되지 않아요.

## Windows

설치 프로그램을 열어요. 관리자 권한 없이 본인 계정에만 설치되며, Salesflare에서 서명한 앱이에요. WebView2를 사용한 적 없는 컴퓨터에서는 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 아래의 업데이트 항목을 참고하세요.

## Mac

Apple silicon 또는 Intel을 사용하는 macOS 14 이상에서는 Mac App Store에서 설치할 수 있어요. 스토어가 앱을 최신 상태로 유지해요.

zip 파일은 macOS 13 이상에서 사용할 수 있는 동일한 앱이에요. 압축을 풀고 The Machine을 Applications로 옮긴 다음, 그곳에서 열어요. macOS에서 인터넷에서 다운로드한 앱을 열 것인지 한 번 묻는 메시지가 표시돼요. **열기**를 선택하세요. 앱은 서명 및 공증을 받았으며 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 실행해 AppImage를 실행 파일로 만든 다음 시작해요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치하세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`을 실행하세요. WebKitGTK와 gtk-layer-shell이 함께 설치돼요.
- Arch와 Omarchy: PKGBUILD를 빈 폴더에 넣고 그 폴더에서 `makepkg -si`를 실행하세요. 해당 버전을 다운로드하고 파일에 있는 체크섬과 대조한 다음 설치해요. Omarchy에서 사용하는 Hyprland에서는 로봇이 별도 창 없이 다른 창 위에 표시돼요.

AppImage와 .deb에는 서명이 있어요. AppImage는 ~/Applications처럼 본인 폴더에 있을 때 자동으로 업데이트돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 새 버전이 나오면 로봇 메뉴에 **업데이트 준비됨…**이 표시되고, 설정에서 .deb 또는 PKGBUILD의 **다운로드**를 선택할 수 있어요. AppImage를 폴더에 압축 해제하면 자동 업데이트되지 않으니, AppImage를 그대로 사용하세요.

## 업데이트

Windows, 스토어 밖에서 사용하는 Mac, AppImage에서는 앱이 몇 시간마다 새 버전을 확인하고 다운로드해요. 앱 사용에 방해가 되지 않을 때 설치해요. 앱을 종료할 때, 앱을 시작한 직후, 또는 앱 창을 30분 동안 열지 않았을 때 설치돼요. 앱 창이 열려 있거나 회의를 녹음하는 동안에는 설치하지 않아요. 녹음이 끝날 때까지 업데이트를 기다려요.

바로 설치하려면 시계 옆의 앱 아이콘이나 앱 설정을 이용하세요. 업데이트가 끝나면 설정에 표시돼요.

## 다운로드 확인

모든 파일에는 GitHub 빌드 출처 정보가 있어요. 이를 통해 The Machine의 코드로 자체 워크플로를 사용해 빌드했는지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용하려면 `gh attestation verify <file> -R Salesflare/TheMachine`를 실행하세요.

Linux용 AppImage와 .deb에는 서명 파일도 함께 제공돼요. 파일 이름은 같고 `.sig`이 붙어 있어요. 서명에는 앱 업데이트를 확인하는 데 사용하는 키가 쓰여요. minisign으로 확인하는 방법은 [데스크톱 앱 README](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)에서 확인할 수 있어요.

## 로그인

처음 실행하면 로그인 화면이 열려요. 호스팅된 Machine이나 The Machine Network의 Machine에서는 브라우저에서 계정이 열리고, 로그인 후 앱으로 돌아와요. 자체 호스팅 Machine에서는 Tailscale 네트워크에 연결된 컴퓨터에서 Machine 주소를 입력해야 해요. Machine 자체가 실행 중인 컴퓨터(Linux 또는 macOS)에서는 Tailscale 없이 앱이 자동으로 로그인해요.

내 Machine의 페이지에는 앱을 화면 앞으로 가져오는 전용 링크 `computer.themachine.desktop://open`이 있을 수 있어요. 이 링크로는 앱이나 할 일 하나, 또는 설정 중이던 로그인만 열 수 있어요.

Todoist, Microsoft To Do 또는 Google Tasks의 작업에서 **Open in The Machine** 또는 **채팅**을 눌렀을 때 브라우저에서 열리는 경우, 데스크톱 앱을 사용하는 컴퓨터라면 **이 할 일을 데스크톱 앱에서 열까요?**라는 메시지가 표시돼요. **열기**를 누르면 데스크톱 앱에서 열려요. 브라우저 페이지도 계속 사용할 수 있어요.

TickTick에서 복사한 내용에 있는 **Open in The Machine** 링크도 같은 방식으로 작동해요.

대신 Chrome이나 Edge에서 대시보드를 앱처럼 사용하려면 [앱 설치하기](phone-app.md)를 참고하세요.

## 로봇

앱 창이 앞에 있으면 로봇이 숨겨지고, 다른 창이 앞에 오거나 앱을 최소화 또는 닫으면 다시 표시돼요. 모니터가 여러 대라면 앱 창이 있는 모니터에 표시돼요. 다른 곳으로 끌어 옮길 수도 있어요. Hyprland, Sway, KDE에서는 주 모니터에 표시돼요. 로봇을 켜거나 끄려면 **설정**(Ctrl+쉼표, Mac에서는 Command+쉼표)에서 **로봇 표시**를 선택하세요.

로봇 창에는 Machine이 다시 시작 중이거나 세 번 연속으로 응답하지 않는 경우가 표시돼요. Machine이 응답하면 메시지가 사라져요.

요청한 할 일이 준비되면 알림 대신 로봇이 손을 들어 알려줄 수 있어요. 시험 중인 기능이에요. 자세한 내용은 [알림](notifications.md#the-robot-raises-its-hand)을 참고하세요.

## 스크린샷으로 할 일 만들기

앱 메뉴에서 **스크린샷을 The Machine에 보내기**를 선택하세요. Windows에서는 시계 옆 앱 아이콘에 있고, Mac에서는 메뉴 막대에 있어요. 모든 시스템에서 로봇 메뉴에도 있어요. 로봇을 마우스 오른쪽 버튼으로 클릭하세요. 영역이나 창을 선택하면 이미지가 포함된 새 할 일이 열려요. Esc를 누르면 아무것도 캡처되지 않아요. 직접 추가하기 전까지는 아무것도 추가되지 않아요.

아니면 어떤 프로그램에서든 Ctrl+Shift+9를 누르세요. Mac에서는 Command-Shift-9를 누르면 돼요. **설정**에서 이 단축키를 끌 수 있어요. Linux의 Wayland에서는 기본적으로 꺼져 있어요. **설정**에서 켜면 데스크톱 환경에서 먼저 허용을 요청해요. 다른 프로그램에서 같은 단축키를 사용하면 그 프로그램이 계속 사용해요.

Mac에서는 macOS에서 The Machine이 화면을 녹화하도록 허용할지 한 번 물어봐요. 허용하지 않았다면 **시스템 설정** > **개인정보 보호 및 보안** > **화면 및 시스템 오디오 녹음**에서 허용하세요. Mac App Store 앱에서는 창이나 화면을 선택할 수 있고, macOS에서 아무것도 묻지 않아요. Windows에서도 아무것도 묻지 않아요. Linux에서는 데스크톱 환경에서 먼저 물어볼 수 있고, 스크린샷을 찍을 수 없는 데스크톱 환경도 있어요. 이 경우 메뉴에 항목이 표시되지 않아요.

## 회의 녹음

앱에서는 봇을 참여시키지 않고 통화를 녹음할 수 있어요. 마이크 소리와 컴퓨터에서 재생되는 소리를 한 트랙에 녹음해요. Linux에서는 사용할 수 있고, Machine에서 기능을 켜 둔 경우 Windows(64비트)와 Mac에서도 사용할 수 있어요.

통화를 녹음하려면 로봇을 마우스 오른쪽 버튼으로 클릭하거나 로봇 창을 열고 점 세 개를 클릭한 다음 **회의 녹음**을 선택하세요. Windows에서는 시계 옆 앱 아이콘에도 **회의 녹음**이 있고, Mac에서는 메뉴 막대의 앱 아이콘에 있어요.

캘린더에 있는 Zoom, Meet 또는 Teams 회의가 진행 중이면 로봇이 녹음할지 물어봐요. 로봇이 없으면 알림이 표시돼요. **녹음**을 선택하기 전에는 녹음하지 않아요. Zoom, Meet 또는 Teams에서 이미 메모를 가져오는 회의는 녹음 제안이 표시되지 않아요. 다른 사람이 주최하는 Zoom 회의는 제안이 표시돼요. Zoom에서는 본인이 주최한 회의의 메모만 제공하기 때문이에요.

녹음 중에는 로봇에 빨간 점과 시간이 표시돼요. 클릭하면 일시 중지하거나 중지할 수 있어요. 통화가 끝나면 녹음이 자동으로 중지되고, 최대 2시간이 지나도 중지돼요. 회의에 참석한 사람들에게 녹음 중임을 알려 주세요.

Machine은 30초 분량의 오디오 클립을 받아 텍스트만 보관하고, [워치](wear-os.md)에서 녹음한 경우와 같은 방식으로 메모와 할 일을 만들어요. 연결이 없으면 클립은 본인만 읽을 수 있는 상태로 컴퓨터에 보관되었다가 나중에 전송돼요. 녹음은 녹음할 때 로그인한 Machine으로만 전송돼요.

앱 알림은 대시보드의 **설정**에서 **알림**을 열고 **데스크톱** 열의 설정을 따릅니다. [알림](notifications.md)을 참고하세요.
