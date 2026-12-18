---
title: ChatGPT
area: connections
summary: ChatGPTでログインすると、自分のChatGPTプランでMachineを動かし、ChatGPTのスキルをインポートできます。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## 利用目的

ChatGPTでログインすると、自分のChatGPTプランを使ってMachineが読み取りや下書きを作成します。AIモデルのトレーニングは行いません。リクエストはアカウントとOpenAIの利用規約に基づいて、直接OpenAIに送信されます。

## ログイン

ホスティング版Machineでは、セットアップページで**ChatGPTでログイン**を押します。あとでログアウトした場合は、**ChatGPTに再接続**を押します。

**手順1。** [ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)を開きます。一番下にある「Codex、Excel、PowerPoint、Wordのデバイスコードでのログインを有効にする」をオンにします。すでにオンの場合は、手順2に進みます。この設定が見つからない場合は、職場向けプランを利用しています。詳しくは下記をご覧ください。

**手順2。** **コードをコピーしてOpenAIを開く**を押し、表示されたコードを貼り付けます。ChatGPTを使わない場合は、**別の方法を使う**を押します。

1分ほど待っても進まない場合は、[ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)でもう一度スイッチを確認してください。コードの有効期限が切れた場合は、**新しいコード**を押します。

ページに**付属のAIを使う**が表示された場合は、これを押すとログインせずに始められます。付属のAIは、EU内のMicrosoft Azure OpenAIで動作します。コードは**ChatGPTも接続**から引き続き使用できます。承認するとChatGPTに切り替わります。コードの有効期限が切れても付属のAIは引き続き動作し、新しいコードを発行できます。

自分のコンピューターでは、ターミナルで`openclaw models auth login`を実行します。

## 職場向けプラン

ChatGPT Business、Enterprise、Eduでは、メンバーがコードでログインできるかどうかをワークスペースで設定します。許可されていない間は、OpenAIのページにワークスペース管理者への問い合わせが表示され、セットアップページのコードの有効期限が切れます。

ワークスペースのオーナーまたは管理者は、ChatGPTで次の設定を行います。

1. [ワークスペースの設定、権限とロール](https://chatgpt.com/admin/permissions)を開きます。
2. 「Codex Local」（一部のワークスペースでは「Codex and Work Local」）を探します。
3. 「メンバーがCodexをローカルで使用できるようにする」（または「メンバーがCodexとWorkをローカルで使用できるようにする」）と「Codex CLIのデバイスコード認証を有効にする」をオンにします。

その後、コードを入力します。有効期限が切れている場合は、**新しいコード**を押します。管理者ではない場合は、この手順を管理者に送ってください。セットアップページに**付属のAIを使う**が表示されていれば、ログインせずに利用を始められます。

## 使用上限

ChatGPTプランには、5時間ごとの上限と週間上限があります。**設定**の**モデル**で、それぞれの使用量とリセット時刻を確認できます。自分のチャット用に余裕を残すため、バックグラウンド処理は上限に達するかなり前に一時停止します。上限に達すると、ダッシュボードの上部にリセット時刻が表示されます。[モデル](model.md)をご覧ください。

## ChatGPTのスキルをインポートする

**学び**の**スキル**で**インポート**を押し、**ChatGPTから**を選んで**自分のスキルを検索**を押します。インポートされるのは指示だけです。[スキル](skills.md)をご覧ください。

## 接続を解除する

セットアップページで別のモデルを選びます（自分のコンピューターの場合は、同じ方法で別のプロバイダーにログインします）。OpenAI側でアクセスを取り消すには、ChatGPTのセキュリティ設定でセッションからログアウトしてください。
