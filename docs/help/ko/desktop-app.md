---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 사용하는 The Machine이에요. 별도 창에서 대시보드를 열고 화면 구석에 로봇을 띄워요.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
데스크톱 앱을 열면 별도 창에서 대시보드가 열려요. 화면 구석에 작은 로봇도 표시돼요. 로봇을 클릭하면 할 일을 추가하거나, 메시지에 관해 질문하거나, 나에게 필요한 내용을 확인할 수 있어요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 다운로드할 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 사용하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215)에서 다운로드해요. macOS 13을 사용하거나 App Store를 이용할 수 없는 경우: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu와 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch와 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**, **앱**을 열면 세 가지 다운로드 항목이 표시되고, 사용 중인 컴퓨터에는 **이 컴퓨터**라고 표시돼요. Mac 항목을 선택하면 Mac App Store가 열려요. **The Machine 더 알차게 사용하기** 할 일에는 **데스크톱 앱 다운로드**가 있어요. 선택하면 컴퓨터에 맞는 앱을 다운로드하거나 아래의 Linux 설치 방법을 열어요. 앱에서 내 Machine에 로그인하면 해당 항목은 사라져요. 휴대폰이나 데스크톱 앱 안에는 어느 항목도 표시되지 않아요.

## Windows

설치 파일을 열면 관리자 권한 없이 현재 계정에만 설치돼요. Salesflare에서 서명한 앱이에요. WebView2를 사용한 적이 없는 컴퓨터에서는 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 자세한 내용은 아래 업데이트 항목을 확인하세요.

## Mac

Apple silicon 또는 Intel을 사용하는 macOS 14 이상의 Mac에서는 Mac App Store에서 다운로드할 수 있어요. App Store에서 앱을 최신 상태로 유지해요.

zip 파일에는 macOS 13 이상에서 사용할 수 있는 동일한 앱이 들어 있어요. 압축을 풀고 The Machine을 Applications로 옮긴 다음 그곳에서 열어요. macOS에서 인터넷에서 다운로드한 앱을 열지 묻는 메시지가 처음 한 번 표시돼요. **열기**를 선택하세요. 앱은 서명 및 공증을 받았고, 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 실행해 AppImage에 실행 권한을 부여한 다음 시작해요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치하세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`을 실행해요. WebKitGTK와 gtk-layer-shell도 함께 설치돼요.
- Arch와 Omarchy: PKGBUILD를 빈 폴더에 넣고 그 폴더에서 `makepkg -si`를 실행해요. 해당 버전을 다운로드하고 파일에 있는 체크섬과 대조해 확인한 다음 설치해요. Omarchy 기본 설정처럼 Hyprland를 사용하면 로봇은 별도 창 없이 다른 창 위에 표시돼요.

AppImage를 ~/Applications 같은 사용자 폴더에 두면 자동으로 업데이트돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 설정에는 새 버전이 나오면 표시되고, .deb 또는 PKGBUILD용 **다운로드**가 함께 표시돼요. 폴더에 압축을 푼 AppImage는 자동으로 업데이트되지 않아요. AppImage는 압축을 풀지 않고 그대로 사용하세요.

## 업데이트

Windows, App Store를 거치지 않은 Mac, AppImage에서는 앱이 몇 시간마다 새 버전을 확인하고 다운로드해요. 앱 사용을 방해하지 않을 때 설치해요. 앱을 종료할 때, 앱이 시작된 직후, 또는 앱의 창을 30분 동안 하나도 열지 않았을 때 설치돼요. 앱 창이 열려 있는 동안에는 설치하지 않아요.

바로 설치하려면 시계 옆에 있는 앱 아이콘이나 앱의 설정을 사용하세요. 업데이트한 뒤에는 설정에 업데이트 완료 안내가 표시돼요.

## 다운로드 확인

모든 파일에는 GitHub 빌드 출처 정보가 있어요. 이 정보에서 The Machine의 코드로 자체 워크플로를 통해 빌드했는지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용해 다음을 실행하세요: `gh attestation verify <file> -R Salesflare/TheMachine`.

## 로그인

처음 실행하면 로그인 화면이 열려요. 호스팅된 Machine이나 The Machine Network에 있는 Machine에서는 브라우저에서 계정에 로그인한 뒤 앱으로 돌아와요. 직접 호스팅하는 Machine은 자체 주소를 사용하며, Tailscale 네트워크에 연결된 컴퓨터에서 접속할 수 있어요.

내 Machine 페이지의 링크를 사용하면 앱을 앞으로 가져올 수 있어요. 링크는 `computer.themachine.desktop://open`이에요. 링크를 열면 앱이나 앱 안의 할 일 중 하나만 열려요.

컴퓨터에서 데스크톱 앱을 사용하는 중에 Todoist, Microsoft To Do 또는 Google Tasks의 할 일에서 **The Machine에서 열기** 또는 **채팅**을 선택하면 브라우저에서 열려요. 페이지에 **이 할 일을 데스크톱 앱에서 열까요?**라고 표시돼요. **열기**를 선택하면 데스크톱 앱에서 열려요. 브라우저 페이지도 계속 사용할 수 있어요.

대신 Chrome이나 Edge에서 대시보드를 앱으로 사용하려면 [앱 설치](phone-app.md)를 확인하세요.

## 로봇

앱 창이 앞에 표시되면 로봇이 사라지고, 다른 창이 앞에 표시되거나 앱 창을 최소화하거나 닫으면 다시 나타나요. 모니터가 여러 대면 앱 창이 있는 모니터에 표시돼요. 다른 곳으로 드래그할 수도 있어요. Hyprland, Sway, KDE에서는 주 모니터에 표시돼요. 로봇을 켜거나 끄려면 설정을 열어요. Windows와 Linux에서는 Ctrl+comma, Mac에서는 Command-comma를 누른 다음 **로봇 표시**를 선택하세요.

앱 알림은 대시보드의 **설정**, **알림**에 있는 **데스크톱** 항목을 따라요. 자세한 내용은 [알림](notifications.md)을 확인하세요.
