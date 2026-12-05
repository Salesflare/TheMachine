---
title: The Machine: Tasks
area: connections
summary: ウェブ版のTodoist、Microsoft To Do、Google Tasksで、タスクにThe Machineを追加するブラウザー拡張機能です。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## できること

ウェブ版のTodoist、Microsoft To Do、Google Tasksで、タスクに小さなボタンが追加されます。

- **The Machine**：Machine上でToDoになっているタスクに表示されます。押すとそのToDoが開き、下書き、見つかった内容、**実行**を確認できます。
- **Machineに渡す**：まだToDoになっていない自分のタスクに表示されます。MachineがタスクをToDoとして取り込み、期限のあるタスクと同じように準備します。

送信や操作が自動で行われることはありません。Machineで各ステップを確認してから進められます。

開いているタスクにも、右下にボタンが表示されます。Microsoft To Doでは、このボタンだけが表示されます。

接続したタスクアプリで使えます：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)、Google Tasks。自分のMachineにまだ取り込まれていないタスクにはボタンが表示されません。タスクを追加してから数分後に、もう一度お試しください。

## 読み取る情報

読み取るのは、これらのページにあるタスクのIDと、開いているタスクのアドレスだけです。タスクのタイトルやメモ、ページ上のその他の情報は読み取りません。IDは自分のMachineにのみ送信され、接続先のMachineの情報だけが保存されます。

この拡張機能は[ブラウザー履歴](browser.md)とは別のもので、閲覧履歴へのアクセスを求めることはありません。

## 接続する

1. ChromeまたはEdgeにThe Machine: Tasksをインストールします。設定ページが開きます。
2. 同じブラウザーで自分のMachineにログインします。
3. Machineのアドレスを入力して、**接続**を押します。

自分のコンピューター上のMachineには、`https`のアドレスが必要です。接続時に、拡張機能からそのアドレスへのアクセス許可を求められます。

接続を停止するには、拡張機能の設定ページで**接続を解除**を押すか、拡張機能を削除します。

## ストア公開前

[GitHub](https://github.com/Salesflare/TheMachine/releases)の最新リリースから`the-machine-tasks-extension-<version>.zip`をダウンロードして、解凍します。`chrome://extensions`を開き（Edgeでは`edge://extensions`）、デベロッパーモードをオンにして、「パッケージ化されていない拡張機能を読み込む」をクリックし、解凍したフォルダーを選択します。
