---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine：専用ウィンドウにダッシュボードを表示し、画面の隅にロボットを置けます。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
デスクトップアプリを開くと、専用ウィンドウにダッシュボードが表示されます。画面の隅にいる小さなロボットをクリックすると、ToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。これはプロトタイプです。

## ダウンロード

各リンクから常に最新バージョンをダウンロードできます。

- Windows 10または11、64-bit：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64-bit：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、ArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターで**設定**を開き、**アプリ**を選ぶと、3種類すべてが表示されます。使っているコンピューターには**このコンピューター**と表示され、MacではMac App Storeが開きます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、使っているコンピューター用のアプリをダウンロードするか、下記のLinuxの手順が開きます。アプリでMachineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開きます。管理者権限は不要で、自分だけにインストールされます。Salesflareの署名付きです。WebView2を使ったことのないコンピューターでは、準備に数秒余分にかかります。その後、アプリがすぐに起動します。アプリは自動で更新されます（下記の「更新」を参照）。

## Mac

AppleシリコンまたはIntel搭載のmacOS 14以降では、Mac App Storeからダウンロードできます。アプリはストアによって最新の状態に保たれます。

zipファイルはmacOS 13以降で使える同じアプリです。解凍してThe Machineを「アプリケーション」に移動し、そこから開きます。macOSでインターネットからダウンロードしたアプリを初めて開くときは確認が表示されます。「開く」を選んでください。署名と公証が済んでおり、自動で更新されます。

## Linux

- どのディストリビューションでも使えます。`chmod +x`でAppImageに実行権限を付けて起動します。FUSEがないというメッセージが表示された場合は、`fuse3`をインストールしてください。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そのフォルダーで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。OmarchyのようなHyprland環境では、ロボットは専用ウィンドウを作らず、ほかのウィンドウより手前に表示されます。

AppImageと.debには署名が付いています。AppImageは、~/Applicationsなど自分のフォルダーに置くと自動で更新されます。.debとArchパッケージはaptとpacmanで管理されます。新しいバージョンが公開されると、ロボットのメニューに**更新の準備ができました…**と表示されます。また、設定から.debまたはPKGBUILDをダウンロードできます。フォルダーに展開したAppImageは自動更新されません。AppImageは展開せず、そのまま使ってください。

## 更新

Windows、ストア経由ではないMac、AppImageでは、数時間ごとに新しいバージョンを確認してダウンロードします。アプリを終了したとき、起動直後、またはアプリのウィンドウが30分間開いていないときなど、作業を中断しないタイミングでインストールします。ウィンドウが開いている間はインストールしません。

すぐにインストールするには、時計の横にあるアプリアイコンか、アプリの設定を使います。更新後は、設定に更新されたことが表示されます。

## ダウンロードを確認する

すべてのファイルにはGitHubのビルド来歴があり、The Machineのコードから専用のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

LinuxのAppImageと.debには、同じファイル名に`.sig`を付けた署名ファイルもあります。この署名は、アプリの更新確認に使う鍵で作成されています。minisignで確認する方法は、[デスクトップアプリのREADME](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)に記載されています。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントが開き、アプリに戻ります。セルフホスト版Machineでは、Tailscaleネットワーク内のコンピューターからMachineのアドレスを入力します。Machine自体を実行しているコンピューター（LinuxまたはmacOS）では、Tailscaleを使わずにアプリが自動でログインします。

Machineのページから専用リンク`computer.themachine.desktop://open`を使って、アプリを前面に表示できます。このリンクでできるのは、アプリを開くか、アプリ内のToDoを開くことだけです。

Todoist、Microsoft To Do、Google Tasksのタスクにある**The Machineで開く**または**チャット**をブラウザーで開くと、デスクトップアプリを使っているコンピューターでは、**このToDoをデスクトップアプリで開きますか？**と表示されます。**開く**を選ぶと、アプリで開きます。ブラウザーのページもそのまま使えます。

TickTickからコピーした内容にある**The Machineで開く**リンクも同じように使えます。

ChromeまたはEdgeのアプリとしてダッシュボードを使うには、[アプリをインストールする](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは表示されません。別のウィンドウが前面に出るか、アプリを最小化または閉じると、再び表示されます。モニターが複数ある場合は、アプリのウィンドウがあるモニターに表示されます。別の場所にドラッグして移動することもできます（Hyprland、Sway、KDEではメインモニターに表示されます）。ロボットの表示を切り替えるには、「設定」（Ctrl+comma、MacではCommand-comma）を開き、**ロボットを表示**を選びます。

Machineの再起動中、または3回続けて応答がないときは、ロボットのボックスに表示されます。Machineが応答すると、表示はすぐに消えます。

## 会議を録音する

アプリでは、ボットを参加させずに通話を録音できます。マイクの音声とコンピューターで再生される音声を、1つのトラックに録音します。Linuxでは利用できます。Windows（64-bit）とMacでは、Machineで有効にすると利用できます。

通話を録音するには、ロボットを右クリックするか、ボックスを開いて三点リーダーをクリックし、**会議を録音**を選びます。Windowsでは時計の横にあるアプリアイコンからも**会議を録音**を選べます。Macではメニューバーのアイコンから選べます。

カレンダーにあるZoom、Meet、Teamsの会議が始まると、ロボットが録音するかどうかを確認します（ロボットがない場合は、通知で確認します）。**録音**を選ぶまで録音は始まりません。Zoom、Meet、Teamsからすでにメモが作成される会議は候補に表示されません。ほかの人が主催するZoom会議は候補に表示されます。Zoomからメモを受け取れるのは、自分が主催した会議だけだからです。

録音中は、ロボットに赤い点と経過時間が表示されます。クリックすると一時停止または停止できます。通話が終わると自動で停止し、2時間後にも停止します。会議の参加者には、録音することを伝えてください。

Machineには30秒ごとの音声クリップが送られ、テキストだけが保存されます。メモとToDoは、[Watch](wear-os.md)から録音した場合と同じように作成されます。接続がない場合、クリップはコンピューター上で自分だけが読める状態で保管され、接続後に送信されます。録音が送られるのは、録音時にログインしていたMachineだけです。

アプリの通知は、ダッシュボードの「**デスクトップ**」列にある「**設定**」の「**通知**」に従います。[通知](notifications.md)をご覧ください。
