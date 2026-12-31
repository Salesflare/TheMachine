---
title: Telegram
area: connections
summary: TelegramでToDoを受け取り、ダッシュボードと同じボタンを使えます。TelegramからThe Machineに何でも質問できます。設定は任意です。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: e6b5df690aa470d9
---
## できること

[勤務時間](work-hours.md)内にTelegramでToDoを受け取れます。各ToDoにはダッシュボードと同じボタンが付いています。**実行**、**スヌーズ**、**修正を依頼**、**完了**、**不要**、準備済みメッセージの**送信**です。代わりにTelegramのチャットをThe Machineに読ませるには、[Telegramのチャット](telegram-chats.md)をご覧ください。

設定は任意です。スマートフォンアプリでも、同じToDoを通知で受け取れます。

## 送信できる内容

自分宛てのメッセージのみです。他の人宛てのメッセージは、引き続きToDoでの承認が必要です。

## 接続する

方法は2つあります。The Machineのボットを使う方法と、自分のボットを使う方法です。The Machineのボットは順次利用できるようになります。設定の**通知**に**接続**ボタンが表示されていれば、利用できます。

1. **接続**を押します。The Machineのボットを開くと、Telegramに移動します。
2. 10分以内に、Telegramで**始める**を押します。
3. 設定で名前を確認します。自分の名前でない場合は、**元に戻す**を押します。

TelegramアカウントはMachine1台につき1つです。別のMachineに接続すると、以前のMachineからはメッセージが届かなくなります。

The Machineのボットは、メッセージを当社のサーバー経由で転送します。送信したメッセージは自分のMachine用に暗号化され、自分のMachineに届くと削除されます。削除までの時間は最長24時間です。Machineから送信したメッセージは転送され、保存されません。Machineがオフの場合、ボットがメッセージは保留中だと知らせます。自分のボットを使うと、メッセージはMachineからTelegramに直接送られます。Telegramは、どのボットとの間でやり取りしたメッセージも読むことができます。

## 代わりに自分のボットを使う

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

OpenClawのボットでTelegramを使えるようにすると、The Machine専用のボットを設定できます。専用ボットではボタンが常に機能し、音声メッセージで**修正を依頼**に返答することもできます。

1. Telegramで@BotFatherにメッセージを送り、/newbotを送信します。表示されたトークンをコピーします。
2. 設定の**通知**で、Telegramの横にある**設定する**または**自分のボットを使う**を押します。トークンを貼り付けて、**接続**を押します。
3. **Telegramを開く**を押し、新しいボットで「始める」を押します。この操作は自分だけができます。ボットは自分以外には応答しません。

以降、新しいToDo、リマインダー、質問はそのボットに届きます。古いボットの最新メッセージでは、ボタンの代わりにダッシュボードへのリンクが表示されます。@BotFatherで他の設定を変更する必要はありません。

## 何でも質問する

The Machineのボットでも自分のボットでも、知りたいことを入力するか話しかけます。「Samに何を約束した？」のように質問できます。メッセージ、会議、人物、ToDoを確認します。

- 作業はToDoになり、すぐに開始されます。「Samに金曜日で大丈夫だと伝えて」などと頼めます。結果はTelegramに届きます。確認なしに送信されることはありません。
- 写真やファイルを質問と一緒に送るか、メッセージを転送して、どうしてほしいかを伝えられます。
- Machineの再起動中、またはTelegramが停止中の場合、復旧後に回答が届きます。回答が途中で途切れた場合は、Machineから届いていない可能性があることを知らせます。
- 続けるには、そのまま入力してください。直近のメッセージは1週間記憶されます。[チャット](main-chat.md)がオンの場合は、アプリ内にチャットを残している間記憶されます。最初からやり直すには、/newを送信してください。

質問できる内容と例については、[SlackやTelegramでThe Machineに質問する](ask-in-chat.md)をご覧ください。

同じ場所にある**接続を解除**を押すと、古いボットに戻り、Machineからトークンが削除されます。

## 削除する

- The Machineのボット：設定の**通知**でTelegramの横にある**接続を解除**を押すか、ボットに/disconnectを送信します。
- ホスティング版Machineの場合：セットアップページで**Telegramの接続を解除**を押します。Machineからボットとトークンが削除されます。
- 自分のコンピューターの場合：`assistant telegram off`を実行します。ボットの情報も削除するには、`--remove-bot`を追加します。

## Telegramで自分のボットを削除する

@BotFatherにメッセージを送り、/deletebotを送信して、削除するボットを選びます。
