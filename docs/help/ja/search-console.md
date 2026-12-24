---
title: Google Search Console
area: connections
summary: Google Search Consoleで、Google検索でのサイトの状況を確認できます。読み取り専用です。
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## 読み取るデータ

フォローしている各サイトの、日ごとのクリック数、表示回数、クリック率、平均掲載順位です。接続時には過去30日分を読み込み、その後は毎日新しいデータを取得します。Googleでデータが確定するまで2、3日かかるため、最新の数値は数日前のものです。

毎日、過去28日間の概要も更新します。直前の28日間との比較、検索キーワードとページの上位項目、クリック数が大きく増減した項目を確認できます。Googleでは検索数の少ないキーワードが除外されるため、検索キーワードの合計は全体の数より少なくなります。

チャットで数値について質問するか、検索で確認できます。ToDoが作成されることはありません。

## できること

Search Consoleでできることはありません。読み取り専用で、サイト、サイトマップ、ユーザーが変更されることはありません。

## 求められる権限

選択したGoogleアカウントでSearch Consoleのデータを閲覧する権限です。これは専用のログインです。そのアカウントでここですでに使っているメールやカレンダーなどには影響しません。

自分のパソコン上のMachineでは、GmailまたはGoogle Calendarを自分のGoogleアプリで接続すると利用できます。ホスティング版Machineでは、まだ利用できません。

## 接続する

1. ダッシュボードで、**接続**、**分析**、Google Search Consoleの順に選択します。自分のパソコンでは、`assistant connect search_console`でも同じ操作ができます。
2. **仕事**のままにするか、**個人**を選んで、**接続**を押します。
3. Search Consoleにログインするときに使うGoogleアカウントを選び、Googleのページでアクセスを許可します。
4. サイトを選びます。Search Consoleにドメイン全体が登録されている場合、そのドメインに含まれる個別のアドレスは一覧に表示されません。

Google CloudプロジェクトでSearch Console APIが無効になっていると表示された場合は、そこで**Google Cloudを開く**を押します。Googleアプリを作成したアカウントでログインし、**有効にする**を押して1分ほど待ってから、**再試行**を押します。後でGoogleのログインが期限切れになると、**接続**内のSearch Consoleから再ログインを求められます。

別のサイトをフォローするには、**接続**でSearch Consoleを開き、**詳細**から**再接続**を押します。

## 接続を解除する

ダッシュボードで、**接続**からSearch Consoleを開き、**詳細**、**接続を解除**の順に選択します。ログイン情報がMachineから削除されます。すでに取り込まれたデータは残ります。
