---
title: 自分のコンピューターで実行する
area: getting-started
summary: オープンソースアプリをLinux、macOS、Windowsにインストールできます。無料で、自分のモデルとデータを使えます。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
The Machineを自分のコンピューターで無料で実行できます。オープンソース（AGPL）で、データは自分の手元に残ります。インストールにはターミナルが必要ですが、アカウントの接続には必要ありません。

## 必要なもの

- OpenClaw 2026.11.10以降。The Machineが動作するオープンソースのエージェントです。インストーラーからインストールできます。
- Python 3.12以降と、Node.js 24（24.22.1以降）または26.12.1以降。25は対象外です。
- スマートフォンからダッシュボードにアクセスするためのTailscale。
- rootではない通常のユーザーアカウント。

## インストール

LinuxまたはmacOSの場合（macOSはベータ版です）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windowsの場合（ベータ版）、WSL2内で動作します。PowerShellで `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` を実行します。WSL2とUbuntu、アプリに必要なものをセットアップし、その後 `./install.sh` を実行します。

そこでClaude Codeにログイン済みで、有料のClaudeプランを利用していますか？インストーラーで、そのプランをMachineから利用するか確認されます。利用すると、モデルに再度ログインする必要はありません。

インストーラーがアカウントを検出し、1つずつ接続します。接続を有効にする前に、先週のプレビューが表示されます。

## インストール後

- メールを接続するには、**ToDo**の上部にある**Gmail**（または**Outlook**）を押し、**このMachineをペアリング**を押してアカウントとペアリングします。アカウントを使わない場合は、そのすぐ下にある**自分のアプリを使用**を選びます。
- 次に**Googleでログイン**（Outlookの場合は**Microsoftでログイン**）を押します。メールとカレンダーがまとめて接続されます。
- その他の接続先は、**接続**から接続先の種類を選びます。自分のGoogleクライアントまたはEntraアプリを使う場合は、ターミナルで `assistant connect` を実行します。
- `assistant doctor` ですべて確認できます。問題ごとに修正方法が表示されます。
- 最新の署名済みリリースがインストールされます。アプリが動作していない夜間に、署名済みリリースのみで自動更新されます。LinuxとWindowsではシステムタイマー、Macではバックグラウンドジョブが使われます。Macが夜間にスリープしていた場合は、起動時に更新されます。更新に失敗した場合や、Machineが1週間更新されていない場合は、ToDoに表示されます。手動で更新するには、config.jsonで `"auto_update": false` を設定し、もう一度 `./install.sh` を実行します。
- アカウントとペアリングすると、ログイン後にスマートフォンアプリからMachineを開けます。インストーラーの最後に案内が表示されます。後から実行する場合は `assistant pair` を使います。解除するには `assistant unpair` を実行します。

詳しい手順はリポジトリをご覧ください：[はじめに](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
