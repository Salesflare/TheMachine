---
title: Telegram
area: connections
summary: TelegramでToDoを受け取り、ダッシュボードと同じボタンを使えます。自分専用のボットを通じて、The Machineに何でも質問できます。設定は任意です。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## できること

自分専用のボットから、[勤務時間](work-hours.md)内にTelegramでToDoを受け取れます。各ToDoには、ダッシュボードと同じボタンが付きます。**実行**、**スヌーズ**、**修正を依頼**、**完了**、**不要**、準備したメッセージを送る**送信**です。代わりにThe MachineにTelegramのチャットを読ませる方法は、[Telegramのチャット](telegram-chats.md)をご覧ください。

設定は任意です。スマートフォンアプリでも、同じToDoを通知で受け取れます。

## 送信できる内容

自分専用のボットから、自分宛てのメッセージだけを送信します。他の人宛てのメッセージには、引き続きToDoでの承認が必要です。

## 接続する

ホスティング版Machineの場合：

1. Telegramで@BotFatherにメッセージを送り、/newbotを送信します。表示されたトークンをコピーします。
2. セットアップページの**いつでも追加**からTelegramを開き、トークンを貼り付けて**自分のボットを追加**を押します。

いつでも追加できます。

自分のコンピューターでは、インストーラーでトークンを入力するか、TelegramユーザーIDを指定して`assistant telegram on`を実行します。

## OpenClawで変更される内容

自分のコンピューターで、ToDoがOpenClawのボット経由で届いている間だけ適用されます。インストーラーは、まだ設定されていない項目をOpenClawで2つ、一度だけ設定し、その内容を知らせます。

- リンクプレビューをオフにします（`channels.telegram.linkPreview`）。オンのままだと、タップする前にTelegramがメッセージ内の最初のリンクを自動で開きます。
- 返信したメッセージを記録します（`logging.audit.messages`）。[Machineの状態](gateway-log.md)を接続している場合に限ります。記録はメッセージ本文を含まず、自分のコンピューターに保存されます。返信がなかったメッセージを把握するためのものです。

いつでも元に戻せます。The Machineが再設定することはありません。下記のThe Machine専用ボットを使う場合は、どちらも不要で、設定もされません。

## ToDo専用のボットを用意する

Telegramを接続すると、The Machine専用のボットを設定できます。このボットのボタンは常に機能し、音声メッセージで**修正を依頼**することもできます。

1. Telegramで@BotFatherにメッセージを送り、/newbotを送信します。表示されたトークンをコピーします。
2. **設定**の**通知**で、Telegramの横にある**設定する**を押し、トークンを貼り付けて**接続**を押します。
3. **Telegramを開く**を押し、新しいボットで**始める**を押します。操作できるのは自分だけです。ボットは他の人には応答しません。

以降、新しいToDo、リマインダー、質問はそのボットに届きます。古いボットの最新メッセージでは、ボタンの代わりにダッシュボードへのリンクが表示されます。@BotFatherで他の設定を変更する必要はありません。

## 何でも質問する

そのボットに、知りたいことを書いたり話しかけたりします。「Samに何を約束した？」などと質問できます。メッセージ、会議、人物、ToDoを検索します。

- 作業はToDoになり、すぐに開始されます。「Samに金曜日で大丈夫だと伝えて」などと頼めます。結果はTelegramに届きます。確認なしに送信されることはありません。
- 写真やファイルを質問と一緒に送るか、メッセージを転送して、どうしてほしいかを伝えられます。
- 自分のMachineの再起動中やTelegramの停止中は、復旧後に回答が届きます。
- 続けて質問するときは、そのままメッセージを送ります。直近のメッセージを1週間記憶します。最初からやり直すには/newを送信します。

質問できる内容と例については、[SlackやTelegramでThe Machineに質問する](ask-in-chat.md)をご覧ください。

同じ場所にある**接続を解除**を押すと、古いボットに戻り、Machineからトークンが削除されます。

## 削除する

- ホスティング版Machineの場合：セットアップページで**Telegramの接続を解除**を押します。Machineからボットとトークンが削除されます。
- 自分のコンピューターの場合：`assistant telegram off`を実行します。ボットの情報も削除するには、`--remove-bot`を追加します。

## Telegramでボットを削除する

@BotFatherにメッセージを送り、/deletebotを送信して、削除するボットを選びます。
