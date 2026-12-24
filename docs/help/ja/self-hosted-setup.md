---
title: 自分のコンピューターで実行する
area: getting-started
summary: オープンソースアプリをLinux、macOS、Windowsにインストールできます。無料で、自分のモデルとデータを使えます。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
自分のコンピューターでThe Machineを無料で実行できます。オープンソース（AGPL）で、データは自分の手元に残ります。インストールにはターミナルを使います。アカウントの接続には必要ありません。

## 必要なもの

- AI：ChatGPTまたはClaudeのプラン、もしくはAPIキー。
- Python 3.12以降と、Node.js 24（24.16以降）または26.1以降。25は対象外です。
- スマートフォンからダッシュボードにアクセスするためのTailscale。
- rootではない、通常のユーザーアカウント。

## インストールする

LinuxまたはmacOSの場合（macOSはベータ版）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

Windowsの場合（ベータ版）、WSL2内で動作します。PowerShellで`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`を実行してください。WSL2とUbuntu、アプリに必要なものをすべてセットアップしてから、`./install.sh`を実行します。

すでにそこでClaude Codeにログインしていて、有料のClaudeプランを利用していますか？インストーラーでMachineによる利用を許可すると、モデルに再度ログインする必要はありません。それ以外の場合は、ダッシュボードでAIを選びます。[AIを選ぶ](choose-your-ai.md)をご覧ください。

そのコンピューターですでにOpenClawを使っていますか？自分のMachineはOpenClawと連携し、モデルとログイン情報もそこから引き継ぎます。

インストーラーがアカウントを見つけて1つずつ接続し、機能を有効にする前に先週のプレビューを表示します。

## インストール後

- メールを接続するには、**ToDo**の上部にある**Gmail**（または**Outlook**）を押し、**このMachineをペアリング**を押してアカウントとペアリングします。アカウントを使わない場合は、そのすぐ下に**自分のアプリを使用**があります。
- 次に**Googleでログイン**（Outlookの場合は**Microsoftでログイン**）を押します。メールとカレンダーが一緒に接続されます。
- プレビューをスキップした場合、AIが短いテストに合格し、最初のメールが届くと、自分のMachineが初回の確認を開始します。**ToDo**に進行状況が表示され、その後、読み取った内容が表示されます。
- その他のデータソースを接続するには、**接続**からデータソースの種類を選びます。独自のGoogleクライアントまたはEntraアプリを使う場合は、ターミナルで`assistant connect`を実行してください。
- 自分のMachineを実行しているコンピューターで`assistant open`を実行すると、Tailscaleなしでダッシュボードを開けます。初回のインストール後は、自動で開きます。そのブラウザーは最後に使用してから30日間、ログイン状態を維持します。`assistant open --sign-out`を実行するとログアウトします。MacとWindowsではまだテストされていません。
- `assistant doctor`を実行して、すべて確認できます。問題ごとに修正方法が表示されます。
- 最新の署名済みリリースがインストールされ、何も実行されていない夜間に、署名済みリリースのみで自動更新されます。LinuxとWindowsではシステムタイマー、Macではバックグラウンドジョブが使われます。夜間にスリープしていたMacは、起動後に更新されます。更新に失敗した場合、または自分のMachineが1週間更新されていない場合は、ToDoに表示されます。手動で更新するには、代わりにconfig.jsonで`"auto_update": false`を設定し、もう一度`./install.sh`を実行してください。
- アカウントとペアリングすると、ログイン後にスマートフォンアプリから開けます。インストーラーの最後に案内が表示されます。後から設定する場合は、`assistant pair`を実行してください。解除するには、`assistant unpair`を実行します。

詳しいガイドはリポジトリにあります：[はじめに](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
