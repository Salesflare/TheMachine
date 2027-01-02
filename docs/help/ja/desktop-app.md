---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。専用ウィンドウでダッシュボードを開き、画面の隅にロボットを表示します。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
デスクトップアプリでは、専用ウィンドウでダッシュボードを開けます。画面の隅に小さなロボットが表示され、クリックするとToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。これはプロトタイプです。

## ダウンロード

各リンクから、いつでも最新バージョンをダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian用の[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、ArchとOmarchy用の[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターで**設定**の**アプリ**を開くと、3種類すべてが表示されます。使用中のコンピューターには**このコンピューター**と表示され、Macの場合はMac App Storeが開きます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、使用中のコンピューター向けのアプリをダウンロードするか、Linuxの場合は下記の手順を開けます。アプリでMachineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内には表示されません。

## Windows

インストーラーを開きます。管理者権限は不要で、自分だけにインストールされます。Salesflareによる署名済みです。WebView2を使ったことがないコンピューターでは、準備に数秒余計にかかります。準備が終わると、アプリがすぐに起動します。アプリは自動で更新されます（下記の「更新」を参照）。

## Mac

AppleシリコンまたはIntel搭載のmacOS 14以降では、Mac App Storeからダウンロードできます。アプリはストア経由で最新の状態に保たれます。

zipファイルはmacOS 13以降で使える同じアプリです。解凍してThe Machineを「アプリケーション」に移動し、そこから開きます。macOSからインターネット経由でダウンロードしたアプリを開くか確認されたら、「開く」を選びます。署名・公証済みで、自動的に更新されます。

## Linux

- どのディストリビューションでも使えます。`chmod +x`でAppImageに実行権限を付けて起動します。FUSEが見つからないと表示された場合は、`fuse3`をインストールします。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：PKGBUILDを空のフォルダーに置き、そこで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してインストールします。OmarchyのようにHyprlandを使っている場合、ロボットは独自のウィンドウを持たず、ほかのウィンドウより前面に表示されます。

AppImageと.debには署名があります。AppImageは、~/Applicationsなど自分のフォルダーに置くと自動で更新されます。.debとArchパッケージはaptとpacmanで管理します。新しいバージョンが出ると、ロボットのメニューに**更新できます…**と表示されます。また、設定から.debまたはPKGBUILDを**ダウンロード**できます。フォルダーに展開したAppImageは自動更新されません。AppImageは展開せず、そのまま使ってください。

## 更新

Windows、ストア以外からインストールしたMac、AppImageでは、数時間ごとに新しいバージョンを確認してダウンロードします。アプリの終了時、起動直後、またはアプリのウィンドウを30分間開いていないときなど、作業を妨げないタイミングでインストールします。ウィンドウが開いている間や会議を録音している間はインストールされません。録音が終わるまで更新は待機します。

すぐにインストールするには、時計の横にあるアプリアイコンか、アプリの設定を使います。更新後は、設定にその旨が表示されます。

## ダウンロードを確認する

すべてのファイルにはGitHubのビルド証明書が付いており、The Machineのコードから専用のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

Linux版のAppImageと.debには、署名ファイルも付属します（ファイル名の末尾に`.sig`を付けたもの）。署名には、アプリの更新確認に使う鍵が使われています。minisignでの確認方法は[デスクトップアプリのREADME](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)をご覧ください。

## ログイン

初回起動時は、ログイン画面が開きます。ホスティング版MachineまたはThe Machine Network上のMachineでは、ブラウザーでアカウントが開き、ログイン後にアプリへ戻ります。セルフホスト版Machineでは、Tailscaleネットワーク上のコンピューターからMachineのアドレスを入力します。Machine自体を実行しているコンピューター（LinuxまたはmacOS）では、Tailscaleを使わずにアプリが自動でログインします。

Machineのページから、専用リンク`computer.themachine.desktop://open`でアプリを前面に表示できます。このリンクで開けるのは、アプリ、ToDoの1件、または設定中のログイン画面だけです。

Todoist、Microsoft To Do、Google Tasksのタスクにある**Open in The Machine**または**チャット**をブラウザーで開くと、デスクトップアプリを使っているコンピューターでは、**このToDoをデスクトップアプリで開きますか？**と表示されます。**開く**を選ぶと、デスクトップアプリで開きます。ブラウザーのページもそのまま使えます。

TickTickのコピー本文にある**Open in The Machine**リンクも同じように動作します。

ChromeやEdgeのアプリとしてダッシュボードを使うには、[アプリをインストールする](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは非表示になります。別のウィンドウを前面にすると、またはアプリを最小化・終了すると再び表示されます。モニターが複数ある場合、アプリのウィンドウがあるモニターに表示されます。ドラッグして別の場所に移動することもできます（Hyprland、Sway、KDEではメインモニターに表示されます）。ロボットの表示を切り替えるには、「設定」（Ctrl+カンマ、MacではCommand+カンマ）から「ロボットを表示」を選びます。

Machineが再起動中の場合や、3回続けて応答しなかった場合は、ロボットのボックスに表示されます。応答があると表示は消えます。

依頼した作業の準備が完了すると、通知の代わりにロボットが手を挙げて知らせることがあります。試験運用中です。[通知](notifications.md#the-robot-raises-its-hand)をご覧ください。

## スクリーンショットからToDoを作成

アプリのメニューから**The Machineにスクリーンショットを送る**を選びます。Windowsでは時計の横にあるアプリアイコンから、Macではメニューバーから選べます。どのシステムでも、ロボットを右クリックしてメニューから選べます。範囲またはウィンドウを選ぶと、画像が入った**新しいToDo**が開きます。Escapeキーを押すと、スクリーンショットは撮影されません。ToDoに追加するまで、何も追加されません。

または、どのアプリでもCtrl+Shift+9（MacではCommand-Shift-9）を押します。設定でこのキー操作を無効にできます。Waylandを使うLinuxでは、初期状態で無効です。設定で有効にすると、デスクトップ環境で確認が表示されます。同じキー操作を別のアプリが使っている場合は、そのアプリで引き続き使われます。

Macでは、画面の録画をThe Machineに許可するか、一度だけ確認されます。許可しなかった場合は、「システム設定」の「プライバシーとセキュリティ」から「画面収録とシステムオーディオ録音」を許可してください。Mac App Store版では、ウィンドウまたは画面を選びます。macOSから確認されることはありません。Windowsでも確認はありません。Linuxでは、デスクトップ環境によっては先に確認されます。また、スクリーンショットを撮れないデスクトップ環境もあります。その場合、メニューに項目は表示されません。

## 会議を録音する

アプリでは、ボットを参加させずに通話を録音できます。マイクの音声とコンピューターから再生される音声を、1つのトラックに録音します。Linuxでは録音できます。Windows（64ビット）とMacでは、Machineで機能が有効になっている場合に録音できます。

通話を録音するには、ロボットを右クリックするか、ボックスを開いて三点リーダーをクリックし、「会議を録音」を選びます。Windowsでは時計の横にあるアプリアイコンからも「会議を録音」を選べます。Macではメニューバーのアイコンから選べます。

カレンダーにあるZoom、Meet、Teamsの会議が始まると、ロボットが録音するか確認します（ロボットを使っていない場合は通知で確認します）。「録音」を選ぶまで録音は始まりません。Zoom、Meet、Teamsからすでにメモが作られる会議は候補に表示されません。ほかの人が主催するZoom会議は候補に表示されます。Zoomから自分の会議のメモしか取得できないためです。

録音中はロボットに赤い点と時間が表示されます。クリックすると一時停止または停止できます。通話が終了すると自動で停止します。最長2時間で停止します。録音することを会議の参加者に伝えてください。

音声は30秒ごとのクリップに分けてMachineに送信され、テキストだけが保存されます。メモとToDoは、[ウォッチ](wear-os.md)で録音した場合と同じように作成されます。接続がない場合、クリップはコンピューターに保存され、自分だけが読める状態で、接続後に送信されます。録音は、録音時にログインしていたMachineにのみ送信されます。

アプリの通知は、ダッシュボードの**設定**にある**通知**の**デスクトップ**列に従います。[通知](notifications.md)をご覧ください。
