---
title: Salesforce
area: connections
summary: Salesforce中的商机、任务和动态会显示在相关人员和项目中。开启后，还可以让那里的联系人详情保持最新。
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## 会读取哪些内容

新商机，以及阶段或金额发生变化的商机。你未完成的任务、通话和其他标记为已完成且附有备注的任务，以及带有说明的会议。连接时读取过去7天的数据，之后每15分钟读取新数据。

每个商机都会成为Graph中的一个项目，商机上的联系人也会显示在对应人员的页面上，作为其账号下的Salesforce联系人。

## 可以更改哪些内容

在开启**更新联系人详情**之前，不会更改任何内容。你的Salesforce登录信息会保存在你的Machine上。

## 连接

在托管版Machine上：

1. 打开app.themachine.computer/setup上的设置页面，然后前往**更多来源**。
2. 打开Salesforce，然后点击**连接Salesforce**。
3. 登录Salesforce，并允许The Machine（由Salesflare开发）访问。

也可以在控制台中点击**连接**，再点击**客户**，选择Salesforce，然后点击**使用Salesforce登录**。在自己的电脑上使用时，请先将它与你的账号配对。

你的Salesforce用户需要有API访问权限，大多数版本都包含此权限。

## 更新联系人详情

当你的Machine发现某个Salesforce联系人有更新的详情时，可以更新该联系人的信息：职位、电话，以及LinkedIn链接（前提是你的组织为联系人设置了LinkedIn字段）。

1. 在**连接**中打开Salesforce，然后点击卡片上的**更新联系人详情**，再点击**显示将会更改的内容**。
2. 查看列表，然后点击**开启**或**暂不**。

更新规则：

- 只使用此人亲自提供的信息，例如LinkedIn或Slack个人资料中的内容，或你在其页面上填写的信息。不会猜测。
- 只有当详情比Salesforce中该联系人的最后一次更改更新时才会更新。在Salesforce中进行的编辑优先。
- 只更新有差异的字段，不会填入空值。不会更改电子邮件地址或账号。
- 每项更改都会作为带日期的记录显示在此人的页面上。

点击**关闭**即可停止更新。你的Fleet共享的连接只会读取数据。

## 移除

- 在控制台中点击**连接**，打开Salesforce，选择**详情**，然后点击**断开连接**。已导入的内容会保留。
- 在托管版Machine上，也可以在设置页面中点击Salesforce旁边的**移除**。

## 在Salesforce中撤销访问权限

在Salesforce中打开个人设置，然后前往Connected Apps OAuth Usage，或联系管理员，撤销The Machine的访问权限。撤销后，它将无法读取或更改任何内容。
