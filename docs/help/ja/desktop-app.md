---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。専用のウィンドウにダッシュボードを表示し、画面の隅にロボットを表示します。
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
デスクトップアプリでは、専用のウィンドウにダッシュボードが表示されます。画面の隅に小さなロボットが表示され、クリックするとToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。これはプロトタイプです。

## ダウンロード

各リンクから常に最新版をダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、またはArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターで **設定** を開き、**アプリ** を選ぶと、3種類すべてが表示されます。使っているコンピューターには **このコンピューター** と表示され、MacではMac App Storeが開きます。**The Machineをもっと活用する** ToDoには **デスクトップアプリをダウンロード** があり、コンピューターに合ったアプリをダウンロードするか、Linuxの手順を開けます。Machineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開きます。管理者権限なしで、自分のユーザーにのみインストールされます。Salesflareによる署名済みです。WebView2を使ったことがないコンピューターでは、準備に数秒余分にかかり、その後すぐにアプリが起動します。アプリは自動で更新されます（下記の「アップデート」を参照）。

## Mac

AppleシリコンまたはIntel搭載のmacOS 14以降のMacでは、Mac App Storeからダウンロードできます。ストアによって最新の状態に保たれます。

zipファイルはmacOS 13以降で使える同じアプリです。解凍してThe Machineを「アプリケーション」に移動し、そこから開きます。macOSでインターネットからダウンロードしたアプリを初めて開くときは、一度だけ確認が表示されます。「開く」を選んでください。署名と公証が済んでおり、自動で更新されます。

## Linux

- どのディストリビューションでも：`chmod +x`でAppImageを実行可能にして、起動します。FUSEがないというメッセージが表示されたら、`fuse3`をインストールします。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そこで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。Omarchyの標準環境であるHyprlandでは、ロボットは専用のウィンドウを使わず、ほかのウィンドウより前面に表示されます。

AppImageは、~/Applicationsなど自分のフォルダーに置くと自動で更新されます。.debとArchパッケージはaptとpacmanで管理されます。新しいバージョンがあると、設定に表示されます。.debまたはPKGBUILDの場合は、ダウンロードリンクも表示されます。フォルダーに展開したAppImageは自動更新されません。展開せず、そのまま使ってください。

## アップデート

Windows、ストア以外から入手したMac版、AppImageでは、数時間ごとに新しいバージョンを確認してダウンロードします。アプリの終了時、起動直後、またはどのウィンドウも30分間開かれていないときなど、作業を妨げないタイミングでインストールします。アプリのウィンドウが開いている間は、インストールされません。

すぐにインストールするには、時計の近くにあるアプリアイコンか、アプリの設定を使います。アップデート後は、設定にその旨が表示されます。

## ダウンロードを確認する

すべてのファイルにはGitHubのビルド来歴があり、The Machineのコードから専用のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントを開いてからアプリに戻ります。セルフホスト版Machineでは、Tailscaleネットワーク内のコンピューターからアクセスできるMachineのアドレスを入力します。

Machineのページから、専用リンク`computer.themachine.desktop://open`を使ってアプリを前面に表示できます。このリンクで開けるのはアプリ、またはアプリ内の自分のToDoだけです。

Todoist、Microsoft To Do、Google Tasksのタスクで **The Machineで開く** または **チャット** を選び、デスクトップアプリを使っているコンピューターのブラウザーで開くと、ページに **このToDoをデスクトップアプリで開きますか？** と表示されます。**開く** を選ぶと、アプリで開きます。ブラウザーのページも引き続き使えます。

ChromeやEdgeのアプリとしてダッシュボードを使う方法については、[アプリをインストールする](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは非表示になります。別のウィンドウを前面にしたり、アプリを最小化または閉じたりすると、再び表示されます。モニターが複数ある場合、ロボットはアプリのウィンドウがあるモニターに表示されます。別の場所にドラッグして移動することもできます（Hyprland、Sway、KDEではメインモニターに表示されます）。ロボットの表示を切り替えるには、設定（Ctrl+comma、MacではCommand-comma）で「ロボットを表示」を選びます。

Machineの再起動中、または3回連続で応答がない場合は、ロボットの吹き出しに表示されます。応答があると表示は消えます。

アプリの通知は、ダッシュボードの **設定** の **通知** にある **デスクトップ** 列に従います。[通知](notifications.md)をご覧ください。
