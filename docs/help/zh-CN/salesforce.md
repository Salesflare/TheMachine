---
title: Salesforce
area: connections
summary: 来自 Salesforce 的商机、任务和动态会显示在相关人员和项目中。开启后，The Machine 还可以在 Salesforce 中更新联系人详情。
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## 读取的内容

新商机，以及进入新阶段或金额发生变化的商机。未完成的任务、通话，以及标记为已完成并附有备注的其他任务，还有附有描述的会议。连接时读取过去7天的数据，之后每15分钟读取新增数据。

每个商机都会成为 Graph 中的一个项目，商机上的联系人会显示在对应人员页面中，并作为其所属客户下的 Salesforce 联系人。

## 可以更改的内容

除非开启**更新联系人详情**，否则不会更改任何内容。你的 Salesforce 登录信息会保留在你的Machine上。

## 连接

使用托管版Machine时：

1. 打开设置页面 app.themachine.computer/setup，然后进入**更多来源**。
2. 打开 Salesforce，然后点击**连接 Salesforce**。
3. 登录 Salesforce，并授权 The Machine（由 Salesflare 制作）。

也可以在控制面板中选择**连接**、**客户**，再选择 Salesforce 并点击**使用 Salesforce 登录**。在自己的电脑上使用时，请先将它与你的账号配对。

你的 Salesforce 账号需要有 API 访问权限，大多数版本都包含此权限。

## 更新联系人详情

当你的Machine发现某位 Salesforce 联系人的信息有更新时，可以在 Salesforce 中更新该联系人：职位、电话，以及 LinkedIn 链接（如果你的组织在联系人中设置了 LinkedIn 字段）。

1. 在**连接**中打开 Salesforce，然后在卡片上选择**更新联系人详情**，再点击**显示可能的更改**。
2. 检查列表，然后点击**开启**或**暂不**。

更新规则：

- 只使用当事人亲自提供的信息，例如 LinkedIn 或 Slack 个人资料中的信息，或你在其个人页面上填写的信息。绝不猜测。
- 只有当信息比 Salesforce 中该联系人的最后一次更改时间更新时，才会更新。在 Salesforce 中编辑过的信息优先。
- 只更新有差异的字段，不会填入空白内容。绝不更改电子邮件地址或客户。
- 每项更改都会作为一条带日期的记录显示在该人员的页面上。

点击**关闭**即可停止。Fleet 共享的连接只会读取数据。

## 移除连接

- 在控制面板中选择**连接**，打开 Salesforce，点击**详情**，然后选择**断开连接**。已同步的数据会保留。
- 使用托管版Machine时，点击这里的**断开连接 ↗**会打开设置页面，然后点击旁边的**移除**。

## 在 Salesforce 中撤销访问权限

在 Salesforce 中打开个人设置，然后进入 Connected Apps OAuth Usage，或联系管理员，撤销 The Machine 的访问权限。此后，The Machine 将无法读取或更改任何内容。
