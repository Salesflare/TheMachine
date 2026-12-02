---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine：独立したウィンドウで開くダッシュボードと、画面の隅に表示されるロボット。
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
デスクトップアプリは、ダッシュボードを独立したウィンドウで開きます。画面の隅には小さなロボットが表示されます。クリックするとToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。プロトタイプです。

## ダウンロード

リンク先には常に最新バージョンがあります。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 13以降のMac：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、またはArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードにもリンクがあります。コンピューターでは、**設定**の**アプリ**に3つすべてが表示され、使用中のコンピューターには**このコンピューター**と表示されます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、使用中のコンピューター用アプリをダウンロードするか、Linuxの場合は以下の手順が開きます。Machineでアプリにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には、どちらも表示されません。

## Windows

インストーラーを開きます。管理者権限なしで自分のユーザーにのみインストールされ、Salesflareによって署名されています。WebView2を使ったことがないコンピューターでは、準備に数秒ほど余分にかかります。完了すると、アプリがすぐに起動します。アプリは自動更新され、新しいバージョンが準備できると「設定」に表示されます。

## Mac

zipを解凍し、The Machineを「アプリケーション」に移動して、そこから開きます。macOSでは、インターネットからダウンロードしたアプリを開くかどうかを一度確認されます。「開く」を選択してください。署名と公証が済んでおり、自動更新されます。

## Linux

- どのディストリビューションでも使えます。`chmod +x`でAppImageに実行権限を付けて起動します。FUSEがないというメッセージが表示された場合は、`fuse3`をインストールしてください。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そこで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。OmarchyのようなHyprland環境では、ロボットは独立したウィンドウを持たず、ほかのウィンドウより前面に表示されます。

AppImageを~/Applicationsなど自分のフォルダーに置くと、自動更新されます。新しいバージョンが準備できると、「設定」に表示されます。.debとArchのパッケージはaptとpacmanで管理されます。「設定」には新しいバージョンが公開されたことが表示され、.debまたはPKGBUILDをダウンロードできます。フォルダーに展開したAppImageは自動更新されません。AppImageは展開せず、そのまま使ってください。

## ダウンロードを確認する

すべてのファイルにGitHubのビルド来歴情報が付いています。The Machineのコードから、The Machine自身のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントが開き、アプリに戻ります。セルフホスト版Machineでは、Tailscaleネットワーク内のコンピューターからアクセスできる、そのMachine固有のアドレスを入力します。

Machineのページにある専用リンクから、アプリを前面に表示できます。`computer.themachine.desktop://open`。リンクはアプリを開くだけで、情報は引き継ぎません。

ChromeまたはEdgeのアプリとしてダッシュボードを使う場合は、[アプリをインストール](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間はロボットが隠れ、別のウィンドウが前面になるか、アプリを最小化または閉じると再び表示されます。モニターが複数ある場合、ロボットはアプリのウィンドウがあるモニターに表示されます。別の場所にドラッグすると移動します（Hyprland、Sway、KDEではメインモニターに表示されます）。表示を切り替えるには、「設定」（Ctrl+カンマ、MacではCommand+カンマ）を開き、「ロボットを表示」を選びます。

アプリの通知は、ダッシュボードの**設定**にある**通知**の**デスクトップ**列に従います。[通知](notifications.md)をご覧ください。
