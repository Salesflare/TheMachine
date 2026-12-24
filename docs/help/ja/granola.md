---
title: Granola
area: connections
summary: Granolaで行った会議のメモと文字起こしです。読み取り専用です。
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## 読み取る内容

参加した会議のGranolaのメモと文字起こしです。接続時に過去7日分を読み取り、その後は新しいものが届くたびに読み取ります。作成中のメモは、Granolaで完成してから読み取ります。

それぞれの内容は、カレンダーにある該当の会議に追加されます。Granolaが会議名を付けている場合はその会議に、付けていない場合は同じ時間の会議に追加されます。Granolaのメモは「メモ」に、文字起こしは「文字起こし」に追加され、**Granolaから**と表示されます。自分で追加した内容はそのまま残ります。

会議の後、The Machineは「資料を送ります」のような約束、決定事項、未対応のことを確認し、次に行うことが明確な場合にのみToDoを作成します。会議の参加者は、メールアドレスを使って[Graph](graph.md)に紐付けられます。

## できること

Granolaでは何もできません。読み取りのみで、メモの変更、共有、削除は一切行いません。

## 必要なもの

Granolaの個人用APIキーが必要です。GranolaのAPIキーはBusinessプランとEnterpriseプランで利用できます。このキーで、自分のメモと共有されたメモを、Granolaで表示される内容のまま読み取ります。

## 接続する

1. Granolaのデスクトップアプリで、**設定**、**コネクタ**、**APIキー**の順に開きます。「個人用メモ」へのアクセス権を付けてキーを作成し、コピーします。
2. ダッシュボードで、**接続**、**会議**、Granolaの順に開きます。または、ホスティング版 Machineのセットアップページ app.themachine.computer/setup で、**その他のソース**、Granolaの順に開きます。自分のコンピューターでは、`assistant connect granola`からもキーを求められます。
3. キーを貼り付け、**仕事**または**個人**を選んで、**接続**を押します。

キーはすぐに確認されます。後からGranolaがキーを拒否した場合は、**接続**のGranolaから新しいキーを求められます。

## 接続を解除する

- ダッシュボードで、**接続**を開き、Granola、**詳細**、**接続を解除**の順に選びます。すでに取り込まれた内容は残ります。
- ホスティング版 Machineでは、セットアップページでGranolaの横にある**削除**を押して解除することもできます。

## Granolaでキーを無効にする

Granolaのデスクトップアプリで、**設定**、**コネクタ**、**APIキー**の順に開き、キーを削除します。
