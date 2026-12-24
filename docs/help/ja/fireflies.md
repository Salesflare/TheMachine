---
title: Fireflies
area: connections
summary: Firefliesが録音した会議の要約と文字起こしを読み込みます。読み取り専用です。
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## 読み込む内容

自分が参加した会議についてFirefliesが作成した要約と文字起こしです。接続時には過去7日分を読み込み、その後は新しいものが届くたびに読み込みます。Firefliesが要約中の会議は、完了してから読み込みます。

それぞれ、カレンダーで対応する会議に追加されます。Firefliesが会議名を付けている場合はその会議、そうでなければ同じZoomまたはGoogle Meetのリンクがある会議、どちらもなければ同じ時刻の会議に追加されます。Firefliesの概要、アクションアイテム、キーワードは「メモ」に、話者付きの文字起こしは「文字起こし」に追加され、**Firefliesから**と表示されます。自分で追加した内容はそのまま残ります。

会議の後、Machineは「資料を送ります」のような約束、決定事項、未完了のことを探して読み取り、明確な次のステップだけをToDoにします。会議に参加した人は、メールアドレスを使って[Graph](graph.md)にリンクされます。

## できること

Fireflies内では何もできません。読み取り専用のため、会議の変更、共有、削除は行いません。

## 必要な情報

FirefliesのAPIキーが必要です。Firefliesで閲覧できる会議を読み込みますが、取り込まれるのは参加した会議だけです。Firefliesの無料プランでは1日に500回までAPIリクエストを利用できます。Machineは15分ごとに確認し、各会議を一度だけ読み込むため、十分な回数です。

## 接続する

1. Firefliesで**Integrations**、**Fireflies API**の順に開き、APIキーをコピーします。
2. ダッシュボードで**接続**、**会議**、Firefliesの順に開きます。または、ホスティング版Machineのセットアップページ（app.themachine.computer/setup）で**その他のソース**、Firefliesの順に開きます。自分のコンピューターでは、`assistant connect fireflies`でもAPIキーを求められます。
3. キーを貼り付けて、**仕事**または**個人**を選び、**接続**を押します。

キーはすぐに確認され、接続名にはFirefliesのメールアドレスが使われます。後でFirefliesがキーを受け付けなくなった場合は、**接続**にあるFirefliesから新しいキーを求められます。Firefliesがしばらく混雑中またはオフラインの場合は、自動的に再試行します。

## 接続を解除する

- ダッシュボードで**接続**を開き、Fireflies、**詳細**、**接続を解除**の順に選びます。すでに取り込まれた内容はそのまま残ります。
- ホスティング版Machineでは、セットアップページでFirefliesの横にある**削除**を押して解除することもできます。
