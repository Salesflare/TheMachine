---
title: Fireflies
area: connections
summary: Firefliesが録音した会議の要約と文字起こしを読み込みます。読み取り専用です。
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## 読み込む内容

接続時には、参加した会議のうち過去7日分の要約と文字起こしを読み込み、その後は新しいものが届くたびに取り込みます。Firefliesがまだ要約を作成中の会議は、完了してから取り込まれます。

取り込んだ内容は、カレンダー内の該当する会議に追加されます。Firefliesが会議名を付けている場合はその会議に、付けていない場合はZoomまたはGoogle Meetのリンクが同じ会議に、どちらも一致しない場合は同じ時刻の会議に追加されます。Firefliesの概要、アクションアイテム、キーワードは「メモ」に、話者情報付きの文字起こしは「文字起こし」に追加され、**Firefliesから**と表示されます。自分で追加した内容はそのまま残ります。

会議後、The Machineは「資料を送ります」のように、約束したこと、決定したこと、まだ対応が必要なことを読み取ります。明確な次のステップだけをToDoにします。会議の参加者は、メールアドレスを使って[Graph](graph.md)の人物と紐づけられます。

## できること

Fireflies上では何もしません。読み取り専用で、会議の変更、共有、削除は行いません。

## 必要な情報

Fireflies APIキーが必要です。Firefliesで閲覧できる会議を読み込みますが、取り込まれるのは参加した会議だけです。Firefliesの無料プランでは1日あたり500回までAPIリクエストを使えます。The Machineは15分ごとに確認し、各会議を一度だけ読み込むため、この上限で十分です。

## 接続する

1. Firefliesで、**連携**、**Fireflies API**の順に開きます。APIキーをコピーします。
2. ダッシュボードで、**接続**、**会議**、Firefliesの順に開きます。または、ホスティング版Machineのセットアップページ（app.themachine.computer/setup）で、**その他のソース**、Firefliesの順に開きます。自分のコンピューターでは、`assistant connect fireflies`でもAPIキーを求められます。
3. キーを貼り付けて、**仕事**または**個人**を選び、「**接続**」を押します。

キーはすぐに確認され、接続名にはFirefliesのアドレスが使われます。後でFirefliesがキーを受け付けなくなった場合は、**接続**にあるFirefliesから新しいキーを求められます。Firefliesが一時的に混み合っている場合やオフラインの場合は、自動的に再試行します。

## 接続を解除する

- ダッシュボードで、**接続**からFirefliesを開き、**詳細**を選んでから「**接続を解除**」します。すでに取り込まれた内容はそのまま残ります。
- ホスティング版Machineでは、セットアップページでFirefliesの横にある「**削除**」を押して解除することもできます。
