---
title: 自分のコンピューターで実行する
area: getting-started
summary: オープンソースアプリをLinux、macOS、Windowsにインストールできます。無料で、自分のモデルとデータを使えます。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
自分のコンピューターでThe Machineを無料で実行できます。オープンソース（AGPL）で、データは自分のもとに残ります。インストールにはターミナルを使いますが、アカウントの接続には必要ありません。

## 必要なもの

- The Machineが実行するオープンソースエージェント、OpenClaw 2026.11.10以降。インストーラーからインストールできます。
- Python 3.12以降と、Node.js 24（24.22.1以降）または26.12.1以降。25は使えません。
- スマートフォンからダッシュボードにアクセスするためのTailscale。
- rootではなく、通常のユーザーアカウント。

## インストールする

LinuxまたはmacOSの場合（macOSはベータ版です）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windowsの場合（ベータ版）、WSL2内で実行します。PowerShellで`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`を実行してください。WSL2とUbuntu、アプリに必要なものがすべてセットアップされ、その後`./install.sh`が実行されます。

すでにClaude Codeにログインしていて、有料のClaudeプランを利用していますか？インストーラーがMachineでそのプランを使うか確認するので、モデルに再度ログインする必要はありません。

インストーラーがアカウントを見つけて1つずつ接続し、機能を有効にする前に先週のプレビューを表示します。

## インストール後

- メールを接続するには、**ToDo**の上部にある**Gmail**（または**Outlook**）を押し、**このMachineをペアリング**を選んでアカウントとペアリングします。アカウントがない場合は、そのすぐ下に**自分のアプリを使用**があります。
- 続いて**Googleでログイン**（Outlookの場合は**Microsoftでログイン**）を押します。メールとカレンダーが一緒に接続されます。
- その他のデータソースは、**接続**からソースの種類を選びます。自分のGoogleクライアントまたはEntraアプリを使う場合は、ターミナルで`assistant connect`を実行します。
- Machineを実行しているコンピューターで`assistant open`を実行すると、Tailscaleなしでダッシュボードを開けます。そのブラウザーでは、最後に使用してから30日間ログイン状態が維持されます。`assistant open --sign-out`を実行するとログアウトします。MacとWindowsではまだテストされていません。
- `assistant doctor`を実行して問題がないか確認します。問題ごとに修正方法が表示されます。
- 最新の署名済みリリースがインストールされます。実行中の処理がないときに、署名済みリリースのみを毎晩自動で更新します。LinuxとWindowsではシステムタイマー、Macではバックグラウンドジョブを使います。夜間スリープしていたMacは、復帰時に更新されます。更新に失敗した場合、またはMachineが1週間更新されていない場合は、ToDoで通知されます。手動で更新するには、config.jsonで`"auto_update": false`を設定し、もう一度`./install.sh`を実行します。
- アカウントとペアリングすると、ログイン後にスマートフォンアプリからMachineを開けます。インストーラーの最後に案内が表示されます。後から設定する場合は`assistant pair`を実行します。解除するには`assistant unpair`を実行します。

詳しいガイドはリポジトリにあります：[はじめに](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
