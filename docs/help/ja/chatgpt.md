---
title: ChatGPT
area: connections
summary: ChatGPTでログインすると、自分のChatGPTプランでMachineを使い、ChatGPTのスキルをインポートできます。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## 用途

ChatGPTでログインすると、自分のChatGPTプランでChatGPTを使って情報を読み取り、下書きを作成できます。The Machineには独自のAIはありません。リクエストは自分のアカウントでOpenAIに直接送信され、OpenAIの利用規約が適用されます。

## ログイン

ホスティング版Machineでは、セットアップページで **ChatGPTでログイン** を押し、表示されたコードをChatGPTで入力します。あとでログアウトした場合は、**ChatGPTに再接続** を押してください。

OpenAIがコードを拒否した場合は、[ChatGPTのセキュリティ設定](https://chatgpt.com/settings/security)を開き、一番下までスクロールして「Codex、Excel、PowerPoint、Wordのデバイスコードログインを有効にする」をオンにしてください。その後、もう一度コードを入力します。

このスイッチが表示されない場合は、仕事用プランを利用しています。詳しくは以下をご覧ください。

自分のコンピューターでは、ターミナルで `openclaw models auth login` を実行します。

## 仕事用プラン

ChatGPT Business、Enterprise、Eduでは、メンバーがコードでログインできるかどうかはワークスペースの設定によって決まります。許可されていない間は、OpenAIのページにワークスペース管理者への問い合わせが表示され、セットアップページのコードは期限切れになります。

ワークスペースのオーナーまたは管理者は、ChatGPTで次の設定をオンにします。

1. [ワークスペースの設定、権限とロール](https://chatgpt.com/admin/permissions)を開きます。
2. 「Codex Local」（一部のワークスペースでは「Codex and Work Local」）を探します。
3. 「メンバーにCodexのローカル利用を許可する」（または「メンバーにCodexとWorkのローカル利用を許可する」）と「Codex CLIのデバイスコード認証を有効にする」をオンにします。

その後、セットアップページで **新しいコードを取得** を押してください。管理者でない場合は、この手順を管理者に送ってください。その間、同じ手順にある **付属のAIを使う** を押せば、ログインせずに使い始められます。あとからChatGPTに切り替えられます。

## 使用量の上限

ChatGPTのプランには、5時間ごとの上限と週ごとの上限があります。**設定** の **モデル** で、それぞれの使用量とリセット時刻を確認できます。自分のチャット用の余裕を残すため、バックグラウンド処理は上限に達するかなり前に一時停止します。上限に達すると、ダッシュボードの上部にリセット時刻が表示されます。[モデル](model.md)をご覧ください。

## ChatGPTのスキルをインポート

**設定** の **スキル** を開き、**インポート** を押して **ChatGPTから** を選び、**自分のスキルを検索** を押します。インポートされるのはスキルの指示だけです。[スキル](skills.md)をご覧ください。

## 連携を解除

セットアップページで別のモデルを選んでください（自分のコンピューターでは、同じ方法で別のプロバイダーにログインしてください）。OpenAI側のアクセスを停止するには、ChatGPTのセキュリティ設定でセッションからログアウトしてください。
