---
title: ChatGPT
area: connections
summary: ChatGPTでログインすると、ChatGPTのプランでMachineを動かし、ChatGPTのスキルをインポートできます。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## 目的

ChatGPTでログインすると、自分のChatGPTプランを使って、MachineがChatGPTで読み取りや下書きを行います。The Machine独自のAIはありません。リクエストはアカウントとOpenAIの利用規約に基づいて、OpenAIに直接送信されます。

## ログイン

ホスティング版 Machineでは、セットアップページで**ChatGPTでログイン**を押し、ChatGPTに表示されたコードを入力します。あとでログアウトした場合は、**ChatGPTに再接続**を押します。

OpenAIでコードが拒否された場合は、[ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)を開き、ページの一番下までスクロールして「Codex、Excel、PowerPoint、Wordのデバイスコードログインを有効にする」をオンにします。その後、コードをもう一度入力します。

このスイッチが表示されない場合は、仕事用プランを利用しています。詳しくは以下をご覧ください。

自分のコンピューターでは、ターミナルで`openclaw models auth login`を実行します。

## 仕事用プラン

ChatGPT Business、Enterprise、Eduでは、コードでのログインをメンバーに許可するかどうかをワークスペースで決めます。許可されるまでは、OpenAIのページにワークスペース管理者への連絡を求めるメッセージが表示され、セットアップページのコードは期限切れになります。

ワークスペースのオーナーまたは管理者は、ChatGPTで次の設定を行います。

1. [ワークスペースの設定、権限とロール](https://chatgpt.com/admin/permissions)を開きます。
2. 「Codex Local」（一部のワークスペースでは「Codex and Work Local」）を探します。
3. 「メンバーによるCodexのローカル利用を許可する」（または「メンバーによるCodexとWorkのローカル利用を許可する」）と「Codex CLIのデバイスコード認証を有効にする」をオンにします。

その後、セットアップページで**新しいコードを取得**を押します。管理者でない場合は、この手順を管理者に送ってください。その間は、コードの下にある**付属のAIを使う**（コードの期限が切れた後は**付属のAIを使う**）を押すと、ログインせずに利用を始められます。後からChatGPTに切り替えることもできます。

## 使用量の上限

ChatGPTのプランには、5時間ごとの上限と週ごとの上限があります。**設定**の**モデル**で、それぞれの使用量とリセット時刻を確認できます。自分のチャットに使える余裕を残すため、バックグラウンドの作業は上限に達するかなり前に一時停止します。上限に達すると、ダッシュボードの上部にリセット時刻が表示されます。[モデル](model.md)をご覧ください。

## ChatGPTのスキルをインポートする

**設定**の**スキル**で**インポート**を押し、**ChatGPTから**を選んで**自分のスキルを検索**を押します。インポートされるのはスキルの指示だけです。[スキル](skills.md)をご覧ください。

## 削除する

セットアップページで別のモデルを選びます（自分のコンピューターでは、同じ手順で別のプロバイダーにログインします）。OpenAI側でアクセスを停止するには、ChatGPTのセキュリティ設定でセッションからログアウトします。
