---
title: ChatGPT
area: connections
summary: ChatGPTでログインすると、ChatGPTのプランでMachineを動かし、ChatGPTのスキルをインポートできます。
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 93a2ee5fe628f599
---
## 用途

ChatGPTでログインすると、Machineは自分のChatGPTプランを使って読み取りや下書きを行います。AIモデルのトレーニングにリクエストを使うことはありません。リクエストはアカウントに紐づき、OpenAIの利用規約に基づいて直接OpenAIに送信されます。

## ログイン

ホスティング版Machineでは、セットアップページで **ChatGPTでログイン** を押します。あとでログアウトした場合は、**ChatGPTに再接続** を押してください。

**手順1。** [ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)を開きます。一番下にある「Codex、Excel、PowerPoint、Wordのデバイスコードログインを有効にする」をオンにします。すでにオンの場合は、手順2に進みます。項目が見つからない場合は、職場向けプランを利用しています。下をご覧ください。

**手順2。** **コードをコピーしてOpenAIを開く** を押し、表示されたコードを貼り付けます。ChatGPTを使わない場合は、**別の方法を使う** を押します。

1分ほど待っても進まない場合は、[ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)でもう一度スイッチを確認します。コードの有効期限が切れた場合は、**新しいコード** を押します。

ページに **付属のAIを使う** が表示された場合は、押すとログインせずに始められます。付属のAIはMicrosoft Azure OpenAIで動作します。リクエストはEU域外で処理される場合もあります。コードは **ChatGPTにも接続** の下に引き続き表示されます。承認すると、ChatGPTに切り替わります。コードの有効期限が切れても、付属のAIはそのまま使えます。新しいコードも取得できます。

自分のコンピューターでは、**設定** の **モデル** で **ChatGPTで続行** を押します。そこでMachineがOpenClawと連携している場合は、ターミナルで `openclaw models auth login` を実行します。

## 職場向けプラン

ChatGPT Business、Enterprise、Eduでは、メンバーがコードでログインできるかどうかはワークスペースの設定で決まります。許可されるまでは、OpenAIのページにワークスペース管理者への問い合わせが表示され、セットアップページのコードは有効期限切れになります。

ワークスペースのオーナーまたは管理者は、ChatGPTで次の設定を行います。

1. [ワークスペースの設定、権限とロール](https://chatgpt.com/admin/permissions)を開きます。
2. 「Codex Local」（一部のワークスペースでは「Codex and Work Local」）を探します。
3. 「メンバーによるCodexのローカル利用を許可する」（または「メンバーによるCodexとWorkのローカル利用を許可する」）と「Codex CLIのデバイスコード認証を有効にする」をオンにします。

その後、コードを入力します。有効期限が切れている場合は、**新しいコード** を押します。管理者でない場合は、この手順を管理者に送ってください。セットアップページに **付属のAIを使う** が表示されていれば、ログインせずに使い始められます。

## 使用上限

ChatGPTのプランには、5時間ごとの上限と週ごとの上限があります。**設定** の **モデル** で、それぞれの使用量とリセット時刻を確認できます。自分のチャットに余裕を残すため、バックグラウンド処理は上限に達するかなり前に一時停止します。上限に達すると、ダッシュボードの上部にリセット時刻が表示されます。[モデル](model.md)をご覧ください。

## ChatGPTのスキルをインポートする

**学び** の **スキル** で **インポート** を押し、**ChatGPTから** を選んで **自分のスキルを検索** を押します。インポートされるのはスキルの指示のみです。[スキル](skills.md)をご覧ください。

## 接続を解除する

セットアップページで別のモデルを選びます（自分のコンピューターでは、同じ方法で別のプロバイダーにログインします）。OpenAI側でのアクセスを取り消すには、ChatGPTのセキュリティ設定でセッションからログアウトします。
