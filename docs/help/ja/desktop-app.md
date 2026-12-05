---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。専用ウィンドウでダッシュボードを開き、画面の隅にはロボットが表示されます。
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
デスクトップアプリでは、専用ウィンドウでダッシュボードを開けます。画面の隅にいる小さなロボットをクリックすると、ToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。これはプロトタイプです。

## ダウンロード

各リンクから常に最新バージョンをダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、ArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターでは、**設定**の**アプリ**に3種類すべてが表示され、使っているコンピューターには**このコンピューター**と表示されます。Macのリンクを選ぶと、Mac App Storeが開きます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、使っているコンピューター用のアプリをダウンロードできます。Linuxの場合は、下記の手順が開きます。Machineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開きます。管理者権限は不要で、自分だけが使えるようにインストールされます。Salesflareによって署名されています。WebView2を使ったことのないコンピューターでは、準備に数秒余分にかかります。その後、アプリがすぐに起動します。アプリは自動更新され、新しいバージョンが準備できると、アプリの**設定**に表示されます。

## Mac

AppleシリコンまたはIntel搭載のMacで、macOS 14以降の場合はMac App Storeからダウンロードできます。アプリはストアによって最新の状態に保たれます。

zipファイルには、macOS 13以降で使える同じアプリが入っています。解凍してThe Machineを「アプリケーション」に移動し、そこから開きます。macOSでは、インターネットからダウンロードしたアプリを初めて開くときに確認が表示されます。「開く」を選んでください。アプリは署名と公証を受けており、自動更新されます。

## Linux

- どのディストリビューションでも使用できます。`chmod +x`でAppImageに実行権限を付けて起動します。FUSEがないというメッセージが表示された場合は、`fuse3`をインストールしてください。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`を実行します。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そのフォルダーで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。OmarchyのようにHyprlandを使っている場合、ロボットは専用ウィンドウを使わず、他のウィンドウより前面に表示されます。

AppImageを~/Applicationsなど自分のフォルダーに置くと、自動更新されます。新しいバージョンが準備できると、アプリの**設定**に表示されます。.debとArchのパッケージはaptとpacmanで管理されます。新しいバージョンが公開されると、**設定**に表示され、.debまたはPKGBUILDの**ダウンロード**リンクも表示されます。フォルダーに展開したAppImageは自動更新されません。AppImageはそのまま使ってください。

## ダウンロードを確認する

すべてのファイルにはGitHubのビルド来歴があり、The Machineのコードから独自のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

## ログイン

初回起動時は、ウィンドウにログイン画面が表示されます。ホスティング版MachineまたはThe Machine Network上のMachineの場合、ブラウザーでアカウントが開き、ログイン後にアプリへ戻ります。セルフホスト版Machineの場合は、Tailscaleネットワーク内のコンピューターからアクセスできるアドレスを入力します。

Machineのページにある専用リンクを使うと、アプリを前面に表示できます。リンクは`computer.themachine.desktop://open`です。このリンクでできるのは、アプリを開くこと、またはアプリ内のToDoを開くことだけです。

Todoist、Microsoft To Do、Google Tasksのタスクで**The Machineで開く**または**チャット**を選んだとき、デスクトップアプリを使っているコンピューターのブラウザーで開く場合は、**このToDoをデスクトップアプリで開きますか？**と表示されます。**開く**を選ぶと、デスクトップアプリで開きます。ブラウザーのページもそのまま使えます。

ChromeまたはEdgeのアプリとしてダッシュボードを使う方法については、[アプリをインストールする](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは表示されません。別のウィンドウが前面に来るか、アプリを最小化または閉じると、再び表示されます。モニターが複数ある場合は、アプリのウィンドウがあるモニターに表示されます。ドラッグして別のモニターに移動できます（Hyprland、Sway、KDEではメインモニターに表示されます）。ロボットの表示と非表示を切り替えるには、**設定**（Ctrl+カンマ、MacではCommand+カンマ）で**ロボットを表示**を選びます。

アプリの通知は、ダッシュボードの**設定**にある**通知**の**デスクトップ**列に従います。[通知](notifications.md)をご覧ください。
