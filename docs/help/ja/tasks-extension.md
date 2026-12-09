---
title: The Machine: Tasks
area: connections
summary: Todoist、Microsoft To Do、Google Tasksのウェブ版で、タスクにThe Machineを連携するブラウザー拡張機能です。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## できること

Todoist、Microsoft To Do、Google Tasksのウェブ版で、タスクに小さなボタンを追加します。

- 自分のMachineでToDoになっているタスクには、**The Machine**が表示されます。押すと、そのToDoが下書きや見つかった内容、**実行**とともに開きます。
- まだToDoになっていない自分のタスクには、**The Machineに渡す**が表示されます。MachineがタスクをToDoとして取り込み、期限が来るタスクと同じように準備します。

自動で送信や実行が行われることはありません。Machineで各ステップを確認して進めます。

開いているタスクにも、右下にボタンが表示されます。Microsoft To Doでは、このボタンだけが表示されます。

連携したタスクアプリで使えます：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)、[Google Tasks](google-tasks.md)。Machineにまだ取り込まれていないタスクにはボタンが表示されません。タスクを追加してから数分後に、もう一度確認してください。

## 読み取る情報

各ページにあるタスクのIDと、開いているタスクのアドレスだけを読み取ります。タスクのタイトルやメモなど、ページ上のほかの情報は読み取りません。IDはMachineにのみ送信し、どのMachineに接続しているかだけを保存します。

[ブラウザーの履歴](browser.md)とは別の拡張機能で、履歴へのアクセスも求めません。

## 接続する

1. Chrome ウェブストアから[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)を追加します。Edge、Brave、Arcでも、ここからインストールできます。設定ページが開きます。
2. 同じブラウザーでMachineにログインします。
3. Machineのアドレスを入力して、**接続**を押します。

自分のコンピューター上のMachineには、`https`アドレスが必要です。接続時に、このアドレスへのアクセス許可を求められます。

停止するには、拡張機能の設定ページで**接続を解除**を押すか、拡張機能を削除します。

ストアに公開される前に、zipファイルから手動で読み込んでいましたか？そのコピーを削除して、ストアから追加してください。自動で更新されるのはストア版だけです。
