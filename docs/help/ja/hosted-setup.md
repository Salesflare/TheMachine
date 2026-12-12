---
title: ホスティング版 Machineを設定する
area: getting-started
summary: ログインして無料期間を始め、メールを接続してAIを選びます。数分で完了します。
code: onboarding.py, dashboard.html
site: Mail and Calendar, Your AI, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Sources, Ask for a source, Build it, Add a passkey, Use an authenticator app instead, Add to Claude, Back, Start free trial, Skip for now
order: 1
translated: 88d842a3c7a98d56
---
ホスティング版 Machineは、EU内のクラウドで専用に稼働します。稼働と更新はThe Machineが行います。

## 登録する

1. app.themachine.computerで、**Googleで続ける**または**Microsoftで続ける**を押します。アカウントが作成されます。Googleの場合は、同じ画面でGmailとカレンダーへのアクセスを求められます。許可すると、別のGoogle画面を開かずにメールが接続されます。 Gmailにチェックを入れなかった場合は、次の画面でもう一度確認します。**今はスキップ**を押すと後で設定できます。
2. Machineのサイズとアドレスを選びます。最初の{trial_days}日間は無料で、その期間が終わるまで料金は発生しません。設定中に支払いカードを求められなかった場合は、期間終了前にアカウントページでカードを追加してください。
3. **パスキーを追加**を押し、指紋、顔認証、またはデバイスのPINを使います。認証アプリを使う場合は、**代わりに認証アプリを使う**を開いてコードをスキャンし、6桁の数字を入力して**オンにする**を押します。

ChatGPTまたはClaudeでThe Machineを使っていましたか？パスキーを設定した後、**無料トライアルを開始**すると、AIの設定をせずにIncluded AIでMachineが設定され、接続が完了します。あとからいつでも**設定**の**モデル**で、ChatGPTまたはClaudeのログインに切り替えられます。メールは設定ページで接続してください。

## 設定ページ

設定は画面ごとに1つずつ進みます。プラン、パスキー、そして**メールとカレンダー**、**AIの設定**の順です。画面上部に現在のステップが表示されます。Machineはバックグラウンドで起動するため、起動を待つ必要はありません。

1. **メールとカレンダー**：**Googleに接続**または**Microsoftに接続**を押します。登録に使ったアカウントが最初に表示されます。Googleで登録したときにGmailとカレンダーへのアクセスを許可済みの場合、このステップは省略され、AIの設定に進みます。仕事用か個人用かはメールアドレスから判定されます。あとからアカウントで変更できます。[Gmail](gmail.md)と[Microsoft](microsoft.md)をご覧ください。
2. **AIの設定**：ChatGPTまたはClaudeにログインするか、AIプロバイダーのキーを貼り付けます。Claudeの場合は、Claudeのページに表示されたコードを貼り付けてください。プランがない場合は、ChatGPTかClaudeを利用するか、キーを使います。このステップには各プロバイダーのキーのページへのリンクがあり、料金はプロバイダーから利用分に応じて請求されます。[ChatGPT](chatgpt.md)をご覧ください。
**戻る**またはブラウザーの戻るボタンを押すと、前のステップに戻ります。メールとAIの接続が完了すると、ダッシュボードが表示されます。

最初のToDoがダッシュボードに届きます。Machineはまず最新のメールを確認し、次に過去7日分を確認します。対応が必要なものがない場合は、確認した内容と次に接続するものが表示されます。確認に失敗しても数分以内に再試行します。失敗が続く場合は、リストにその旨が表示されます。

設定中に任意の項目を求められることはありません。設定後は、設定ページの**いつでも追加**から**その他のソース**を開き、Slack、WhatsApp、GitHub、[Telegram](telegram.md)、[Codex](hand-to-agent.md)などを追加できます。役立つ場合は、ダッシュボードにもソースが提案されます。たとえば、メールが継続して届くようになると、GitHubが提案されます。

Machineの準備ができると、画面上部に**ダッシュボードを開く**が表示されます。**Claudeに追加**すると、ClaudeでメールやToDoについて質問できます。通知を受け取るには、The Machineをスマートフォンのホーム画面に追加してください。[アプリをインストールして通知をオンにする](phone-app.md)をご覧ください。

## ソースをリクエストする

必要なソースがありませんか？**ソース**の**ソースをリクエスト**でサービス名と読み取る内容を入力し、**作成する**を押します。自分のAIがMachine上でソースを作成し、テストします。共有を選ぶと、The MachineがGitHubで誰でも使えるように公開します。GitHubアカウントは不要です。[GitHubを接続](github.md)すると、作成者として表示されます。

## あとで戻る

設定ページはapp.themachine.computer/setupにあります。ソースはいつでも追加または削除できます。ダッシュボードの**設定**から**アカウントを開く**を選べます。
