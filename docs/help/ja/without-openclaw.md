---
title: 自分のコンピューターでOpenClawを使わないようにする
area: getting-started
summary: OpenClawでインストールしたMachineに、すでに使っているモデルとキーで自動で作業させます。
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
OpenClawを使って自分のコンピューターにインストールしたMachine向けです。設定をやり直さなくても、すべての作業を自動で行えます。OpenClawはそのまま使えます。独自のAI、キー、ツール、チャット、ファイルに変更はありません。そこでThe Machineのプラグインだけを無効にし、保存済みチャットからキーを引き続き除外する小さなプラグインを追加します。必要ない場合は、手順3で `--without-key-guard` を追加してください。

## OpenClawを使っていて、The MachineをOpenClawなしで動かしたい場合

1. ターミナルで `assistant openclaw unused` を実行します。まだ何も変更されません。引き継がれるもの、引き継がれないもの、できることが減るものが一覧に表示されます。
2. ログインを求められたら、`assistant openclaw sign-ins` を実行してリンクを開きます。**ChatGPTのプラン**では、The Machine自体にログインし、**自動で行う作業にも**をオンにする必要があります。**Claudeのプラン**は、そのコンピューター上のClaude Codeからログインします。
3. 一覧の内容で問題なければ、`assistant openclaw unused --yes` を実行します。Machineでは、各キーとアドレスについて、最初に短い質問が表示されます。回答がない場合はOpenClawを使い続け、その理由を表示します。

メインのモデルが失敗したときだけ使うモデルで、ここでログインしていないものは引き継がれません。該当するモデルは一覧に表示されます。

以後は **設定** の **モデル** でAIを選びます。OpenClawで変更した設定は、The Machineには反映されなくなります。

OpenClawのフォルダー `~/.openclaw` は残しておいてください。アシスタントのメモとスキル、ツールのルール、ツールサーバーはそのまま残ります。OpenClaw本体は停止する場合があります。フォルダーが見つからない場合は、ダッシュボードに不足しているものが表示されます。

元に戻すには、OpenClawを起動してから `assistant openclaw back` を実行します。これで、そこでThe Machineのプラグインが再び有効になります。Machineがその方法で起動しない場合は、これまでどおりOpenClawなしで動作します。起動する場合は、OpenClawの設定を再び使い、The Machine側に後から追加したキーも含め、キーのコピーを削除します。
