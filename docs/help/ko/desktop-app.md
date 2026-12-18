---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 The Machine을 사용해 보세요. 별도 창에서 대시보드를 열고 화면 한쪽에서 로봇을 사용할 수 있어요.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
데스크톱 앱을 열면 별도 창에서 대시보드를 볼 수 있어요. 화면 한쪽에는 작은 로봇이 표시돼요. 로봇을 클릭하면 할 일을 추가하거나, 메시지에 관해 질문하거나, 나를 위한 항목을 확인할 수 있어요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 다운로드할 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상이 설치된 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215)에서 다운로드하세요. macOS 13을 사용하거나 스토어를 이용할 수 없다면 [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)을 다운로드하세요.
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu 및 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch 및 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**의 **앱**을 열면 세 가지 앱이 모두 표시되고, 사용 중인 컴퓨터에는 **이 컴퓨터**라고 표시돼요. Mac에서는 Mac App Store가 열려요. **The Machine 더 알차게 사용하기** 할 일에서 **데스크톱 앱 다운로드**를 선택하면 사용 중인 컴퓨터에 맞는 앱을 다운로드하거나 아래의 Linux 설치 방법을 열 수 있어요. 앱에서 내 Machine에 로그인하면 이 할 일은 사라져요. 휴대폰이나 데스크톱 앱에서는 이 항목들이 표시되지 않아요.

## Windows

설치 프로그램을 여세요. 관리자 권한 없이 나만 사용할 수 있도록 설치되며, Salesflare에서 서명한 프로그램이에요. WebView2를 사용한 적 없는 컴퓨터에서는 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 아래의 업데이트 항목을 참고하세요.

## Mac

Apple silicon 또는 Intel을 탑재한 Mac에서 macOS 14 이상을 사용한다면 Mac App Store에서 다운로드하세요. 스토어에서 최신 버전으로 유지해 줘요.

zip 파일에는 macOS 13 이상에서 사용할 수 있는 동일한 앱이 들어 있어요. 압축을 풀고 The Machine을 Applications로 옮긴 다음 그곳에서 여세요. macOS에서 인터넷에서 다운로드한 앱을 열 것인지 한 번 확인해요. **열기**를 선택하세요. 앱은 서명 및 공증을 받았으며 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 사용해 AppImage를 실행 가능하게 만든 다음 실행하세요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치하세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK와 gtk-layer-shell이 함께 설치돼요.
- Arch 및 Omarchy: PKGBUILD를 빈 폴더에 넣고 그 폴더에서 `makepkg -si`를 실행하세요. 해당 버전을 다운로드하고 파일에 있는 체크섬과 대조해 확인한 다음 설치해요. Omarchy의 기본 환경인 Hyprland에서는 로봇이 별도 창 없이 다른 창 위에 표시돼요.

AppImage와 .deb에는 서명이 있어요. AppImage는 ~/Applications처럼 내 폴더에 있으면 자동으로 업데이트돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 새 버전이 나오면 로봇 메뉴에 업데이트 준비 완료…라고 표시되고, 설정에서 .deb 또는 PKGBUILD를 다운로드할 수 있어요. AppImage를 폴더에 압축 해제하면 자동으로 업데이트되지 않으니, 압축 해제하지 않은 AppImage를 사용하세요.

## 업데이트

Windows, 스토어 외부에서 사용하는 Mac, AppImage에서는 앱이 몇 시간마다 새 버전을 확인하고 다운로드해요. 앱 사용에 방해가 되지 않을 때 설치해요. 앱을 종료할 때, 앱이 시작된 직후, 또는 앱 창을 30분 동안 열지 않았을 때 설치돼요. 창이 하나라도 열려 있으면 업데이트를 설치하지 않아요.

바로 설치하려면 시계 옆에 있는 앱 아이콘이나 앱의 설정을 사용하세요. 업데이트가 끝나면 설정에 완료됐다고 표시돼요.

## 다운로드 확인

각 파일에는 GitHub 빌드 출처 정보가 있어요. 이 정보에서 The Machine의 코드가 자체 워크플로를 통해 빌드됐음을 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용하려면 `gh attestation verify <file> -R Salesflare/TheMachine`를 실행하세요.

Linux AppImage와 .deb에는 파일 옆에 서명 파일도 있어요. 파일 이름은 같고 `.sig`이 붙어요. 서명에는 앱 업데이트를 확인할 때 사용하는 키가 쓰여요. minisign으로 확인하는 방법은 [데스크톱 앱 README](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)를 참고하세요.

## 로그인

처음 실행하면 로그인 창이 열려요. 호스팅된 Machine이나 The Machine Network에 있는 Machine을 사용하는 경우 브라우저에서 계정 페이지를 연 다음 앱으로 돌아와요. 자체 호스팅한 Machine에는 Tailscale 네트워크의 컴퓨터에서 사용할 수 있는 주소가 필요해요. Machine 자체를 실행하는 컴퓨터(Linux 또는 macOS)에서는 Tailscale 없이 앱이 자동으로 로그인해요.

내 Machine의 페이지에서 전용 링크 `computer.themachine.desktop://open`를 사용해 앱을 앞으로 가져올 수 있어요. 이 링크는 앱이나 앱에 있는 할 일만 열어요.

Todoist, Microsoft To Do 또는 Google Tasks의 작업에서 **The Machine에서 열기** 또는 **채팅**을 선택했을 때, 데스크톱 앱을 사용하는 컴퓨터의 브라우저에서 페이지가 열리면 **이 할 일을 데스크톱 앱에서 열까요?**라고 표시돼요. **열기**를 선택하면 앱에서 열려요. 브라우저 페이지도 계속 사용할 수 있어요.

TickTick 항목의 본문에 있는 **The Machine에서 열기** 링크도 같은 방식으로 작동해요.

Chrome이나 Edge에서 대시보드를 앱처럼 사용하려면 [앱 설치](phone-app.md)를 참고하세요.

## 로봇

앱 창이 앞에 있으면 로봇이 사라지고, 다른 창을 앞에 두거나 앱을 최소화하거나 닫으면 다시 나타나요. 모니터가 여러 대라면 앱 창이 있는 모니터에 표시돼요. 다른 곳으로 드래그할 수도 있어요. Hyprland, Sway, KDE에서는 기본 모니터에 표시돼요. 로봇을 켜거나 끄려면 설정(Ctrl+comma, Mac에서는 Command-comma)에서 로봇 표시를 선택하세요.

로봇의 상자에는 내 Machine이 다시 시작 중이거나 세 번 연속 응답하지 않을 때 메시지가 표시돼요. Machine이 응답하면 메시지는 바로 사라져요.

## 회의 녹음

Linux에서는 로봇이 통화에 참여하지 않고도 마이크 소리와 컴퓨터에서 재생되는 소리를 하나의 트랙으로 녹음할 수 있어요.

캘린더에 있는 Zoom, Meet 또는 Teams 회의가 진행 중이면 로봇이 녹음할지 물어봐요. 로봇이 없으면 알림이 표시돼요. 녹음을 선택하기 전에는 녹음하지 않아요. Zoom, Meet 또는 Teams에서 이미 메모를 가져오는 회의는 녹음 대상으로 표시되지 않아요. 로봇 메뉴에서 회의 녹음을 선택하면 어떤 통화든 녹음할 수 있어요.

녹음 중에는 로봇에 빨간 점과 시간이 표시돼요. 로봇을 클릭하면 일시 중지하거나 중지할 수 있어요. 통화가 끝나면 녹음이 자동으로 중지되고, 최대 2시간이 지나도 중지돼요. 회의 참석자에게 녹음 중이라고 알려 주세요.

내 Machine은 30초 분량으로 나뉜 소리를 받아 텍스트만 보관하고, [워치](wear-os.md)로 녹음했을 때처럼 메모와 할 일을 만들어요. 연결이 끊기면 녹음 파일은 컴퓨터에 저장돼 나만 읽을 수 있고, 연결이 복구되면 전송돼요. 녹음 파일은 녹음할 때 로그인한 Machine으로만 전송돼요.

앱 알림은 대시보드의 **설정**에서 **알림**을 열고 **데스크톱** 열에 지정한 설정을 따라요. [알림](notifications.md)을 참고하세요.
