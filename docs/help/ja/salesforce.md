---
title: Salesforce
area: connections
summary: Salesforceの商談、タスク、アクティビティを人物やプロジェクトに表示します。有効にすると、連絡先情報を最新の状態に保てます。
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## 読み取る情報

新しい商談、ステージや金額が変わった商談、未完了のタスク、通話、メモ付きで完了として記録されたその他のタスク、説明付きのミーティングです。接続時に過去7日分を読み取り、その後は15分ごとに新しい情報を読み取ります。

商談はそれぞれGraphのプロジェクトになり、商談に紐づく連絡先は、それぞれの人物のページに、そのアカウントのSalesforce連絡先として表示されます。

## 変更できる情報

**連絡先情報を更新**を有効にするまでは、何も変更しません。Salesforceへのログイン情報はMachine上に保存されます。

## 接続する

ホスティング版Machineの場合：

1. app.themachine.computer/setupでセットアップページを開き、**その他のソース**に進みます。
2. Salesforceを開き、**Salesforceに接続**を押します。
3. Salesforceにログインし、The Machine（Salesflare製）へのアクセスを許可します。

または、ダッシュボードで**接続**、**顧客**の順に開き、Salesforceを選んで**Salesforceでログイン**を押します。自分のコンピューターで使う場合は、先にアカウントとペアリングしてください。

SalesforceユーザーにはAPIアクセスが必要です。ほとんどのエディションに含まれています。

## 連絡先情報を更新する

MachineがSalesforceの連絡先より新しい情報を把握している場合、その連絡先の役職、電話番号、LinkedInのリンクをSalesforceで更新できます。LinkedInのリンクを更新するには、組織の連絡先にLinkedInフィールドが必要です。

1. **接続**でSalesforceを開き、カードの**連絡先情報を更新**を選んで、**変更内容を確認**を押します。
2. 内容を確認して、**オンにする**または**今はしない**を押します。

更新の条件：

- LinkedInやSlackのプロフィールなど、本人が書いた情報か、人物のページで設定した情報だけを使います。推測はしません。
- Salesforceで連絡先が最後に変更された日時より新しい情報だけを使います。Salesforceで編集した内容が優先されます。
- 変更が必要なフィールドだけを更新し、空欄にはしません。メールアドレスとアカウントは変更しません。
- 変更内容はそれぞれ、日付付きの行として人物のページに記録されます。

停止するには**オフにする**を押します。Fleetで共有されている接続は読み取り専用です。

## 削除する

- ダッシュボードで**接続**を開き、Salesforceの**詳細**から**接続を解除**を選びます。すでに取り込まれた情報は残ります。
- ホスティング版Machineでは、セットアップページでSalesforceの横にある**削除**を押すこともできます。

## Salesforceでアクセスを取り消す

Salesforceで個人設定を開き、「接続済みアプリのOAuth使用状況」に進んでThe Machineのアクセスを取り消します。管理者に依頼することもできます。取り消すと、情報の読み取りや変更はできなくなります。
