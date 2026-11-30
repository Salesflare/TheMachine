---
title: Androidの通知
area: connections
summary: OpenClawアプリを通じて、Androidスマートフォンの通知を読み取ります。読み取り専用です。
covers: connector:android
code: onboarding.py, android-notifications.mjs
site: Show a setup code, Approve, Remove
translated: daab521544125e31
---
## 読み取る内容

OpenClawアプリを通じて、Androidスマートフォンの通知を読み取ります。ワンタイムコードは読み取らず、WhatsApp、Telegram、Signal、Discordの通知も読み取りません。

## できること

スマートフォン上では何も操作しません。通知を読み取るだけです。

## 接続する

ホスティング版 Machineの場合：

1. スマートフォンのGoogle PlayからOpenClawをインストールします。
2. ダッシュボードで**接続**を開き、**その他**を選んでAndroidの通知を選択し、**設定コードを表示**を押します。
3. OpenClawアプリでGatewayを追加し、コードをスキャンします。ダッシュボードに戻り、**承認**を押します。
4. アプリに求められたら、通知へのアクセスを許可します。次に、アプリの設定で「通知イベントを転送」をオンにします。これにより、10分ごとの確認時だけでなく、通知が届くたびに転送されます。

自分のコンピューターの場合は、OpenClawアプリでスマートフォンをペアリングしてから、`assistant connect android`を実行します。

## スマートフォンが接続されていない場合

スマートフォンでOpenClawアプリを開いてから、もう一度お試しください。

新しいスマートフォンは、まずペアリングが必要です。

- ホスティング版 Machineの場合：**設定コードを表示**を押し、「接続する」の手順と同じようにOpenClawアプリでコードをスキャンします。
- 自分のコンピューターの場合：ターミナルで`openclaw qr`を実行し、OpenClawアプリでコードをスキャンします。

## 接続を解除する

- ダッシュボードで**接続**を開き、Androidを選択して、**詳細**から**接続を解除**を押します。
- ホスティング版 Machineでは、設定ページでAndroidの横にある**削除**を押す方法もあります。

## スマートフォンで接続を解除する

Androidの設定でOpenClawアプリの通知へのアクセスをオフにするか、OpenClawアプリでスマートフォンのペアリングを解除します。
