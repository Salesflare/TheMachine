---
title: The Machine: Tasks
area: connections
summary: ウェブ上のTodoist、Microsoft To Do、Google Tasksで、タスクにThe Machineを追加するブラウザー拡張機能です。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## できること

ウェブ上のTodoist、Microsoft To Do、Google Tasksで、タスクに小さなボタンが追加されます。

- MachineのToDoになっているタスクには、**The Machine**が表示されます。押すと、そのToDoが下書きや見つかった内容、**実行**とともに開きます。
- まだToDoになっていない自分のタスクには、**Machineに渡す**が表示されます。MachineがそのタスクをToDoとして取り込み、期限が来るタスクのように準備します。

送信や実行が自動で行われることはありません。Machineで各ステップを引き続き承認できます。

開いているタスクにも、右下にボタンが表示されます。Microsoft To Doでは、このボタンだけが表示されます。

接続済みのタスクアプリで動作します。[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)、Google Tasksに対応しています。Machineにまだ取り込まれていないタスクにはボタンが表示されません。追加してから数分後にもう一度お試しください。

## 読み取る情報

読み取るのは、これらのページにあるタスクのIDと、開いているタスクのアドレスだけです。タスクのタイトルやメモ、ページ上のその他の情報は読み取りません。IDはMachineにのみ送信し、接続先のMachineの情報だけを保存します。

[ブラウザーの履歴](browser.md)とは別の拡張機能で、閲覧履歴へのアクセスは求めません。

## 接続する

1. Chrome ウェブストアから[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)を追加します。Edge、Brave、Arcからも追加できます。追加すると設定ページが開きます。
2. 同じブラウザーでMachineにログインします。
3. Machineのアドレスを入力して、**接続**を押します。

自分のコンピューター上のMachineには、`https`アドレスが必要です。接続時に、拡張機能からそのアドレスへのアクセス許可を求められます。

接続をやめるには、拡張機能の設定ページで**接続を解除**を押すか、拡張機能を削除します。

ストアに登録される前に、zipファイルから手動で読み込んでいましたか？そのコピーを削除して、ストア版を追加してください。ストア版だけが自動で更新されます。
