---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。専用ウィンドウに表示されるダッシュボードと、画面の隅にいるロボットです。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
デスクトップアプリを使うと、専用のウィンドウにダッシュボードが表示されます。画面の隅には小さなロボットがいます。クリックすると、ToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。これは試作版です。

## ダウンロード

各リンクから常に最新版をダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、ArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターで**設定**の**アプリ**を開くと、3つすべてが表示されます。使用中のコンピューターには**このコンピューター**と表示され、Macの場合はMac App Storeが開きます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、使用中のコンピューターに合ったアプリをダウンロードできます。Linuxの場合は、下記の手順が開きます。Machineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開きます。管理者権限は必要なく、自分だけが使えるようにインストールされます。Salesflareによって署名されています。WebView2をこれまで使ったことのないコンピューターでは、準備に数秒余計にかかります。準備ができると、すぐにアプリが起動します。アプリは自動で更新されます（下記の「アップデート」を参照）。

## Mac

AppleシリコンまたはIntel搭載のmacOS 14以降のMacでは、Mac App Storeからダウンロードできます。ストアが自動で最新の状態に保ちます。

macOS 13以降では、zipファイルから同じアプリを使えます。解凍してThe Machineを「アプリケーション」に移動し、そこから開きます。macOSでインターネットからダウンロードしたアプリを初めて開くときは、確認が表示されます。「開く」を選んでください。署名と公証を受けており、自動で更新されます。

## Linux

- すべてのディストリビューション：`chmod +x`でAppImageに実行権限を付けて起動します。FUSEが見つからないというメッセージが表示されたら、`fuse3`をインストールしてください。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`を実行します。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そのフォルダーで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してインストールします。OmarchyのようにHyprlandを使っている場合、ロボットは専用ウィンドウを持たずに、ほかのウィンドウより前面に表示されます。

AppImageは、~/Applicationsなど自分のフォルダーに置くと自動で更新されます。.debとArchパッケージはaptとpacmanで管理します。新しいバージョンがあると、設定に表示されます。.debまたはPKGBUILDをダウンロードできます。AppImageをフォルダーに解凍した場合、自動では更新されません。AppImageは解凍せず、そのまま使ってください。

## アップデート

Windows、ストア以外から入手したMac版、AppImageでは、数時間ごとに新しいバージョンを確認してダウンロードします。アプリの動作を妨げないタイミングでインストールされます。アプリを終了したとき、起動直後、またはアプリのウィンドウが30分間開かれていないときです。ウィンドウが開いている間にインストールされることはありません。

すぐにインストールするには、時計の横にあるアプリアイコンか、アプリの設定を使います。アップデート後は、設定にその旨が表示されます。

## ダウンロードを確認する

すべてのファイルにはGitHubのビルド来歴があり、The Machineのコードから専用のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントが開き、ログイン後にアプリへ戻ります。セルフホスト版Machineでは、Tailscaleネットワーク内のコンピューターからアクセスできる、そのMachineのアドレスが必要です。

Machineのページから、専用リンク`computer.themachine.desktop://open`を使ってアプリを前面に表示できます。このリンクで開けるのは、アプリまたはアプリ内の自分のToDoだけです。

Todoist、Microsoft To Do、Google Tasksのタスクにある**The Machineで開く**または**チャット**をブラウザーで開くと、デスクトップアプリを使っているコンピューターでは、ページに**このToDoをデスクトップアプリで開きますか？**と表示されます。**開く**を選ぶと、アプリで開きます。ブラウザーのページも引き続き使えます。

ChromeまたはEdgeのアプリとしてダッシュボードを使うには、[アプリをインストール](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは非表示になります。別のウィンドウが前面に出るか、アプリを最小化または閉じると、再び表示されます。モニターが複数ある場合、アプリのウィンドウがあるモニターに表示されます。ドラッグして別の場所に移動できます（Hyprland、Sway、KDEではメインモニターに表示されます）。表示・非表示を切り替えるには、「設定」（Ctrl+comma、MacではCommand-comma）から「ロボットを表示」を選びます。

Machineの再起動中、または3回連続で応答がない場合は、ロボットのボックスに表示されます。応答があると、すぐに表示が消えます。

## 会議を録音する

Linuxでは、ボットを参加させずに通話を録音できます。マイクの音声とコンピューターで再生される音声が、1つのトラックに記録されます。

カレンダーに登録されたZoom、Meet、Teamsの会議が始まると、ロボットが録音するかどうかを確認します（ロボットを使っていない場合は、通知が表示されます）。「録音」を選ぶまで録音は始まりません。Zoom、Meet、Teamsからすでに議事録を取得している会議は候補に表示されません。ロボットのメニューから「会議を録音」を選ぶと、どの通話でも録音できます。

録音中は、ロボットに赤い点と経過時間が表示されます。クリックすると一時停止または停止できます。通話が終わるか、2時間経過すると、自動で停止します。会議の参加者に録音することを伝えてください。

Machineは音声を30秒ごとのクリップで受け取り、テキストだけを保存して、[ウォッチ](wear-os.md)からの録音と同じように議事録とToDoを作成します。接続がない場合、クリップはコンピューターに保存されます。読めるのは自分だけで、接続が戻ると送信されます。録音が送信されるのは、録音時にログインしていたMachineだけです。

アプリの通知は、ダッシュボードの**設定**の**通知**にある**デスクトップ**列に従います。[通知](notifications.md)をご覧ください。
