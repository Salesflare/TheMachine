---
title: The Machine: Tasks
area: connections
summary: ウェブ版のTodoist、Microsoft To Do、Google TasksのタスクでThe Machineを使えるブラウザー拡張機能です。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## できること

ウェブ版のTodoist、Microsoft To Do、Google Tasksでは、タスクに小さなボタンが追加されます。

- MachineのToDoになっているタスクには**The Machine**が表示されます。押すとそのToDoが開き、下書き、見つかった内容、**実行**が表示されます。
- まだToDoになっていない自分のタスクには**Machineに渡す**が表示されます。MachineがタスクをToDoとして取り込み、期限が来るタスクと同じように準備します。

自動で送信や実行が行われることはありません。Machineで各手順を引き続き承認できます。

Microsoft To Doでは、開いているタスクにボタンが表示されます。

接続したタスクアプリで使えます。[Todoist](todoist.md)、[Microsoft To Do](ms_todo.md)、またはGoogle Tasksに対応しています。Machineにまだ取り込まれていないタスクにはボタンが表示されません。追加してから数分後にもう一度お試しください。

## 読み取る情報

読み取るのは、各ページのタスクIDと、開いているタスクのアドレスだけです。タスクのタイトルやメモ、ページ上のその他の情報は読み取りません。IDはMachineにのみ送信し、接続先のMachineだけを保存します。

[ブラウザー履歴](browser.md)とは別の拡張機能で、閲覧履歴へのアクセスを求めることはありません。

## 接続する

1. ChromeまたはEdgeにThe Machine: Tasksをインストールします。設定ページが開きます。
2. 同じブラウザーでMachineにログインします。
3. Machineのアドレスを入力し、**接続**を押します。

自分のコンピューター上のMachineには`https`アドレスが必要です。接続時に、そのアドレスへのアクセス許可を求められます。

接続を停止するには、拡張機能の設定ページで**接続を解除**を押すか、拡張機能を削除します。

## ストア公開前

[GitHub](https://github.com/Salesflare/TheMachine/releases)の最新リリースから`the-machine-tasks-extension-<version>.zip`をダウンロードして解凍します。`chrome://extensions`を開き（Edgeでは`edge://extensions`）、デベロッパーモードをオンにして、「パッケージ化されていない拡張機能を読み込む」をクリックし、解凍したフォルダーを選択します。
