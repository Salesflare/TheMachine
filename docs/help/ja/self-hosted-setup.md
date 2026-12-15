---
title: 自分のコンピューターで実行する
area: getting-started
summary: オープンソースアプリをLinux、macOS、Windowsにインストールできます。無料で、自分のモデルとデータを使えます。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
The Machineは自分のコンピューターで無料で実行できます。オープンソース（AGPL）で、データは自分の手元に残ります。インストールにはターミナルが必要ですが、アカウントの接続には必要ありません。

## 必要なもの

- The Machineが使うオープンソースエージェント、OpenClaw 2026.11.10以降。インストーラーからインストールできます。
- Python 3.12以降と、Node.js 24（24.22.1以降）または26.12.1以降。25は対象外です。
- スマートフォンからダッシュボードにアクセスするためのTailscale。
- rootではなく、通常のユーザーアカウント。

## インストールする

LinuxまたはmacOSの場合（macOSはベータ版です）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windowsの場合（ベータ版）、WSL2内で動作します。PowerShellで`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`を実行してください。WSL2とUbuntuをセットアップし、アプリに必要なものをすべてインストールしてから、`./install.sh`を実行します。

すでにそこでClaude Codeにログインしていて、有料のClaudeプランを利用していますか？インストーラーでMachineによる利用を許可すると、モデルに再度ログインする必要はありません。

インストーラーがアカウントを検出し、1つずつ接続します。機能を有効にする前に、先週のデータのプレビューが表示されます。

## インストール後

- メールを接続するには、**ToDo**の上部にある**Gmail**（または**Outlook**）を押し、**このMachineをペアリング**を選んでアカウントとペアリングします。アカウントがない場合は、その下に**自分のアプリを使用**が表示されます。
- 次に**Googleでログイン**（Outlookの場合は**Microsoftでログイン**）を押します。メールとカレンダーが一緒に接続されます。
- その他の接続先：**接続**から、接続先の種類を選びます。自分のGoogleクライアントまたはEntraアプリを使う場合は、ターミナルで`assistant connect`を実行します。
- Machineを実行しているコンピューターで`assistant open`を実行すると、Tailscaleなしでダッシュボードを開けます。初回インストールでは、最後に自動で開きます。そのブラウザーは最後に使ってから30日間ログイン状態を保ちます。`assistant open --sign-out`を実行するとログアウトします。MacとWindowsではまだテストされていません。
- `assistant doctor`を実行してすべてを確認できます。問題ごとに修正方法が表示されます。
- 最新の署名済みリリースがインストールされます。また、何も実行されていないときに、署名済みリリースのみを使って毎晩自動更新されます。LinuxとWindowsではシステムタイマー、Macではバックグラウンドジョブを使います。夜間にスリープしていたMacは、復帰時に更新されます。更新に失敗した場合、またはMachineが1週間最新の状態でない場合は、ToDoで通知されます。手動で更新するには、config.jsonで`"auto_update": false`を設定し、もう一度`./install.sh`を実行します。
- アカウントとペアリングすると、ログイン後にスマートフォンアプリでMachineが開きます。インストーラーの最後に案内が表示されます。後から実行する場合は`assistant pair`を使います。ペアリングを解除するには`assistant unpair`を実行します。

詳しい手順はリポジトリの[はじめに](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)をご覧ください。
