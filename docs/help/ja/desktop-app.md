---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。ダッシュボードが専用ウィンドウで開き、画面の隅にはロボットが表示されます。
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
デスクトップアプリを開くと、ダッシュボードが専用ウィンドウに表示されます。画面の隅にいる小さなロボットをクリックすると、ToDoを追加したり、メッセージについて質問したり、自分向けの内容を確認したりできます。これはプロトタイプです。

## ダウンロード

各リンクから、いつでも最新バージョンをダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合は、[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、またはArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターで **設定** の **アプリ** を開くと、3つすべてが表示され、自分のコンピューターには **このコンピューター** と表示されます。Macでは、Mac App Storeが開きます。**The Machineをもっと活用する** ToDoには **デスクトップアプリをダウンロード** があり、使っているコンピューター向けのアプリをダウンロードできます。Linuxの場合は、下記の手順が開きます。アプリでMachineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開いてください。管理者権限は必要なく、自分だけが使えるようにインストールされます。Salesflareの署名付きです。WebView2を使ったことがないコンピューターでは、準備に数秒ほど余分にかかります。完了すると、アプリがすぐに起動します。アプリは自動で更新され、新しいバージョンが準備できると、アプリの設定に表示されます。

## Mac

AppleシリコンまたはIntel搭載のMacで、macOS 14以降をお使いの場合は、Mac App Storeからダウンロードできます。アプリはストアを通じて最新の状態に保たれます。

zipファイルからは、macOS 13以降で同じアプリを使えます。解凍してThe Machineを「アプリケーション」に移動し、そこから開いてください。macOSからインターネットで入手したアプリを開くか確認されたら、「開く」を選びます。署名と公証を受けており、自動で更新されます。

## Linux

- どのディストリビューションでも使えます：`chmod +x`でAppImageに実行権限を付けて起動してください。FUSEがないと表示された場合は、`fuse3`をインストールしてください。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`を実行してください。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そのフォルダーで`makepkg -si`を実行してください。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。Omarchyの標準設定のようにHyprlandを使っている場合、ロボットは専用ウィンドウを使わず、ほかのウィンドウより前面に表示されます。

AppImageを自分のフォルダー（~/Applicationsなど）に置くと、自動で更新されます。新しいバージョンが準備できると、アプリの設定に表示されます。.debとArchパッケージはaptとpacmanで管理されます。新しいバージョンが公開されると、設定に表示されます。.debの場合は「ダウンロード」、Archの場合はPKGBUILDが表示されます。フォルダーに展開したAppImageは自動更新されません。AppImageは展開せず、そのまま使ってください。

## ダウンロードを確認する

すべてのファイルにはGitHubのビルド来歴情報が付いており、The Machineのコードから独自のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineの場合、ブラウザーでアカウントが開き、ログイン後にアプリに戻ります。セルフホスト版Machineでは、Tailscaleネットワーク上のコンピューターから、そのMachineのアドレスを入力します。

Machineのページから、専用リンク`computer.themachine.desktop://open`を使ってアプリを前面に表示できます。このリンクはアプリを開くだけで、情報は含まれません。

ChromeまたはEdgeのアプリとしてダッシュボードを使う方法については、[アプリをインストールする](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは表示されません。別のウィンドウが前面に来るか、アプリを最小化または閉じると、再び表示されます。モニターが複数ある場合、ロボットはアプリのウィンドウがあるモニターに表示されます。ドラッグして別のモニターに移動することもできます（Hyprland、Sway、KDEではメインモニターに表示されます）。ロボットの表示を切り替えるには、設定（Ctrl+comma、MacではCommand-comma）で **ロボットを表示** を選びます。

アプリの通知は、ダッシュボードの **設定** の **通知** にある **デスクトップ** 列の設定に従います。[通知](notifications.md)をご覧ください。
