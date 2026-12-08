---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 The Machine을 사용해 보세요. 별도 창으로 대시보드를 열고 화면 한쪽 구석에 로봇을 표시해요.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
데스크톱 앱을 열면 대시보드가 별도 창으로 열려요. 화면 한쪽 구석에는 작은 로봇이 표시돼요. 로봇을 클릭하면 할 일을 추가하거나, 메시지에 관해 질문하거나, 나를 위한 내용을 볼 수 있어요. 아직 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 다운로드할 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 사용하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215). macOS 13을 사용하거나 스토어를 이용할 수 없는 경우: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu 및 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch 및 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**의 **앱**을 열면 세 가지 앱이 모두 표시되고, 사용 중인 컴퓨터에는 **이 컴퓨터**라고 표시돼요. Mac 앱은 Mac App Store를 열어요. **The Machine 더 알차게 사용하기** 할 일에는 **데스크톱 앱 다운로드**가 있어요. 이 항목을 누르면 컴퓨터에 맞는 앱을 다운로드하거나 아래의 Linux 설치 방법을 볼 수 있어요. Machine에 로그인하면 이 항목은 사라져요. 휴대폰이나 데스크톱 앱 안에서는 표시되지 않아요.

## Windows

설치 파일을 열어 주세요. 관리자 권한 없이 현재 사용자만 설치할 수 있고, Salesflare에서 서명했어요. WebView2를 사용한 적 없는 컴퓨터라면 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 아래 업데이트 내용을 참고해 주세요.

## Mac

Apple silicon 또는 Intel 칩을 탑재한 macOS 14 이상 Mac에서는 Mac App Store에서 다운로드할 수 있어요. 스토어에서 최신 버전으로 유지해 줘요.

zip 파일은 macOS 13 이상에서 사용할 수 있는 같은 앱이에요. 압축을 풀고 The Machine을 Applications로 옮긴 다음 그곳에서 열어 주세요. macOS에서 인터넷에서 다운로드한 앱을 열 것인지 한 번 물어봐요. 열기를 선택해 주세요. 앱에는 서명과 공증이 되어 있고, 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 실행해 AppImage에 실행 권한을 부여한 다음 시작해 주세요. FUSE가 없다는 메시지가 나오면 `fuse3`를 설치해 주세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK와 gtk-layer-shell도 함께 설치돼요.
- Arch 및 Omarchy: 빈 폴더에 PKGBUILD를 넣고 그 폴더에서 `makepkg -si`를 실행해 주세요. 해당 버전을 다운로드하고 파일에 있는 체크섬과 대조한 다음 설치해요. Omarchy처럼 Hyprland를 사용하는 경우 로봇은 별도 창 없이 다른 창 위에 표시돼요.

AppImage는 ~/Applications처럼 내 폴더에 있으면 자동으로 업데이트돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 새 버전이 나오면 설정에 표시되고, .deb 또는 PKGBUILD를 다운로드할 수 있어요. 폴더에 압축을 푼 AppImage는 자동으로 업데이트되지 않으니, 압축을 풀지 않은 AppImage를 사용해 주세요.

## 업데이트

Windows, 스토어에서 다운로드하지 않은 Mac 앱, AppImage는 몇 시간마다 새 버전을 확인하고 다운로드해요. 앱 사용을 방해하지 않을 때 설치해요. 앱을 종료할 때, 앱을 시작한 직후 또는 앱 창이 30분 동안 하나도 열리지 않았을 때 설치돼요. 앱 창이 열려 있는 동안에는 설치하지 않아요.

바로 설치하려면 시계 옆의 앱 아이콘이나 앱의 설정을 사용해 주세요. 업데이트가 끝나면 설정에 표시돼요.

## 다운로드 확인하기

모든 파일에는 GitHub 빌드 출처 정보가 포함돼요. 이 정보를 통해 The Machine의 코드로 자체 워크플로를 사용해 빌드한 파일인지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용하려면 `gh attestation verify <file> -R Salesflare/TheMachine`를 실행해 주세요.

## 로그인

처음 실행하면 로그인 창이 열려요. 호스팅된 Machine 또는 The Machine Network의 Machine을 사용하면 브라우저에서 계정이 열리고, 로그인 후 앱으로 돌아와요. 자체 호스팅 Machine은 Tailscale 네트워크에 연결된 컴퓨터에서 해당 Machine의 주소를 입력해야 해요.

Machine 페이지의 링크를 사용하면 앱을 앞으로 가져올 수 있어요. 링크는 `computer.themachine.desktop://open`예요. 이 링크는 앱이나 앱 안의 할 일만 열어요.

Todoist, Microsoft To Do 또는 Google Tasks의 할 일에서 **The Machine에서 열기** 또는 **채팅**을 눌렀을 때 브라우저에서 열리는 경우, 데스크톱 앱을 사용하는 컴퓨터라면 페이지에 **이 할 일을 데스크톱 앱에서 열까요?**라고 표시돼요. **열기**를 누르면 데스크톱 앱에서 열려요. 브라우저 페이지도 계속 사용할 수 있어요.

Chrome 또는 Edge에서 대시보드를 앱처럼 사용하려면 [앱 설치](phone-app.md)를 참고해 주세요.

## 로봇

앱 창이 앞에 있으면 로봇이 사라지고, 다른 창이 앞에 오거나 앱을 최소화하거나 닫으면 다시 나타나요. 모니터가 여러 대라면 앱 창이 있는 모니터에 표시돼요. 로봇을 다른 곳으로 드래그할 수도 있어요. Hyprland, Sway, KDE에서는 기본 모니터에 표시돼요. 로봇을 켜거나 끄려면 설정을 열어 주세요. Ctrl+comma를 누르거나 Mac에서 Command-comma를 눌러도 돼요. 그런 다음 로봇 표시를 선택해 주세요.

내 Machine이 다시 시작 중이거나 세 번 연속 응답하지 않으면 로봇 상자에 표시돼요. 응답이 돌아오면 메시지가 사라져요.

앱 알림은 대시보드의 **설정**에서 **알림**의 **데스크톱** 열 설정을 따라요. [알림](notifications.md)을 참고해 주세요.
