---
title: 自分のコンピューターでOpenClawを使うのをやめる
area: getting-started
summary: OpenClawでインストールしたMachineに、すでに使っているモデルとキーで自動的に作業させます。
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
OpenClawで自分のコンピューターにインストールしたMachineが対象です。設定をやり直さなくても、Machineがすべての作業を自動で行います。OpenClawはそのまま使えます。独自のAI、キー、ツール、チャット、ファイルは変わりません。そこでThe Machineのプラグインだけが無効になり、保存したチャットにキーが残らないようにする小さなプラグインが入ります。これを望まない場合は、手順3に`--without-key-guard`を追加してください。

## OpenClawを使っていて、The Machineに単独で作業させたい場合

1. ターミナルで`assistant openclaw unused`を実行します。この時点では何も変更されません。引き継がれるもの、引き継がれないもの、機能が制限されるものが表示されます。
2. ログインを求められたら、`assistant openclaw sign-ins`を実行してリンクを開きます。**ChatGPTのプラン**を使うには、The Machine自体にログインし、**自動で行う作業にも**をオンにする必要があります。**Claudeのプラン**は、そのコンピューターのClaude Codeから接続します。
3. 表示された内容で問題なければ、`assistant openclaw unused --yes`を実行します。Machineはキーとアドレスごとに、まず簡単な質問をします。回答がない場合はOpenClawを使い続け、その理由を表示します。

メインモデルに問題が起きたときだけ使われるモデルで、ここでログインしていないものは引き継がれません。該当するモデルは一覧に表示されます。

以後、AIは**設定**の**モデル**で選びます。OpenClawで変更した内容は、The Machineには適用されなくなります。

OpenClawのフォルダー`~/.openclaw`は残してください。アシスタントのメモやスキル、ツールのルール、ツールサーバーは引き続きそこにあります。OpenClawのプログラム自体は停止することがあります。フォルダーがない場合は、ダッシュボードに不足しているものが表示されます。

## OpenClawからThe Machineを使う

OpenClawとのチャットでは、The Machineのプラグインツールが使えなくなります。そこで再びThe Machineを使うには、AIとして接続してください。[AI接続](ai-connections.md)の「OpenClawから」をご覧ください。

- 再び使える機能：ToDo、The Machineが学習した内容、記憶、ルーティン、下書きの変更
- ダッシュボードでのみ使える機能：記憶の削除、ウェブページの監視、不具合の報告

## 元に戻す

元に戻すには、OpenClawを起動してから`assistant openclaw back`を実行します。これでThe Machineのプラグインが再び有効になります。その方法でMachineが起動しない場合は、以前と同じようにOpenClawを使わずに動作します。起動する場合は、再びOpenClawの設定を使い、キーのコピーを削除します。The Machineで後から追加したキーも削除されます。
