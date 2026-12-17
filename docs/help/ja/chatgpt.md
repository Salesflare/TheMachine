---
title: ChatGPT
area: connections
summary: ChatGPTでログインすると、ChatGPTのプランでMachineを実行し、ChatGPTのスキルをインポートできます。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 7c5c7de48c449a5b
---
## 何に使うか

ChatGPTでログインすると、ChatGPTのプランを使ってMachineが読み取りや下書き作成を行います。The Machine独自のAIはありません。リクエストはアカウントを通じてOpenAIに直接送信され、OpenAIの利用規約が適用されます。

## ログイン

ホスティング版Machineでは、セットアップページで**ChatGPTでログイン**を押します。後でログアウトした場合は、**ChatGPTに再接続**を押してください。

**ステップ1。** [ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)を開きます。ページの下部にある「Codex、Excel、PowerPoint、Wordのデバイスコードログインを有効にする」をオンにします。すでにオンの場合は、ステップ2に進みます。この設定が見つからない場合は、仕事用プランを利用しています。下記をご覧ください。

**ステップ2。** **コードをコピーして OpenAI を開く**を押し、開いたページにコードを貼り付けます。ChatGPTを使わない場合は、**別の方法を使う**を押します。

1分ほど待っても進まない場合は、[ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)でスイッチをもう一度確認してください。コードの有効期限が切れた場合は、**新しいコード**を押します。

**付属のAIを使う**が表示された場合は、押すとログインせずに使い始められます。コードは**ChatGPTにも接続**の下で引き続き有効です。承認すると、ChatGPTに切り替わります。コードの有効期限が切れても、付属のAIは引き続き使えます。新しいコードも取得できます。

自分のコンピューターでは、ターミナルで`openclaw models auth login`を実行します。

## 仕事用プラン

ChatGPT Business、Enterprise、Eduでは、コードでのログインをメンバーに許可するかどうかをワークスペースで決めます。許可されるまでは、OpenAIのページにワークスペース管理者への問い合わせが表示され、セットアップページのコードは期限切れになります。

ワークスペースのオーナーまたは管理者は、ChatGPTで次の設定を有効にします。

1. [ワークスペースの設定、権限とロール](https://chatgpt.com/admin/permissions)を開きます。
2. 「Codex Local」（一部のワークスペースでは「Codex and Work Local」）を探します。
3. 「メンバーにCodexのローカル使用を許可する」（または「メンバーにCodexとWorkのローカル使用を許可する」）と「Codex CLIのデバイスコード認証を有効にする」をオンにします。

その後、コードを入力します。有効期限が切れている場合は、**新しいコード**を押してください。管理者でない場合は、この手順を管理者に送ってください。セットアップページに**付属のAIを使う**が表示されていれば、ログインせずに使い始められます。

## 使用上限

ChatGPTのプランには、5時間ごとの上限と週ごとの上限があります。**設定**の**モデル**で、それぞれの使用量とリセット時刻を確認できます。自分のチャットに余裕を持たせるため、バックグラウンド処理は上限に達する前に一時停止します。上限に達すると、ダッシュボードの上部にリセット時刻が表示されます。[モデル](model.md)をご覧ください。

## ChatGPTのスキルをインポートする

**設定**の**スキル**で**インポート**を押し、**ChatGPTから**を選んで**自分のスキルを検索**を押します。インポートされるのはスキルの指示だけです。[スキル](skills.md)をご覧ください。

## 削除する

セットアップページで別のモデルを選びます（自分のコンピューターでは、同じ方法で別のプロバイダーにログインします）。OpenAI側でアクセスを停止するには、ChatGPTのセキュリティ設定でセッションからログアウトします。
