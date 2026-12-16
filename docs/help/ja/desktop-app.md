---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。独立したウィンドウにダッシュボードを表示し、画面の隅にはロボットが表示されます。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
デスクトップアプリを開くと、独立したウィンドウにダッシュボードが表示されます。画面の隅には小さなロボットがいて、クリックするとToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。これは試作版です。

## ダウンロード

各リンクから常に最新版をダウンロードできます。

- Windows 10または11、64-bit：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合は、[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64-bit：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、ArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターでは、**設定**の**アプリ**に3つすべてが表示され、使用中のコンピューターには**このコンピューター**と表示されます。MacのリンクからはMac App Storeが開きます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、コンピューターに合ったアプリをダウンロードするか、Linuxの手順を表示できます。Machineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内では、どちらも表示されません。

## Windows

インストーラーを開きます。管理者権限は不要で、自分だけにインストールされます。Salesflareの署名付きです。WebView2を使うアプリがこれまでなかったコンピューターでは、準備に数秒余分にかかります。その後、アプリがすぐに起動します。アプリは自動で更新されます（下記の「アップデート」を参照）。

## Mac

AppleシリコンまたはIntel搭載のmacOS 14以降では、Mac App Storeからダウンロードできます。ストアが自動で最新の状態に保ちます。

zipファイルには、macOS 13以降で使える同じアプリが入っています。解凍してThe Machineを「アプリケーション」に移動し、そこから開きます。macOSでインターネットからダウンロードしたアプリを開くときは、初回に確認が表示されます。「開く」を選んでください。署名と公証を受けており、自動で更新されます。

## Linux

- どのディストリビューションでも：`chmod +x`でAppImageに実行権限を付けて起動します。FUSEがないというメッセージが表示されたら、`fuse3`をインストールします。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`を実行します。WebKitGTKとgtk-layer-shellもインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そこで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してインストールします。OmarchyのようにHyprlandを使っている場合、ロボットは専用ウィンドウを持たず、ほかのウィンドウより前面に表示されます。

AppImageは、~/Applicationsなど自分のフォルダーに置くと自動で更新されます。.debとArchパッケージはaptとpacmanで管理されます。新しいバージョンが出ると、設定に表示され、.debまたはPKGBUILDのダウンロードリンクが表示されます。フォルダーに展開したAppImageは自動更新されないため、AppImageはそのまま使ってください。

## アップデート

Windows、ストア以外で使うMac、AppImageでは、数時間ごとに新しいバージョンを確認してダウンロードします。アプリを終了したとき、起動直後、またはアプリのウィンドウが30分間どれも開いていないときに、ほかの作業を妨げない形でインストールされます。ウィンドウが開いている間はインストールされません。

すぐにインストールするには、時計のそばにあるアプリアイコンか、アプリの設定を使います。アップデート後は、設定にそのことが表示されます。

## ダウンロードを確認する

すべてのファイルにGitHubのビルド来歴が付いています。The Machineのコードから、専用のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントが開き、ログイン後にアプリへ戻ります。セルフホスト版Machineでは、Tailscaleネットワーク上のコンピューターから、そのMachineのアドレスを入力します。Machineを実行しているコンピューター（LinuxまたはmacOS）では、Tailscaleを使わずにアプリが自動でログインします。

Machineのページから、専用リンク`computer.themachine.desktop://open`を使ってアプリを前面に表示できます。このリンクで開けるのはアプリ、またはアプリ内のToDoだけです。

Todoist、Microsoft To Do、Google Tasksのタスクで**The Machineで開く**または**チャット**をクリックしたとき、デスクトップアプリを使っているコンピューターでは、ブラウザーに**このToDoをデスクトップアプリで開きますか？**と表示されます。**開く**を選ぶと、デスクトップアプリで開きます。ブラウザーのページも引き続き使えます。

TickTickからコピーしたテキスト内の**The Machineで開く**リンクも、同じように動作します。

ChromeやEdgeのアプリとしてダッシュボードを使う方法は、[アプリをインストール](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは隠れます。別のウィンドウが前面になるか、アプリを最小化または閉じると再び表示されます。複数のモニターがある場合、アプリのウィンドウがあるモニターに表示されます。別の場所へドラッグすることもできます（Hyprland、Sway、KDEではメインモニターに表示されます）。オンとオフの切り替えは、設定（Ctrl+comma、MacではCommand-comma）の**ロボットを表示**で行います。

ロボットのボックスには、Machineの再起動中や、3回続けて応答がないときにメッセージが表示されます。応答があると、メッセージは消えます。

## 会議を録音

Linuxでは、ボットを参加させずに通話を録音できます。マイクの音声とコンピューターの再生音を、1つのトラックに録音します。

カレンダーにあるZoom、Meet、Teamsの会議中に、ロボットが録音するかどうかを尋ねます（ロボットが表示されていない場合は、通知が届きます）。**録音**を選ぶまで録音は始まりません。Zoom、Meet、Teamsからすでに議事録が作成される会議は候補に表示されません。ロボットのメニューから**会議を録音**を選ぶと、どの通話でも録音できます。

録音中は、ロボットに赤い点と経過時間が表示されます。クリックすると一時停止または停止できます。通話終了時、または2時間後に自動で停止します。録音することを会議の参加者に伝えてください。

Machineは音声を30秒ごとのクリップで受け取り、テキストだけを保存します。その後、[ウォッチ](wear-os.md)からの録音と同じように、議事録とToDoを作成します。接続がない場合、クリップはコンピューターに保存され、自分だけが読み取れる状態で、接続後に送信されます。録音が送信されるのは、録音時にログインしていたMachineだけです。

アプリの通知は、ダッシュボードの**設定**にある**通知**の**デスクトップ**列に従います。[通知](notifications.md)をご覧ください。
