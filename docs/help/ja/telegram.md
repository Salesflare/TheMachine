---
title: Telegram
area: connections
summary: 自分専用のボットを使って、ダッシュボードと同じボタン付きのToDoをTelegramで受け取れます。TelegramからThe Machineに質問することもできます。任意で設定できます。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## できること

[勤務時間](work-hours.md)中に、自分専用のボットからTelegramでToDoを受け取れます。それぞれにダッシュボードと同じボタンが付きます。**実行**、**スヌーズ**、**修正を依頼**、**完了にする**、**不要**、用意したメッセージを送る**送信**です。代わりにTelegramのチャットをThe Machineに読み込ませる方法は、[Telegramのチャット](telegram-chats.md)をご覧ください。

設定は任意です。スマートフォンアプリでも、同じToDoを通知で受け取れます。

## 送信できる内容

自分専用のボットから自分宛てに送るメッセージのみです。ほかの人宛てのメッセージを送るには、引き続きToDo上で承認が必要です。

## 接続する

ホスティング版Machineの場合：

1. Telegramで@BotFatherにメッセージを送り、/newbotを送信します。発行されたトークンをコピーします。
2. 設定ページの**いつでも追加できます**からTelegramを開き、トークンを貼り付けて**ボットを追加**を押します。

いつでも追加できます。

自分のコンピューターでは、インストーラーでトークンを入力するか、TelegramのユーザーIDを使って`assistant telegram on`を実行します。

## ToDo専用のボットを用意する

Telegramを接続すると、The Machine専用のボットを設定できます。このボットではボタンが常に機能し、音声メッセージで**修正を依頼**することもできます。

1. Telegramで@BotFatherにメッセージを送り、/newbotを送信します。発行されたトークンをコピーします。
2. 設定で**通知**を開き、Telegramの横にある**設定する**を押して、トークンを貼り付けて**接続**を押します。
3. **Telegramを開く**を押し、新しいボットで「Start」を押します。操作できるのは自分だけです。ボットはほかの人には応答しません。

以降、新しいToDo、リマインダー、質問はこのボットに届きます。古いボットの最新メッセージでは、ボタンの代わりにダッシュボードへのリンクが表示されます。@BotFatherでほかに変更する必要はありません。

## 何でも質問する

このボットに、知りたいことを書いたり話しかけたりします。「Samに何を約束した？」と尋ねると、メッセージ、会議、人物、ToDoを検索します。

- 仕事の依頼はToDoになり、すぐに実行されます。「Samに金曜日で問題ないと伝えて」と送ると、結果がTelegramに返ってきます。確認なしにメッセージが送信されることはありません。
- 写真やファイルを扱うには、質問と一緒に送るか、メッセージを転送して、どうするかを伝えます。
- 続けて使うときは、そのままメッセージを送ってください。直近のメッセージを1週間記憶します。やり直すには/newを送信します。

同じ場所にある**接続を解除**を押すと、古いボットに戻り、Machineからトークンが削除されます。

## 削除する

- ホスティング版Machineの場合：設定ページで**Telegramの接続を解除**を押します。ボットとそのトークンがMachineから削除されます。
- 自分のコンピューターの場合：`assistant telegram off`を実行します。ボットの情報も削除するには、`--remove-bot`を追加します。

## Telegramでボットを削除する

@BotFatherにメッセージを送り、/deletebotを送信して、ボットを選択します。
