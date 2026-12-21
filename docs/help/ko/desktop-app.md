---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 사용하는 The Machine이에요. 별도 창에서 대시보드를 열고 화면 한쪽에 로봇을 표시해요.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
데스크톱 앱은 별도 창에서 대시보드를 열어요. 화면 한쪽에 작은 로봇이 있어요. 로봇을 클릭해 할 일을 추가하거나, 메시지에 대해 물어보거나, 나를 위한 항목을 확인할 수 있어요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 받을 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 사용하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215). macOS 13을 사용하거나 스토어를 이용할 수 없다면 [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)을 사용하세요.
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu와 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch와 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**의 **앱**을 열면 세 가지 앱이 모두 표시되고, 사용 중인 컴퓨터에는 **이 컴퓨터**가 표시돼요. Mac에서는 Mac App Store가 열려요. **The Machine 더 알차게 사용하기** 할 일에서 **데스크톱 앱 다운로드**를 선택하면 컴퓨터에 맞는 앱을 다운로드하거나 아래 Linux 설치 방법을 볼 수 있어요. 앱에서 Machine에 로그인하면 이 할 일이 사라져요. 휴대폰이나 데스크톱 앱에서는 표시되지 않아요.

## Windows

설치 파일을 열어요. 관리자 권한 없이 본인만 사용할 수 있도록 설치되며, Salesflare의 서명이 있어요. WebView2를 사용한 적 없는 컴퓨터에서는 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 아래의 업데이트를 참고하세요.

## Mac

Apple silicon 또는 Intel이 탑재된 macOS 14 이상 Mac에서는 Mac App Store에서 다운로드할 수 있어요. 스토어에서 최신 버전으로 유지해 줘요.

zip 파일에는 macOS 13 이상에서 사용할 수 있는 동일한 앱이 들어 있어요. 압축을 풀고 The Machine을 Applications로 옮긴 다음 그곳에서 열어요. macOS에서 인터넷으로 받은 앱을 열지 확인하는 메시지가 한 번 표시돼요. **열기**를 선택하세요. 앱에는 서명과 공증이 있으며, 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 실행해 AppImage에 실행 권한을 부여한 다음 시작하세요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치하세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`을 실행하세요. WebKitGTK와 gtk-layer-shell도 함께 설치돼요.
- Arch와 Omarchy: PKGBUILD를 빈 폴더에 넣고 그 폴더에서 `makepkg -si`를 실행하세요. 해당 버전을 다운로드하고 파일의 체크섬과 대조한 다음 설치해요. Omarchy의 기본 환경인 Hyprland에서는 로봇이 별도 창 없이 다른 창 위에 표시돼요.

AppImage와 .deb에는 서명이 있어요. AppImage는 ~/Applications처럼 내 폴더에 있으면 자동으로 업데이트돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 새 버전이 나오면 로봇 메뉴에 업데이트 준비됨…이 표시되고, .deb 또는 PKGBUILD의 경우 설정에서 다운로드할 수 있어요. AppImage를 폴더에 압축 해제하면 자동으로 업데이트되지 않아요. 압축을 풀지 않은 AppImage를 사용하세요.

## 업데이트

Windows, 스토어 외부에서 설치한 Mac 앱, AppImage는 몇 시간마다 새 버전을 확인하고 다운로드해요. 앱 사용에 지장이 없을 때 설치해요. 앱을 종료할 때, 앱을 시작한 직후, 또는 앱 창이 30분 동안 열려 있지 않을 때 설치돼요. 앱 창이 열려 있는 동안에는 설치하지 않아요.

바로 설치하려면 시계 옆에 있는 앱 아이콘이나 앱의 설정을 사용하세요. 업데이트가 끝나면 앱 설정에 완료 메시지가 표시돼요.

## 다운로드 확인

모든 파일에는 GitHub 빌드 출처 정보가 있어요. 이 정보에서 The Machine의 코드로 자체 워크플로를 통해 빌드됐는지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용하려면 `gh attestation verify <file> -R Salesflare/TheMachine`를 실행하세요.

Linux용 AppImage와 .deb에는 옆에 서명 파일도 있어요. 파일 이름은 같고 끝에 `.sig`이 붙어요. 앱 업데이트를 확인할 때 사용하는 키로 서명돼요. minisign으로 확인하는 방법은 [데스크톱 앱 README](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)를 참고하세요.

## 로그인

처음 실행하면 로그인 창이 열려요. 호스팅된 Machine이나 The Machine Network의 Machine에서는 브라우저에서 계정을 열고 앱으로 돌아와요. 자체 호스팅 Machine에서는 Tailscale 네트워크에 연결된 컴퓨터에서 해당 Machine의 주소를 입력해야 해요. Machine이 실행 중인 컴퓨터(Linux 또는 macOS)에서는 Tailscale 없이 자동으로 로그인돼요.

Machine 페이지의 링크로 앱을 앞으로 가져올 수 있어요. 링크 형식은 `computer.themachine.desktop://open`이에요. 링크를 열면 앱이나 앱에 있는 할 일만 열려요.

Todoist, Microsoft To Do 또는 Google Tasks에서 작업의 **The Machine에서 열기** 또는 **채팅**을 선택했을 때 브라우저에서 열리는 경우, 데스크톱 앱을 사용하는 컴퓨터라면 **이 할 일을 데스크톱 앱에서 열까요?**라는 메시지가 표시돼요. **열기**를 선택하면 데스크톱 앱에서 열려요. 브라우저 페이지도 계속 사용할 수 있어요.

TickTick 복사본 본문에 있는 **The Machine에서 열기** 링크도 같은 방식으로 작동해요.

대신 Chrome 또는 Edge에서 대시보드를 앱으로 사용하려면 [앱 설치](phone-app.md)를 참고하세요.

## 로봇

앱 창이 앞에 있으면 로봇이 사라지고, 다른 창이 앞에 오거나 앱 창을 최소화하거나 닫으면 다시 나타나요. 모니터가 여러 대라면 앱 창이 있는 모니터에 표시돼요. 다른 곳으로 드래그해 옮길 수도 있어요. Hyprland, Sway, KDE에서는 기본 모니터에 표시돼요. 로봇을 켜거나 끄려면 설정(Ctrl+comma, Mac에서는 Command-comma)에서 **로봇 표시**를 선택하세요.

로봇 창에는 Machine이 다시 시작 중이거나 세 번 연속 응답하지 않는 경우가 표시돼요. 응답이 돌아오면 메시지가 사라져요.

## 회의 녹음

앱에서는 봇을 회의에 참여시키지 않고 통화를 녹음할 수 있어요. 마이크 소리와 컴퓨터에서 재생되는 소리를 한 트랙으로 녹음해요. Linux에서는 사용할 수 있고, Machine에서 켜 둔 경우 Windows(64비트)와 Mac에서도 사용할 수 있어요.

통화를 녹음하려면 로봇을 마우스 오른쪽 버튼으로 클릭하거나 로봇 창을 열고 점 세 개를 클릭한 다음 **회의 녹음**을 선택하세요. Windows에서는 시계 옆 앱 아이콘에도 **회의 녹음**이 있고, Mac에서는 메뉴 막대의 앱 아이콘에 있어요.

캘린더에 있는 Zoom, Meet 또는 Teams 회의가 진행 중이면 로봇에서 녹음할지 물어봐요. 로봇을 사용하지 않으면 알림으로 물어봐요. **녹음**을 선택하기 전까지는 녹음하지 않아요. Zoom, Meet 또는 Teams에서 이미 메모를 가져오는 회의는 녹음 대상으로 표시되지 않아요. 다른 사람이 주최하는 Zoom 회의는 표시돼요. Zoom에서는 내가 주최한 회의의 메모만 제공하기 때문이에요.

녹음 중에는 로봇에 빨간 점과 시간이 표시돼요. 로봇을 클릭하면 일시 중지하거나 중지할 수 있어요. 통화가 끝나면 자동으로 녹음이 중지되고, 최대 2시간까지만 녹음돼요. 회의 참석자에게 녹음 중이라고 알려 주세요.

Machine은 30초 분량으로 소리를 받아 텍스트만 보관하고, [워치](wear-os.md)에서 녹음한 것과 같은 방식으로 메모와 할 일을 만들어요. 연결이 끊기면 클립은 컴퓨터에 저장돼요. 본인만 읽을 수 있으며, 연결되면 전송돼요. 녹음은 녹음할 때 로그인했던 Machine으로만 전송돼요.

앱 알림은 대시보드의 **설정**에서 **알림**의 **데스크톱** 열 설정을 따라요. 자세한 내용은 [알림](notifications.md)을 참고하세요.
