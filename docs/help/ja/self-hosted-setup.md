---
title: 自分のコンピューターで実行する
area: getting-started
summary: オープンソースアプリをLinux、macOS、Windowsにインストールできます。無料で、自分のモデルとデータを使えます。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
The Machineは自分のコンピューターで無料で実行できます。オープンソース（AGPL）で、データは自分の手元に残ります。インストールにはターミナルが必要ですが、アカウントの接続には必要ありません。

## 必要なもの

- OpenClaw 2026.11.10以降。The Machineが実行するオープンソースのエージェントです。インストーラーからインストールできます。
- Python 3.12以降と、Node.js 24（24.22.1以降）または26.12.1以降。25は使えません。
- スマートフォンからダッシュボードにアクセスするためのTailscale。
- rootではなく、通常のユーザーアカウント。

## インストールする

LinuxまたはmacOSの場合（macOSはベータ版です）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windowsの場合（ベータ版）、WSL2内で実行します。PowerShellで`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`を実行してください。WSL2とUbuntuをセットアップし、アプリに必要なものをすべてインストールしてから、`./install.sh`を実行します。

すでにClaude Codeにログインしていて、有料のClaudeプランを利用していますか？インストーラーでMachineによる利用を許可すると、モデルにもう一度ログインする必要はありません。

インストーラーがアカウントを見つけて1つずつ接続し、機能を有効にする前に先週のプレビューを表示します。

## インストール後

- メールを接続するには、**ToDo**の上部にある**Gmail**（または**Outlook**）を押し、**このMachineをペアリング**を選んでアカウントとペアリングします。アカウントを使わない場合は、そのすぐ下にある**自分のアプリを使用**を選びます。
- 次に**Googleでログイン**を押します（Outlookの場合は**Microsoftでログイン**）。メールとカレンダーが同時に接続されます。
- プレビューをスキップした場合は、AIが簡単なテストに合格し、最初のメールが届くと、Machineが最初の確認を始めます。**ToDo**で進行状況と、確認した内容を見られます。
- ほかのソースを接続するには、**接続**からソースの種類を選びます。独自のGoogleクライアントまたはEntraアプリを使う場合は、ターミナルで`assistant connect`を実行してください。
- Machineを実行しているコンピューターで`assistant open`を実行すると、Tailscaleを使わずにダッシュボードを開けます。初回のインストールでは、最後にダッシュボードが自動で開きます。そのブラウザーでは、最後に使ってから30日間ログイン状態が続きます。`assistant open --sign-out`を実行するとログアウトします。MacとWindowsではまだテストされていません。
- `assistant doctor`で問題がないか確認できます。問題ごとに修正方法が表示されます。
- 最新の署名付きリリースがインストールされ、何も実行されていない夜間に、署名付きリリースのみで自動更新されます。LinuxとWindowsではシステムタイマー、Macではバックグラウンドジョブを使います。夜間にスリープしていたMacは、スリープ解除時に更新されます。更新に失敗した場合や、Machineが1週間最新の状態でない場合は、ToDoで通知されます。手動で更新するには、代わりにconfig.jsonで`"auto_update": false`を設定し、もう一度`./install.sh`を実行してください。
- アカウントとペアリングすると、ログイン後にスマートフォンアプリから開けるようになります。インストーラーの最後に案内が表示されます。あとから設定するには、`assistant pair`を実行してください。解除するには、`assistant unpair`を実行してください。

詳しい手順はリポジトリをご覧ください：[はじめに](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
