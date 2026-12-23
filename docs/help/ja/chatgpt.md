---
title: ChatGPT
area: connections
summary: ChatGPTでログインすると、ChatGPTのプランでMachineを利用でき、ChatGPTのスキルをインポートできます。
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## できること

ChatGPTでログインすると、利用中のChatGPTプランでMachineがChatGPTを使って読み取りや下書きを行います。AIモデルのトレーニングは行いません。リクエストはアカウントとOpenAIの利用規約に基づいて、OpenAIに直接送信されます。

## ログイン

ホスティング版 Machineでは、セットアップページで**ChatGPTでログイン**を押します。あとでログアウトした場合は、**ChatGPTに再接続**を押してください。

**ステップ1.** [ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)を開きます。ページの一番下にある「**Codex、Excel、PowerPoint、Wordのデバイスコードログインを有効にする**」をオンにします。すでにオンの場合は、ステップ2に進みます。項目が見つからない場合は、仕事用プランを利用しています。詳しくは下をご覧ください。

**ステップ2.** **コードをコピーしてOpenAIを開く**を押し、表示されたページにコードを貼り付けます。ChatGPTを使わない場合は、**別の方法を使う**を押してください。

1分ほど待っても進まない場合は、[ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)でもう一度スイッチを確認してください。コードの有効期限が切れた場合は、**新しいコード**を押します。

**付属のAIを使う**が表示された場合は、押すとログインせずに使い始められます。付属のAIはMicrosoft Azure OpenAI上で動作します。リクエストはEU外で処理されることもあります。コードは**ChatGPTにも接続**から引き続き使えます。承認するとChatGPTに切り替わります。コードの有効期限が切れても付属のAIはそのまま使えます。新しいコードも取得できます。

自分のコンピューターで使う場合は、ターミナルで`openclaw models auth login`を実行します。

## 仕事用プラン

ChatGPT Business、Enterprise、Eduでは、メンバーがコードでログインできるかどうかはワークスペースの設定で決まります。許可されるまでは、OpenAIのページにワークスペース管理者への問い合わせが表示され、セットアップページのコードは期限切れになります。

ワークスペースのオーナーまたは管理者は、ChatGPTで次の設定を行います。

1. [ワークスペースの設定、権限とロール](https://chatgpt.com/admin/permissions)を開きます。
2. 「Codex Local」を探します（ワークスペースによっては「Codex and Work Local」と表示されます）。
3. 「メンバーがCodexをローカルで使うことを許可する」（または「メンバーがCodex and Workをローカルで使うことを許可する」）と「Codex CLIのデバイスコード認証を有効にする」をオンにします。

その後、コードを入力します。有効期限が切れている場合は、**新しいコード**を押してください。管理者でない場合は、この手順を管理者に送ってください。セットアップページに**付属のAIを使う**が表示されていれば、ログインせずに使い始められます。

## 使用量の上限

ChatGPTのプランには、5時間ごとの上限と週間上限があります。使用量とリセット時刻は、**設定**の**モデル**で確認できます。自分のチャット用の余裕を残すため、バックグラウンド処理は上限に達するかなり前に一時停止します。上限に達すると、ダッシュボードの上部にリセット時刻が表示されます。[モデル](model.md)をご覧ください。

## ChatGPTのスキルをインポートする

**学び**の**スキル**で**インポート**を押し、**ChatGPTから**を選んで**自分のスキルを検索**を押します。インポートされるのはスキルの指示のみです。[スキル](skills.md)をご覧ください。

## 接続を解除する

セットアップページで別のモデルを選びます（自分のコンピューターでは、同じ手順で別のプロバイダーにログインします）。OpenAI側でアクセスを停止するには、ChatGPTのセキュリティ設定からセッションをログアウトします。
