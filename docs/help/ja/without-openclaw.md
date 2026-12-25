---
title: 自分のコンピューターでOpenClawを使うのをやめる
area: getting-started
summary: OpenClawをインストールしたMachineに、すでに使っているモデルとキーで自動的に作業させます。
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
自分のコンピューターにOpenClawでインストールしたMachine向けです。Machineはすべての作業を自動で行えるため、設定をやり直す必要はありません。OpenClawはそのまま使えます。独自のAI、キー、ツール、チャット、ファイルに変更はありません。無効になるのは、そのコンピューターでのThe Machineのプラグインだけです。

## OpenClawを使っていて、The Machineに単独で作業させたい場合

1. ターミナルで`assistant openclaw unused`を実行します。まだ何も変更されません。引き継がれるもの、引き継がれないもの、機能が制限されるものが表示されます。
2. ログインを求められたら、`assistant openclaw sign-ins`を実行してリンクを開きます。**ChatGPTのプラン**を使う場合は、The Machine自体にログインし、**自動で行う作業にも**をオンにする必要があります。**Claudeのプラン**は、そのコンピューターでClaude Codeを通じて利用します。
3. 表示された内容で問題なければ、`assistant openclaw unused --yes`を実行します。Machineは各キーとアドレスについて、短い質問を1つずつ確認します。応答がないものがあれば、OpenClawを使い続け、その理由を知らせます。

メインのモデルに問題があったときだけ使われるモデルが、ここでログインされていない場合、そのモデルは引き継がれません。該当するモデルは一覧に表示されます。

以降は、**設定**の**モデル**でAIを選びます。OpenClawで変更した設定は、The Machineには適用されなくなります。

OpenClawのフォルダー`~/.openclaw`は残してください。アシスタントのメモやスキル、ツールのルール、ツールサーバーはそのまま残ります。OpenClawのプログラム自体は停止する場合があります。フォルダーがない場合は、ダッシュボードに不足しているものが表示されます。

元に戻すには、OpenClawを起動してから`assistant openclaw back`を実行します。そのコンピューターでThe Machineのプラグインが再び有効になります。その方法でMachineが起動しない場合は、以前と同じようにOpenClawを使わずに動作します。それ以外の場合は、OpenClawの設定が再び使われ、The Machine側に保存したキーのコピーが削除されます。これには、その後The Machineで追加したキーも含まれます。
