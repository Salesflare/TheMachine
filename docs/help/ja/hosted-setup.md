---
title: ホスティング版 Machineを設定する
area: getting-started
summary: ログインして無料期間を開始し、メールを接続してAIを選びます。数分で完了します。
code: onboarding.py, dashboard.html
site: Mail and Calendar, Your AI, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Sources, Ask for a source, Build it, Add a passkey, Use an authenticator app instead, Add to Claude, Back
order: 1
translated: 114b5cf3853a4546
---
ホスティング版 Machineは、EUのクラウドで自分専用に動作します。稼働とアップデートはThe Machineが管理します。

## 登録する

1. app.themachine.computerで**Googleで続行**または**Microsoftで続行**を押します。アカウントが作成されます。Googleの場合、同じ画面でGmailとカレンダーへのアクセスも求められます。許可すると、別のGoogle画面を開かずにメールが接続されます。
2. Machineのサイズとアドレスを選びます。最初の{trial_days}日間は無料で、期間が終わるまでは課金されません。設定中に支払いカードを求められなかった場合は、その前にアカウントページでカードを追加してください。
3. **パスキーを追加**を押し、指紋、顔、またはデバイスのPINを使います。認証アプリを使う場合は、**代わりに認証アプリを使う**を開いてコードをスキャンし、6桁の数字を入力して**オンにする**を押します。

## 設定ページ

設定は画面ごとに1つのステップで進みます。プラン、パスキー、**メールとカレンダー**、最後に**AI**です。画面上部に現在のステップが表示されます。Machineはバックグラウンドで起動するため、待つ必要はありません。

1. **メールとカレンダー**：**Googleに接続**または**Microsoftに接続**を押します。登録に使ったアカウントが最初に表示されます。Googleで登録したときにGmailとカレンダーへのアクセスを許可している場合、このステップは省略され、AIの設定に進みます。仕事用か個人用かはメールアドレスから判定されます。アカウントで後から変更できます。[Gmail](gmail.md)と[Microsoft](microsoft.md)をご覧ください。
2. **AI**：ChatGPTまたはClaudeにログインするか、AIプロバイダーのキーを貼り付けます。Claudeの場合は、Claudeのページに表示されるコードを貼り付けます。プランがない場合は、ChatGPTまたはClaudeを利用するか、キーを使います。このステップから各プロバイダーのキーのページに移動できます。料金はプロバイダーから利用量に応じて請求されます。[ChatGPT](chatgpt.md)をご覧ください。
**戻る**またはブラウザーの戻るボタンを押すと、前のステップに戻ります。メールとAIの接続が完了すると、ダッシュボードが表示されます。

最初のToDoがダッシュボードに届きます。Machineはまず最新のメールを確認し、次に過去7日分を確認します。対応が必要なものがない場合は、確認した内容と次に接続するものが表示されます。確認に失敗した場合は数分以内に再試行されます。何度試しても失敗する場合は、一覧に表示されます。

設定中に任意の項目を求められることはありません。設定ページの**いつでも追加**から、Slack、WhatsApp、GitHub、[Telegram](telegram.md)、[Codex](hand-to-agent.md)などの**その他のソース**を追加できます。ダッシュボードにも、役立つタイミングでソースが提案されます。たとえば、GitHubからのメールが届き続けると、GitHubが提案されます。

Machineの準備ができると、画面上部に**ダッシュボードを開く**が表示されます。**Claudeに追加**すると、ClaudeにメールやToDoについて質問できます。通知を受け取るには、The Machineをスマートフォンのホーム画面に追加してください。[アプリをインストールして通知をオンにする](phone-app.md)をご覧ください。

## ソースをリクエストする

必要なソースが見つからない場合は、**ソース**の**ソースをリクエスト**から、サービス名と読み込む内容を入力し、**作成**を押します。自分のAIがMachine上でソースを作成してテストします。共有を選ぶと、The MachineがGitHubで公開し、誰でも使えるようにします。GitHubアカウントは必要ありません。クレジットを表示するには、[GitHubを接続](github.md)してください。

## あとで設定する

設定ページはapp.themachine.computer/setupからいつでも開けます。ソースはいつでも追加または削除できます。ダッシュボードの**設定**から**アカウントを開く**を選べます。
