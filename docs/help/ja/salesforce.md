---
title: Salesforce
area: connections
summary: Salesforceの商談、タスク、アクティビティを人物やプロジェクトに表示します。設定をオンにすると、連絡先情報をSalesforceで最新の状態に保てます。
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## 読み取る情報

新しい商談、ステージや金額が変わった商談。未完了のタスクや通話、メモ付きで完了として記録されたその他のタスク、説明付きのミーティングです。接続時には過去7日分を読み取り、その後は15分ごとに新しい情報を読み取ります。

商談はそれぞれGraphのプロジェクトになり、商談に関連付けられた連絡先は、そのSalesforceアカウントに登録された連絡先として人物ページに表示されます。

## 変更できる情報

**連絡先情報を更新**をオンにするまでは、何も変更しません。Salesforceへのログイン情報はMachine内に保存されます。

## 接続する

ホスティング版Machineの場合：

1. app.themachine.computer/setupでセットアップページを開き、**その他のソース**に進みます。
2. Salesforceを開き、**Salesforceに接続**を押します。
3. Salesforceにログインし、The Machine（Salesflare製）へのアクセスを許可します。

または、ダッシュボードで**接続**、**顧客**の順に開き、Salesforceを選んで**Salesforceでログイン**を押します。自分のコンピューターで使う場合は、先にアカウントとペアリングしてください。

SalesforceのユーザーにはAPIアクセス権が必要です。ほとんどのエディションに含まれています。

## 連絡先情報を更新する

MachineがSalesforceの連絡先について、より新しい情報を把握している場合、その連絡先の役職、電話番号、LinkedInのリンクをSalesforce上で更新できます。LinkedInのリンクを更新するには、組織の連絡先にLinkedInフィールドが必要です。

1. **接続**でSalesforceを開き、カードの**連絡先情報を更新**を選んで、**変更内容を確認**を押します。
2. 一覧を確認し、**オンにする**または**今はしない**を押します。

更新の条件は次のとおりです。

- 人物本人の言葉による情報のみが対象です。LinkedInやSlackのプロフィールにある情報や、人物ページに設定した情報などが対象で、推測は使いません。
- Salesforceで最後に変更された日時より新しい情報のみが対象です。Salesforce上で編集した内容が優先されます。
- 値が異なるフィールドのみが対象で、空欄には更新しません。メールアドレスとアカウントは変更しません。
- 変更内容はそれぞれ、日付入りの行として人物ページに記録されます。

停止するには**オフにする**を押します。Fleetで共有されている接続では、読み取りのみ行います。

## 接続を解除する

- ダッシュボードで**接続**を開き、Salesforceの**詳細**から**接続を解除**を選びます。すでに取り込まれた情報は残ります。
- ホスティング版Machineでは、**接続を解除 ↗**を押すとセットアップページが開きます。Salesforceの横にある**削除**を押します。

## Salesforceでアクセスを取り消す

Salesforceで個人設定を開き、Connected Apps OAuth Usageに進みます。管理者に依頼することもできます。そこでThe Machineへのアクセスを取り消すと、情報の読み取りや変更ができなくなります。
