---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。独立したウィンドウでダッシュボードを開き、画面の隅にロボットを表示します。
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
デスクトップアプリでは、独立したウィンドウでダッシュボードを開けます。画面の隅に小さなロボットが表示され、クリックするとToDoの追加、メッセージについての質問、自分向けの情報の確認ができます。現在はプロトタイプです。

## ダウンロード

各リンクから常に最新バージョンをダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合は、[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、またはArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターでダッシュボードを開き、**設定**の**アプリ**を見ると、3つすべてが表示されます。使用中のコンピューターには**このコンピューター**と表示され、MacではMac App Storeが開きます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、使用中のコンピューター用のアプリをダウンロードできます。Linuxの場合は、下記の手順が開きます。アプリでMachineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開きます。管理者権限は不要で、自分だけにインストールされます。Salesflareによる署名付きです。WebView2を使うアプリをこれまで使ったことのないコンピューターでは、準備に数秒余分にかかります。準備ができると、アプリがすぐに起動します。アプリは自動で更新されます（下記の「更新」を参照）。

## Mac

AppleシリコンまたはIntel搭載のmacOS 14以降では、Mac App Storeからダウンロードできます。アプリはストアによって最新の状態に保たれます。

zipファイルには、macOS 13以降で使える同じアプリが入っています。解凍してThe Machineを「アプリケーション」に移動し、そこから開きます。macOSからインターネット経由で入手したアプリを開くか確認されたら、「開く」を選びます。アプリは署名、公証済みで、自動で更新されます。

## Linux

- どのディストリビューションでも：`chmod +x`でAppImageを実行可能にしてから起動します。FUSEが見つからないというメッセージが表示された場合は、`fuse3`をインストールします。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そのフォルダーで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。Omarchyの標準設定のようにHyprlandを使う場合、ロボットは専用ウィンドウなしでほかのウィンドウより前面に表示されます。

AppImageは、~/Applicationsなど自分のフォルダーに置くと自動で更新されます。.debパッケージとArchパッケージはaptとpacmanで管理されます。新しいバージョンがあると、設定に表示されます。.debまたはPKGBUILD用の**ダウンロード**も表示されます。フォルダーに展開したAppImageは自動更新されません。AppImageは展開せず、そのまま使ってください。

## 更新

Windows、ストア以外から入手したMac版、AppImageでは、数時間ごとに新しいバージョンを確認してダウンロードします。アプリの終了時、起動直後、またはいずれのウィンドウも30分間開かれていないときなど、作業を中断しないタイミングでインストールされます。ウィンドウが開いている間にインストールされることはありません。

すぐにインストールするには、時計の近くにあるアプリのアイコンか、アプリの設定を使います。更新後は、設定にその旨が表示されます。

## ダウンロードを確認する

すべてのファイルにGitHubのビルド来歴が付いています。これは、The Machineのコードから独自のワークフローでビルドされたことを示します。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントが開き、ログイン後にアプリへ戻ります。セルフホスト版Machineでは、Tailscaleネットワーク内のコンピューターからアクセスできる、Machine固有のアドレスを使います。

Machineのページから専用リンク`computer.themachine.desktop://open`を使って、アプリを前面に表示できます。このリンクで開けるのはアプリ、またはアプリ内の自分のToDoだけです。

Todoist、Microsoft To Do、Google Tasksのタスクにある**The Machineで開く**または**チャット**をブラウザーで開くと、デスクトップアプリを使っているコンピューターでは、ページに**このToDoをデスクトップアプリで開きますか？**と表示されます。**開く**を選ぶと、アプリで開きます。ブラウザーのページもそのまま使えます。

代わりにChromeまたはEdgeのアプリとしてダッシュボードを使うには、[アプリをインストールする](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは非表示になります。別のウィンドウが前面に来るか、アプリを最小化または閉じると、再び表示されます。モニターが複数ある場合、ロボットはアプリのウィンドウがあるモニターに表示されます。ドラッグすると、別のモニターに移動できます（Hyprland、Sway、KDEではメインモニターに表示されます）。表示と非表示を切り替えるには、設定（Ctrl+comma、MacではCommand-comma）で「ロボットを表示」を選びます。

アプリの通知は、ダッシュボードの**設定**にある**通知**の**デスクトップ**列に従います。[通知](notifications.md)をご覧ください。
