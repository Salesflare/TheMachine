---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 The Machine을 사용할 수 있어요. 대시보드를 별도 창으로 열고 화면 한쪽 구석에 로봇을 띄워 보세요.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
데스크톱 앱은 대시보드를 별도 창으로 열어요. 화면 한쪽 구석에 작은 로봇이 나타나요. 로봇을 클릭해 할 일을 추가하거나, 메시지에 관해 질문하거나, 내게 필요한 항목을 확인해 보세요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 다운로드할 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 사용하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215)에서 다운로드하세요. macOS 13을 사용하거나 App Store를 이용할 수 없다면 [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)을 다운로드하세요.
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu 및 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch 및 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**의 **앱**을 열면 세 가지 앱이 모두 표시되고, 현재 사용 중인 컴퓨터에는 **이 컴퓨터**가 표시돼요. Mac 앱을 선택하면 Mac App Store가 열려요. **The Machine 더 알차게 사용하기** 할 일에는 **데스크톱 앱 다운로드**가 있어요. 이 항목을 선택하면 컴퓨터에 맞는 앱을 다운로드하거나 아래의 Linux 설치 방법을 확인할 수 있어요. 앱에서 내 Machine에 로그인하면 이 할 일은 사라져요. 휴대폰이나 데스크톱 앱 안에서는 둘 다 표시되지 않아요.

## Windows

설치 프로그램을 열면 돼요. 관리자 권한 없이 나만 사용할 수 있도록 설치되고, Salesflare의 서명이 들어 있어요. WebView2를 사용한 적 없는 컴퓨터에서는 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 새 버전을 사용할 수 있으면 설정에 표시돼요.

## Mac

Apple silicon 또는 Intel을 사용하는 macOS 14 이상에서는 Mac App Store에서 다운로드하세요. App Store에서 최신 버전으로 업데이트해 줘요.

zip 파일은 macOS 13 이상에서 사용할 수 있는 같은 앱이에요. 압축을 풀고 The Machine을 Applications로 옮긴 다음, 그곳에서 열어 주세요. macOS에서 인터넷에서 받은 앱을 열 것인지 한 번 물어보면 **열기**를 선택하세요. 앱에는 서명과 공증이 되어 있고, 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`로 AppImage에 실행 권한을 부여한 다음 실행하세요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치하세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK와 gtk-layer-shell이 함께 설치돼요.
- Arch 및 Omarchy: PKGBUILD를 빈 폴더에 넣고 그 폴더에서 `makepkg -si`를 실행하세요. 해당 버전을 다운로드하고 파일에 있는 체크섬과 대조한 뒤 설치해요. Omarchy에서 사용하는 Hyprland에서는 로봇이 별도 창 없이 다른 창 위에 표시돼요.

AppImage를 ~/Applications 같은 내 폴더에 두면 자동으로 업데이트돼요. 새 버전을 사용할 수 있으면 설정에 표시돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 새 버전이 나오면 설정에 표시되고, .deb 또는 PKGBUILD를 다운로드할 수 있어요. 폴더에 압축을 푼 AppImage는 자동으로 업데이트되지 않으니 AppImage 파일을 그대로 사용하세요.

## 다운로드 확인

모든 파일에는 GitHub의 빌드 출처 정보가 포함돼 있어요. 이 정보로 The Machine의 코드에서 자체 워크플로를 통해 빌드됐는지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용한다면 `gh attestation verify <file> -R Salesflare/TheMachine`를 실행하세요.

## 로그인

처음 실행하면 로그인 화면이 열려요. 호스팅된 Machine이나 The Machine Network에 연결된 Machine에서는 브라우저에서 계정이 열리고, 로그인하면 앱으로 돌아와요. 자체 호스팅한 Machine에서는 Tailscale 네트워크에 연결된 컴퓨터에서 해당 Machine의 주소를 입력해야 해요.

내 Machine 페이지의 전용 링크를 사용하면 앱을 앞으로 가져올 수 있어요. 링크 형식은 `computer.themachine.desktop://open`예요. 이 링크는 앱을 열거나 앱에서 할 일 하나를 열기만 해요.

컴퓨터에서 데스크톱 앱을 사용하는 경우, Todoist, Microsoft To Do 또는 Google Tasks의 작업에서 **The Machine에서 열기**나 **채팅**을 선택하면 브라우저에서 **이 할 일을 데스크톱 앱에서 열까요?**라는 메시지가 표시돼요. **열기**를 선택하면 데스크톱 앱에서 열려요. 브라우저에서도 계속 사용할 수 있어요.

대신 Chrome이나 Edge에서 대시보드를 앱처럼 사용하려면 [앱 설치](phone-app.md)를 참고하세요.

## 로봇

앱 창이 앞에 있으면 로봇이 사라지고, 다른 창이 앞에 오거나 앱을 최소화하거나 닫으면 다시 나타나요. 모니터가 여러 대라면 앱 창이 있는 모니터에 표시돼요. 로봇을 다른 곳으로 끌어 옮길 수도 있어요. Hyprland, Sway, KDE에서는 기본 모니터에 표시돼요. 로봇을 켜거나 끄려면 설정을 열고(Ctrl+comma, Mac에서는 Command-comma) **로봇 표시**를 선택하세요.

앱 알림은 대시보드의 **설정**에서 **알림**으로 이동해 **데스크톱** 열을 설정한 대로 표시돼요. [알림](notifications.md)을 참고하세요.
