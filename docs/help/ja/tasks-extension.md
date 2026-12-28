---
title: The Machine: Tasks
area: connections
summary: Todoist、Microsoft To Do、Google Tasksのウェブ版で、タスクにMachineを表示するブラウザー拡張機能です。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## できること

Todoist、Microsoft To Do、Google Tasksのウェブ版では、タスクの行の日付の横と、タスクを開いたときの詳細にMachineのステータスが表示されます。

- **下書きの準備完了**、**回答が必要です**、**相手の対応待ち**などのステータスです。選択すると、リストを離れずに下書き、結果、質問を確認できます。
- まだToDoになっていない自分のタスクには、**The Machineに引き渡す**が表示されます。MachineがそのタスクをToDoとして取り込み、期限が来るタスクと同じように準備します。

下書きを最後までスクロールして読むと、**送信**が有効になります。表示されたら**実行**を使って作業を開始します。**編集**を選ぶと、自分のMachineでToDoが開きます。そこで質問に回答したり、下書きを変更したり、より広い画面が必要なステップを確認したりできます。

**スヌーズ**を使うと、再表示するタイミングを選べます。**不要**を選ぶと却下できます。どちらも**元に戻す**ことができます。ポップオーバーを閉じるには、Escapeキーを押すか、外側をクリックします。

接続中は、タスクのメモにある**Open in The Machine**の行がステータスに置き換わります。拡張機能がなくても、リンクからToDoを開けます。同期時に古いコピーは削除されます。自分のメモはそのまま残ります。

接続したタスクアプリで使えます：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)、[Google Tasks](google-tasks.md)。Machineがまだ取り込んでいないタスクにはボタンが表示されません。タスクを追加してから数分後にもう一度お試しください。

## 読み取る情報

拡張機能がMachineに送信するのはタスクIDだけです。ページに表示されているメモからリンクと古いマーカーを検出し、ローカルで非表示にします。各サイトのメモやタスク名は送信せず、Machineとの接続情報だけを保持します。

[ブラウザー履歴](browser.md)とは別の拡張機能で、閲覧履歴へのアクセスを求めることはありません。

## 接続する

1. Chromeウェブストアから[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)を追加します。Edge、Brave、Arcからもインストールできます。設定ページが開きます。
2. 同じブラウザーで自分のMachineにログインします。
3. 自分のMachineのアドレスを入力し、**接続**を押します。

自分のコンピューター上のMachineには、`https`形式のアドレスが必要です。接続時に、拡張機能がそのアドレスへのアクセスを求めます。

接続を停止するには、拡張機能の設定ページで**接続を解除**を押すか、拡張機能を削除します。

ストア公開前にZIPから手動で読み込んでいましたか？そのコピーを削除し、ストア版を追加してください。自動更新されるのはストア版だけです。
