---
title: 自分のコンピューターで実行する
area: getting-started
summary: Linux、macOS、Windowsにオープンソースアプリをインストールできます。無料で、自分のモデルとデータを使えます。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
The Machineを自分のコンピューターで無料で実行できます。オープンソース（AGPL）で、データは自分で管理できます。インストールにはターミナルが必要ですが、アカウントの接続には必要ありません。

## 必要なもの

- OpenClaw 2026.11.10以降。The Machineが使用するオープンソースのエージェントです。インストーラーからインストールできます。
- Python 3.12以降と、Node.js 24（24.22.1以降）または26.12.1以降。25は使用できません。
- スマートフォンからダッシュボードにアクセスするためのTailscale。
- rootではなく、通常のユーザーアカウント。

## インストール

LinuxまたはmacOSの場合（macOSはベータ版です）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Windowsの場合（ベータ版）、WSL2内で動作します。PowerShellで `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` を実行します。Ubuntuとアプリに必要なものを含むWSL2環境がセットアップされ、その後 `./install.sh` が実行されます。

インストーラーがアカウントを見つけて1つずつ接続し、機能が有効になる前に先週のプレビューを表示します。

## インストール後

- メールを接続するには、**ToDo**の上部にある「**Gmail**」（または「**Outlook**」）を押し、続けて「**このMachineをペアリング**」を選んでアカウントとペアリングします。アカウントがない場合は、そのすぐ下に「**自分のアプリを使用**」があります。
- 続けて「**Googleでログイン**」（Outlookの場合は「**Microsoftでログイン**」）を押します。メールとカレンダーが一緒に接続されます。
- その他の接続先は、「**接続**」から種類を選びます。独自のGoogleクライアントやEntraアプリを使う場合は、ターミナルで `assistant connect` を実行します。
- `assistant doctor` ですべて確認できます。問題ごとに修正方法が表示されます。
- 最新の署名済みリリースがインストールされ、アップデートも署名済みリリースとして提供されます。
- アカウントとペアリングすると、ログイン後にスマートフォンアプリから開けるようになります。ペアリングを解除すると、そのリンクが削除されます。

詳しいガイドはリポジトリにあります：[はじめに](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
