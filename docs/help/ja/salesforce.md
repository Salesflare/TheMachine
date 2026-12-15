---
title: Salesforce
area: connections
summary: Salesforceの商談、タスク、アクティビティを人物やプロジェクトに表示します。有効にすると、連絡先情報を最新の状態に保てます。
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## 読み取る内容

新しい商談、ステージや金額が変わった商談。未完了のタスク、通話、メモ付きで完了として記録されたその他のタスク、説明付きのミーティング。接続時は過去7日分を読み取り、その後は15分ごとに新しい情報を読み取ります。

各商談はGraphのプロジェクトになり、商談に登録された連絡先は、その人のページにアカウントのSalesforce連絡先として表示されます。

## 変更できる内容

**連絡先情報を更新**を有効にするまでは、何も変更しません。Salesforceのログイン情報はMachineに保存されます。

## 接続する

ホスティング版 Machineの場合：

1. app.themachine.computer/setupでセットアップページを開き、**その他のソース**に移動します。
2. Salesforceを開き、**Salesforceに接続**を押します。
3. Salesforceにログインし、The Machine（Salesflare製）を許可します。

または、ダッシュボードで**接続**、**顧客**の順に開き、Salesforceを選んで**Salesforceでログイン**を押します。自分のコンピューターで使う場合は、先にアカウントとペアリングしてください。

SalesforceユーザーにはAPIアクセス権が必要です。ほとんどのエディションに含まれています。

## 連絡先情報を更新する

MachineがSalesforce連絡先の新しい情報を把握すると、その連絡先の役職、電話番号、LinkedInリンクを更新できます。LinkedInリンクの更新には、組織の連絡先にLinkedInフィールドが必要です。

1. **接続**でSalesforceを開き、カードの**連絡先情報を更新**を選んで、**変更内容を確認**を押します。
2. 内容を確認してから、**オンにする**または**今はしない**を押します。

更新の条件：

- 本人のLinkedInやSlackプロフィール、自分のページに設定した情報など、本人が自分の言葉で示した情報だけを使います。推測はしません。
- Salesforceで連絡先が最後に変更された日時より新しい情報だけを使います。Salesforceで編集した内容が優先されます。
- 変更が必要なフィールドだけを更新し、空欄にはしません。メールアドレスとアカウントは変更しません。
- 変更内容は、日付付きでその人のページに記録されます。

停止するには**オフにする**を押します。Fleetで共有している接続は読み取り専用です。

## 接続を解除する

- ダッシュボードで**接続**を開き、Salesforce、**詳細**、**接続を解除**の順に選びます。すでに取り込まれた情報は残ります。
- ホスティング版 Machineでは、**接続を解除 ↗**を押すとセットアップページが開きます。そこでSalesforceの横にある**削除**を押します。

## Salesforceでアクセス権を取り消す

Salesforceで個人設定を開き、Connected Apps OAuth Usageからアクセス権を取り消します。管理者に依頼することもできます。取り消すと、The Machineは情報を読み取ったり変更したりできなくなります。
