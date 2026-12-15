---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。専用ウィンドウでダッシュボードを開き、画面の隅にロボットを表示します。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f50c30793d8fa77c
---
デスクトップアプリでは、専用ウィンドウでダッシュボードを開けます。画面の隅には小さなロボットが表示され、クリックするとToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。現在はプロトタイプです。

## ダウンロード

各リンクから常に最新バージョンをダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合は、[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian向けの[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、またはArchとOmarchy向けの[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターで **設定** の **アプリ** を開くと、3つすべてが表示され、自分のコンピューターには **このコンピューター** と表示されます。MacではMac App Storeが開きます。**The Machineをもっと活用する** ToDoには **デスクトップアプリをダウンロード** があり、コンピューターに合ったアプリをダウンロードするか、Linuxの手順を開けます。アプリでMachineにログインすると、どちらも表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開きます。管理者権限なしで自分だけにインストールされ、Salesflareによって署名されています。WebView2を使ったことのないコンピューターでは、準備に数秒余分にかかります。準備ができると、すぐにアプリが起動します。アプリは自動で更新されます（下の「アップデート」を参照）。

## Mac

Apple siliconまたはIntel搭載のmacOS 14以降のMacでは、Mac App Storeからダウンロードできます。ストアによって最新の状態に保たれます。

zipファイルには、macOS 13以降で使える同じアプリが入っています。解凍してThe Machineを「アプリケーション」に移動し、そこから開いてください。macOSでは、インターネットからダウンロードしたアプリを開くときに一度だけ確認が表示されます。「開く」を選んでください。アプリは署名、公証済みで、自動更新されます。

## Linux

- どのディストリビューションでも使えます。`chmod +x` でAppImageに実行権限を付けて起動してください。FUSEがないと表示された場合は、`fuse3` をインストールしてください。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：空のフォルダーにPKGBUILDを置き、そこで `makepkg -si` を実行してください。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。OmarchyのようにHyprlandを使っている場合、ロボットは専用ウィンドウを持たずにほかのウィンドウより前面に表示されます。

AppImageを~/Applicationsなど自分のフォルダーに置くと、自動更新されます。.debとArchパッケージはaptとpacmanで管理されます。新しいバージョンが出ると「設定」に表示され、.debまたはPKGBUILDをダウンロードできます。フォルダーに解凍したAppImageは自動更新されません。AppImageは解凍せず、そのまま使ってください。

## アップデート

Windows、ストア以外からインストールしたMac、AppImageでは、数時間ごとに新しいバージョンを確認してダウンロードします。アプリの終了時、起動直後、またはアプリのウィンドウを30分間開いていないときなど、作業を妨げないタイミングでインストールします。ウィンドウを開いている間にインストールされることはありません。

すぐにインストールするには、時計の横にあるアプリアイコンか、アプリの「設定」を使ってください。アップデート後は「設定」に表示されます。

## ダウンロードを確認する

すべてのファイルにはGitHubのビルド来歴があり、The Machine自身のワークフローでThe Machineのコードからビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)では、`gh attestation verify <file> -R Salesflare/TheMachine` を実行してください。

## ログイン

初回起動時は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントが開き、ログイン後にアプリへ戻ります。セルフホスト版Machineでは、Tailscaleネットワーク上のコンピューターからMachineのアドレスを指定します。Machine自体が動作しているコンピューター（LinuxまたはmacOS）では、Tailscaleを使わずにアプリが自動でログインします。

Machineのページから専用リンク `computer.themachine.desktop://open` でアプリを前面に表示できます。このリンクでできるのは、アプリまたはアプリ内のToDoを開くことだけです。

Todoist、Microsoft To Do、Google Tasksのタスクで **The Machineで開く** または **チャット** を選ぶと、デスクトップアプリを使っているコンピューターでは、ブラウザーに **このToDoをデスクトップアプリで開きますか？** と表示されます。**開く** を選ぶと、アプリで開きます。ブラウザーのページもそのまま使えます。

ChromeまたはEdgeのアプリとしてダッシュボードを使うには、[アプリをインストール](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは非表示になります。別のウィンドウが前面に出るか、アプリを最小化または閉じると、再び表示されます。モニターが複数ある場合、アプリのウィンドウがあるモニターに表示されます。ドラッグすると別のモニターに移動できます（Hyprland、Sway、KDEではメインモニターに表示されます）。ロボットの表示を切り替えるには、「設定」（Ctrl+カンマ、MacではCommand+カンマ）で「ロボットを表示」を選んでください。

Machineが再起動中の場合や、3回続けて応答しなかった場合は、ロボットのボックスに表示されます。応答するとすぐに表示が消えます。

## 会議を録音する

Linuxでは、ボットを参加させずに通話を録音できます。マイクの音とコンピューターから再生される音を、1つのトラックに録音します。

カレンダーにあるZoom、Meet、Teamsの会議が始まると、ロボットが録音するか確認します（ロボットが表示されていない場合は、通知が表示されます）。「録音」を選ぶまで録音は始まりません。Zoom、Meet、Teamsからすでにメモが届く会議は、録音の対象として表示されません。ロボットのメニューから「会議を録音」を選ぶと、どの通話でも録音できます。

録音中は、ロボットに赤い点と経過時間が表示されます。クリックすると一時停止または停止できます。通話が終わると自動で停止し、最長2時間で停止します。会議の参加者に録音することを伝えてください。

Machineには30秒ごとの音声が送られ、テキストだけが保存されます。[スマートウォッチ](wear-os.md)から録音した場合と同じように、メモとToDoが作成されます。接続がない場合、音声はコンピューター上で待機します。自分だけが読み取れる状態で保存され、接続後に送信されます。録音が送られるのは、録音時にログインしていたMachineだけです。

アプリの通知設定は、ダッシュボードの **設定** にある **通知** の **デスクトップ** 列に従います。[通知](notifications.md)をご覧ください。
