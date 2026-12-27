---
title: Telegram
area: connections
summary: Telegramで自分のボットからToDoを受け取れます。ダッシュボードと同じボタンを使ったり、ボットにThe Machineへの質問を送ったりできます。設定は任意です。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## できること

[勤務時間](work-hours.md)内に、自分のボットからTelegramでToDoを受け取れます。各ToDoにはダッシュボードと同じボタンが付いています。**実行**、**スヌーズ**、**修正を依頼**、**完了**、**不要**のほか、作成済みのメッセージを送る**送信**があります。TelegramのチャットをThe Machineに読ませたい場合は、[Telegramのチャット](telegram-chats.md)をご覧ください。

設定は任意です。スマートフォンアプリでも同じToDoが通知として届きます。

## 送信できる内容

自分のボットから自分宛てに送るメッセージだけです。他の人宛てのメッセージを送るには、引き続きToDoで承認が必要です。

## 接続する

ホスティング版Machineの場合：

1. Telegramで@BotFatherにメッセージを送り、/newbotを送信します。表示されたトークンをコピーします。
2. セットアップページの**いつでも追加**からTelegramを開き、トークンを貼り付けて**自分のボットを追加**を押します。

いつでも追加できます。

自分のコンピューターでは、インストーラーでトークンを入力するか、TelegramユーザーIDを指定して`assistant telegram on`を実行します。

## ToDo専用のボットを作る

Telegramを接続すると、The Machine専用のボットを設定できます。ボタンが常に使えるほか、音声メッセージで**修正を依頼**に返信することもできます。

1. Telegramで@BotFatherにメッセージを送り、/newbotを送信します。表示されたトークンをコピーします。
2.「設定」の「**通知**」を開き、Telegramの横にある「**設定する**」を押します。トークンを貼り付けて「**接続**」を押します。
3.「**Telegramを開く**」を押し、新しいボットで「Start」を押します。この操作ができるのは本人だけです。ボットは他の人には返信しません。

以後、新しいToDo、リマインダー、質問はこのボットに届きます。古いボットの最新メッセージでは、ボタンの代わりにダッシュボードへのリンクが表示されます。@BotFatherで他の設定を変更する必要はありません。

## 何でも質問する

このボットに、知りたいことを文章または音声で送ります。「Samに何を約束した？」のように質問できます。メッセージ、ミーティング、人物、ToDoを検索します。

- 仕事の依頼はToDoになり、すぐに始まります。「Samに金曜日で大丈夫だと伝えて」のように頼むと、結果がTelegramに届きます。承認なしに送信されることはありません。
- 写真やファイルを質問と一緒に送るか、メッセージを転送して、それをどうするか伝えます。
- Machineの再起動中、またはTelegramがダウンしている場合は、復旧後に回答が届きます。
- 続けて使うには、そのままメッセージを送ります。直近のメッセージを1週間記憶します。最初からやり直すには/newを送信します。

同じ場所にある「**接続を解除**」を押すと、古いボットに戻り、Machineからトークンが削除されます。

## 削除する

- ホスティング版Machineの場合：セットアップページで「**Telegramの接続を解除**」を押します。ボットとトークンがMachineから削除されます。
- 自分のコンピューターの場合：`assistant telegram off`。ボットの情報も削除するには、`--remove-bot`を追加します。

## Telegramでボットを削除する

@BotFatherにメッセージを送り、/deletebotを送信して、削除するボットを選びます。
