---
title: 데스크톱 앱
area: getting-started
summary: Windows, Mac, Linux에서 The Machine을 사용할 수 있어요. 별도 창에 대시보드가 열리고, 화면 한쪽 구석에 로봇이 표시돼요.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
데스크톱 앱을 열면 별도 창에 대시보드가 표시돼요. 화면 한쪽 구석에 작은 로봇이 있어요. 로봇을 클릭하면 할 일을 추가하거나, 메시지에 관해 질문하거나, 내게 맞는 내용을 확인할 수 있어요. 프로토타입이에요.

## 다운로드

각 링크에서 항상 최신 버전을 받을 수 있어요.

- Windows 10 또는 11, 64비트: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14 이상을 사용하는 Mac: [Mac App Store](https://apps.apple.com/app/id6829875215)에서 다운로드하세요. macOS 13을 사용하거나 스토어를 이용할 수 없다면 [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)을 다운로드하세요.
- Linux, 64비트: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), Ubuntu와 Debian용 [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb), Arch와 Omarchy용 [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

대시보드에서도 다운로드할 수 있어요. 컴퓨터에서 **설정**의 **앱**을 열면 세 가지 버전이 모두 표시되고, 사용 중인 컴퓨터의 버전에는 **이 컴퓨터**라고 표시돼요. Mac 버전을 선택하면 Mac App Store가 열려요. **The Machine 더 알차게 사용하기** 할 일에는 **데스크톱 앱 다운로드**가 있어요. 선택하면 컴퓨터에 맞는 버전을 다운로드하거나 아래의 Linux 설치 단계를 열어요. 앱에서 Machine에 로그인하면 이 항목은 사라져요. 휴대폰이나 데스크톱 앱 안에서는 두 항목 모두 표시되지 않아요.

## Windows

설치 프로그램을 열어요. 관리자 권한 없이 현재 사용자만을 위해 설치되며, Salesflare에서 서명했어요. WebView2를 사용한 적 없는 컴퓨터에서는 WebView2를 준비하는 데 몇 초 더 걸려요. 준비가 끝나면 앱이 바로 시작돼요. 앱은 자동으로 업데이트돼요. 새 버전을 사용할 수 있으면 앱의 설정에 표시돼요.

## Mac

Apple silicon 또는 Intel이 탑재된 macOS 14 이상에서 Mac App Store를 통해 다운로드하세요. 스토어에서 자동으로 업데이트돼요.

zip 파일은 macOS 13 이상에서 사용할 수 있는 동일한 앱이에요. 압축을 풀고 The Machine을 응용 프로그램 폴더로 옮긴 다음 그곳에서 열어요. macOS에서 인터넷에서 다운로드한 앱을 열 것인지 한 번 물어봐요. **열기**를 선택하세요. 앱은 서명 및 공증을 거쳤으며 자동으로 업데이트돼요.

## Linux

- 모든 배포판: `chmod +x`을 실행해 AppImage에 실행 권한을 부여한 다음 시작하세요. FUSE가 없다는 메시지가 표시되면 `fuse3`를 설치하세요.
- Ubuntu 22.04, Debian 12 이상: `sudo apt install ./the-machine-desktop-amd64.deb`을 실행하세요. WebKitGTK와 gtk-layer-shell이 함께 설치돼요.
- Arch와 Omarchy: PKGBUILD를 빈 폴더에 넣고 그 폴더에서 `makepkg -si`를 실행하세요. 해당 버전을 다운로드하고 파일에 있는 체크섬과 비교해 확인한 다음 설치해요. Omarchy 기본 환경인 Hyprland에서는 로봇이 별도 창 없이 다른 창 위에 표시돼요.

AppImage를 ~/Applications처럼 내 폴더에 두면 자동으로 업데이트돼요. 새 버전을 사용할 수 있으면 앱의 설정에 표시돼요. .deb와 Arch 패키지는 apt와 pacman으로 관리돼요. 새 버전이 나오면 설정에 표시되고, .deb 또는 PKGBUILD를 다운로드할 수 있어요. 폴더에 압축을 푼 AppImage는 자동으로 업데이트되지 않아요. AppImage를 압축을 풀지 않은 상태로 사용하세요.

## 다운로드 확인

모든 파일에는 GitHub 빌드 출처 정보가 포함되어 있어요. 이 정보로 The Machine의 코드에서 자체 워크플로를 통해 빌드되었는지 확인할 수 있어요. [GitHub CLI](https://cli.github.com)를 사용하려면 `gh attestation verify <file> -R Salesflare/TheMachine`를 실행하세요.

## 로그인

처음 실행하면 로그인 화면이 열려요. 호스팅된 Machine이나 The Machine Network에 있는 Machine을 사용하면 브라우저에서 계정이 열리고, 로그인 후 앱으로 돌아와요. 자체 호스팅 Machine은 Tailscale 네트워크에 연결된 컴퓨터에서 자체 주소를 입력해야 해요.

Machine 페이지에서 전용 링크인 `computer.themachine.desktop://open`를 열어 앱을 앞으로 가져올 수 있어요. 이 링크는 앱만 열며 다른 정보는 전달하지 않아요.

Chrome이나 Edge에서 대시보드를 앱으로 사용하려면 [앱 설치](phone-app.md)를 참고하세요.

## 로봇

앱 창이 앞에 있으면 로봇이 사라지고, 다른 창이 앞에 오거나 앱 창을 최소화하거나 닫으면 다시 나타나요. 모니터가 여러 대라면 로봇은 앱 창이 있는 모니터에 표시돼요. 다른 곳으로 드래그할 수도 있어요. Hyprland, Sway, KDE에서는 기본 모니터에 표시돼요. 로봇을 켜거나 끄려면 설정(Ctrl+comma, Mac에서는 Command-comma)을 열고 **로봇 표시**를 선택하세요.

앱 알림은 대시보드의 **설정**에서 **알림**의 **데스크톱** 열 설정을 따라요. [알림](notifications.md)을 참고하세요.
