---
title: Shortcut
area: connections
summary: 状態が変わったストーリーと、その担当者、期限を読み取ります。読み取り専用です。
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## 読み取る情報

Shortcutのワークスペースで状態が変わったストーリーと、その担当者、期限を読み取ります。

## できること

Shortcut上では何も操作しません。読み取り専用です。

## 接続する

1. ダッシュボードで **接続**、**プロジェクトとタスク**、Shortcutの順に選びます。または、ホスティング版Machineのセットアップページ app.themachine.computer/setup で **その他のソース**、Shortcutの順に選びます。自分のコンピューターでは、先にアカウントとペアリングしてください。
2. **Shortcutでログイン**を押して、読み取りアクセスを許可します。Shortcutには読み取りアクセスのみを要求します。
3. The Machineに戻ると、ログインをすぐに確認し、接続したアカウントとワークスペースを表示します。

複数のShortcutワークスペースを使っていますか？まずShortcutで対象のワークスペースに切り替えてください。別のワークスペースに接続するには、Shortcutをもう一度追加します。

## トークンを貼り付けて接続する

**またはAPIトークンを貼り付け**の下にある **トークンを取得**を押します。ShortcutのAPI Tokensページが新しいタブで開きます。トークンを作成してコピーし、貼り付けてから **接続**を押します。自分のコンピューターでは、`assistant connect shortcut`でもトークンを求められます。トークンはアカウント全体へのアクセス権を持ちますが、The Machineはトークンを使って読み取りのみを行います。

## 接続を解除する

- ダッシュボードで **接続**を開き、Shortcut、**詳細**、**接続を解除**の順に選びます。すでに取り込まれた情報は残ります。
- ホスティング版Machineでは、セットアップページでShortcutの横にある **削除**を押す方法もあります。

## Shortcutでアクセスを取り消す

貼り付けたトークンは、API Tokensページで削除してください。ログインして接続した場合は、ここで接続を解除すると、読み取りがすべて停止します。
