---
title: The Machine: Tasks
area: connections
summary: ウェブ版のTodoist、Microsoft To Do、Google Tasksで、タスクにThe Machineを表示するブラウザー拡張機能です。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## できること

ウェブ版のTodoist、Microsoft To Do、Google Tasksでは、Machineのステータスがタスクの行の日付の横と、タスクを開いたときの詳細に表示されます。

- **下書きの準備完了**、**回答が必要です**、**相手の対応待ち**などのステータスが表示されます。選択すると、リストを離れずに下書き、結果、質問を確認できます。
- ToDoではない自分のタスクに表示される**The Machineに引き渡す**を選択すると、MachineがそのタスクをToDoとして取り込み、期限が来るタスクと同じように準備します。

下書きを最後までスクロールするなどして確認すると、**送信**が有効になります。表示されたら**実行**を選択して作業を始めます。**編集**を選択すると、Machine上でToDoが開きます。そこで質問に回答したり、下書きを変更したり、広い画面で確認が必要なステップを確認したりできます。

**スヌーズ**を使うと、再表示するタイミングを選べます。**不要**を選択すると非表示になり、**元に戻す**で取り消せます。Escapeキーを押すか、ポップオーバーの外側をクリックすると閉じます。

接続中は、タスクのメモにある**The Machineで開く**という行がステータスに置き換わります。拡張機能がなくても、リンクからToDoを開けます。同期時に古いコピーは削除されます。自分のメモは残ります。

接続したタスクアプリで使えます：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)、[Google Tasks](google-tasks.md)。Machineがまだ取り込んでいないタスクにはボタンが表示されません。タスクを追加してから数分後に、もう一度お試しください。

## 読み取る情報

拡張機能がMachineに送信するのはタスクIDだけです。ページ上に表示されたメモからリンクと古いマーカーを識別し、ローカルで非表示にします。これらのサイトからメモやタスク名を送信することはなく、Machineとの接続情報だけを保持します。

[ブラウザーの履歴](browser.md)とは別の拡張機能で、閲覧履歴へのアクセスは求めません。

## 接続する

1. Chrome ウェブストアから[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)を追加します。Edge、Brave、Arcからも同ストア経由でインストールできます。設定ページが開きます。
2. 同じブラウザーでMachineにログインします。
3. Machineのアドレスを入力し、**接続**を押します。

自分のコンピューター上のMachineには、`https`のアドレスが必要です。接続時に、拡張機能からそのアドレスへのアクセス許可を求められます。

接続を停止するには、拡張機能の設定ページで**接続を解除**を押すか、拡張機能を削除します。

ストアに公開される前に、zipファイルから手動で読み込んだ場合は、そのコピーを削除してストア版を追加してください。自動更新されるのはストア版のみです。
