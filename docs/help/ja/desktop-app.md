---
title: デスクトップアプリ
area: getting-started
summary: Windows、Mac、Linuxで使えるThe Machine。独立したウィンドウにダッシュボードを表示し、画面の隅にロボットを表示します。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
デスクトップアプリを開くと、独立したウィンドウにダッシュボードが表示されます。画面の隅には小さなロボットが表示されます。クリックすると、ToDoを追加したり、メッセージについて質問したり、自分向けの情報を確認したりできます。現在はプロトタイプです。

## ダウンロード

各リンクから常に最新版をダウンロードできます。

- Windows 10または11、64ビット：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14以降のMac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13の場合、またはストアを使わない場合：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux、64ビット：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、UbuntuとDebian向けの[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)、またはArchとOmarchy向けの[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

ダッシュボードからもダウンロードできます。コンピューターで**設定**の**アプリ**を開くと、3種類すべてが表示されます。使用中のコンピューターには**このコンピューター**と表示されます。MacのリンクからはMac App Storeが開きます。**The Machineをもっと活用する**ToDoには**デスクトップアプリをダウンロード**があり、コンピューターに合ったアプリをダウンロードするか、Linuxの場合は以下の手順が表示されます。アプリでMachineにログインすると、このToDoは表示されなくなります。スマートフォンやデスクトップアプリ内では表示されません。

## Windows

インストーラーを開きます。管理者権限なしで自分だけにインストールされ、Salesflareの署名が付いています。WebView2を使ったことのないコンピューターでは、準備に数秒余計にかかります。その後、アプリがすぐに起動します。アプリは自動で更新されます（下記の「アップデート」を参照）。

## Mac

AppleシリコンまたはIntel搭載のmacOS 14以降のMacで、Mac App Storeからダウンロードできます。アップデートはストアが管理します。

zipファイルはmacOS 13以降で使える同じアプリです。解凍して、The Machineを「アプリケーション」に移動し、そこから開きます。macOSからインターネット経由で入手したアプリを開くか確認されたら、「開く」を選びます。署名と公証を受けており、自動で更新されます。

## Linux

- どのディストリビューションでも利用できます。`chmod +x`でAppImageに実行権限を付与して起動します。FUSEがないというメッセージが表示されたら、`fuse3`をインストールします。
- Ubuntu 22.04、Debian 12以降：`sudo apt install ./the-machine-desktop-amd64.deb`。WebKitGTKとgtk-layer-shellも一緒にインストールされます。
- ArchとOmarchy：空のフォルダーにPKGBUILDを置き、そこで`makepkg -si`を実行します。該当バージョンをダウンロードし、ファイル内のチェックサムと照合してからインストールします。OmarchyのようにHyprlandを使っている場合、ロボットは専用ウィンドウなしでほかのウィンドウより前面に表示されます。

AppImageと.debには署名が付いています。AppImageは、~/Applicationsなど自分のフォルダーに置くと自動で更新されます。.debとArchのパッケージはaptとpacmanで管理されます。新しいバージョンが公開されると、ロボットのメニューに「更新できます…」と表示され、設定には.debまたはPKGBUILDの「ダウンロード」が表示されます。フォルダーに展開したAppImageは自動更新されません。AppImageは展開せず、そのまま使ってください。

## アップデート

Windows、ストア以外から入手したMac版、AppImage版では、数時間ごとに新しいバージョンを確認してダウンロードします。アプリを終了したとき、起動直後、またはアプリのウィンドウを30分間開いていないときなど、作業の妨げにならないタイミングでインストールします。ウィンドウを開いている間はインストールされません。

すぐにインストールするには、時計の横にあるアプリアイコンか、アプリの設定を使います。アップデート後は、設定にそのことが表示されます。

## ダウンロードを確認する

すべてのファイルにGitHubのビルド来歴があり、The Machineのコードから専用のワークフローでビルドされたことを確認できます。[GitHub CLI](https://cli.github.com)を使う場合：`gh attestation verify <file> -R Salesflare/TheMachine`。

Linux版AppImageと.debには、アプリのアップデート確認に使われるキーで署名されたファイルも付属しています。ファイル名の末尾は`.sig`です。minisignでの確認方法は[デスクトップアプリのREADME](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)をご覧ください。

## ログイン

初回は、ログイン画面がウィンドウに表示されます。ホスティング版MachineまたはThe Machine Network上のMachineの場合、ブラウザーでアカウントを開き、アプリに戻ります。セルフホスト版Machineの場合は、Tailscaleネットワーク上のコンピューターからアクセスできるアドレスを入力します。Machine本体を実行しているコンピューター（LinuxまたはmacOS）では、Tailscaleを使わずに自動でログインします。

Machineのページには、アプリを前面に表示する専用リンク`computer.themachine.desktop://open`を設定できます。このリンクでできるのは、アプリを開くこと、またはアプリ内のToDoを開くことだけです。

Todoist、Microsoft To Do、Google Tasksのタスクにある**The Machineで開く**または**チャット**をブラウザーで開くと、デスクトップアプリを使っているコンピューターでは、ページに**このToDoをデスクトップアプリで開きますか？**と表示されます。**開く**を選ぶとアプリで開きます。ブラウザーのページも引き続き使えます。

TickTickからコピーした内容にある**The Machineで開く**リンクも、同じように動作します。

ChromeまたはEdgeのアプリとしてダッシュボードを使う方法については、[アプリをインストールする](phone-app.md)をご覧ください。

## ロボット

アプリのウィンドウが前面にある間、ロボットは非表示になります。別のウィンドウを前面にしたり、アプリを最小化または閉じたりすると、再び表示されます。モニターが複数ある場合は、アプリのウィンドウがあるモニターに表示されます。別の場所にドラッグして移動することもできます（Hyprland、Sway、KDEではメインモニターに表示されます）。表示・非表示を切り替えるには、**設定**（Ctrl+カンマ、MacではCommand+カンマ）で**ロボットを表示**を選びます。

Machineが再起動中の場合や、3回続けて応答がない場合は、ロボットのボックスに表示されます。応答があると、メッセージはすぐに消えます。

## 会議を録音する

Linuxでは、ボットを参加させずに通話を録音できます。マイクの音声とコンピューターから再生される音声を、1つのトラックに録音します。

カレンダーにあるZoom、Meet、Teamsの会議が始まると、ロボットが録音するかどうかを尋ねます（ロボットが非表示の場合は、通知で知らせます）。**録音**を選ぶまで録音は始まりません。メモがZoom、Meet、Teamsからすでに作成される会議は対象外です。ロボットのメニューから**会議を録音**を選ぶと、どの通話でも録音できます。

録音中は、ロボットに赤い点と経過時間が表示されます。クリックすると一時停止または停止できます。通話が終わると自動で停止し、最長2時間で録音が終了します。録音することを会議の参加者に伝えてください。

Machineは音声を30秒ずつ受け取り、テキストだけを保存します。その後、[ウォッチ](wear-os.md)から録音した場合と同じように、メモとToDoを作成します。接続がない場合、音声データはコンピューターに保存され、自分だけが読み取れます。接続が戻ると送信されます。録音データは、録音時にログインしていたMachineにのみ送信されます。

アプリの通知は、ダッシュボードの**設定**にある**通知**の**デスクトップ**列に従います。[通知](notifications.md)をご覧ください。
