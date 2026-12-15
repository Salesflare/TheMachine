---
title: 自分のコンピューターで実行する
area: getting-started
summary: オープンソースアプリをLinux、macOS、Windowsにインストールできます。無料で、自分のモデルとデータを使えます。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
The Machineを自分のコンピューターで無料で実行できます。オープンソース（AGPL）で、データは自分の手元に残ります。インストールにはターミナルが必要ですが、アカウントの接続には必要ありません。

## 必要なもの

- OpenClaw 2026.11.10以降。The Machineが実行するオープンソースのエージェントです。インストーラーからインストールできます。
- Python 3.12以降と、Node.js 24（24.22.1以降）または26.12.1以降。25は対象外です。
- スマートフォンからダッシュボードにアクセスするためのTailscale。
- rootではなく、通常のユーザーアカウント。

## インストール

LinuxまたはmacOSの場合（macOSはベータ版です）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windowsの場合（ベータ版）、WSL2内で実行します。PowerShellで`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`を実行してください。WSL2とUbuntu、アプリに必要なものをすべてセットアップしたあと、`./install.sh`を実行します。

インストーラーがアカウントを見つけて1つずつ接続し、機能を有効にする前に先週分のプレビューを表示します。

## インストール後

- メールを接続するには、**ToDo**の上部にある**Gmail**（または**Outlook**）を押し、**このMachineをペアリング**を押してアカウントとペアリングします。アカウントがない場合は、そのすぐ下に**自分のアプリを使用**があります。
- 次に**Googleでログイン**（Outlookの場合は**Microsoftでログイン**）を押します。メールとカレンダーが一緒に接続されます。
- その他のソースは、**接続**からソースの種類を選びます。自分のGoogleクライアントまたはEntraアプリを使う場合は、ターミナルで`assistant connect`を実行します。
- `assistant doctor`を実行して、すべて確認します。問題ごとに修正方法が表示されます。
- 最新の署名付きリリースがインストールされ、何も実行されていないときに、署名付きリリースのみを使って毎晩自動更新されます。LinuxとWindowsではシステムタイマー、Macではバックグラウンドジョブで更新します。夜間にスリープしていたMacは、起動時に更新されます。更新に失敗したときや、Machineが1週間更新されていないときは、ToDoでお知らせします。手動で更新するには、config.jsonで`"auto_update": false`を設定し、もう一度`./install.sh`を実行します。
- アカウントとペアリングすると、ログイン後にスマートフォンアプリからMachineを開けます。インストーラーの最後に案内が表示されます。あとから実行するには、`assistant pair`を実行してください。ペアリングを解除すると、この連携が削除されます。

詳しいガイドはリポジトリをご覧ください：[はじめに](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
