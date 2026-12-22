---
title: Salesforce
area: connections
summary: 在人员和项目中查看Salesforce商机、任务和动态。开启后，还可以在Salesforce中更新联系人详情。
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## 它会读取哪些内容

新商机，以及阶段变更或金额变化的商机。你未完成的任务、通话，以及标记为已完成且附有备注的其他任务，还有带描述的会议。连接时读取最近7天的数据，此后每15分钟读取新数据。

每笔商机都会成为Graph中的一个项目，相关联系人会显示在各自的人员页面上，作为其所属账号下的Salesforce联系人。

## 它可以更改哪些内容

除非你开启**更新联系人详情**，否则不会更改任何内容。你的Salesforce登录信息会保留在你的Machine上。

## 连接

在托管版Machine上：

1. 在app.themachine.computer/setup打开设置页面，然后前往**更多来源**。
2. 打开Salesforce，然后点击**连接Salesforce**。
3. 登录Salesforce，并授权由Salesflare制作的The Machine。

也可以在控制面板中选择**连接**、**客户**，再选择Salesforce并点击**使用Salesforce登录**。在自己的电脑上，请先将它与你的账号配对。

你的Salesforce用户需要拥有API访问权限，大多数版本都包含此权限。

## 更新联系人详情

如果你的Machine知道某位Salesforce联系人的信息有更新，就可以在Salesforce中更新该联系人：职位、电话，以及LinkedIn链接（如果你的组织在联系人中设有LinkedIn字段）。

1. 在**连接**中打开Salesforce，然后在它的卡片上选择**更新联系人详情**，再点击**显示可能的更改**。
2. 检查列表，然后点击**开启**或**暂不**。

更新规则：

- 只使用当事人亲自提供的信息，例如LinkedIn或Slack个人资料中的内容，或你在其页面上填写的信息。不会进行猜测。
- 只在信息比Salesforce中该联系人的上次更改更新时才更新。在Salesforce中进行的编辑优先。
- 只更新有差异的字段，不会填入空值。不会更改邮箱地址或账号。
- 每项更改都会作为带日期的记录显示在该人员的页面上。

点击**关闭**即可停止更新。Fleet共享的连接只会读取数据。

## 移除

- 在控制面板中打开**连接**，选择Salesforce，再依次选择**详情**和**断开连接**。已导入的内容会保留。
- 在托管版Machine上，点击**断开连接 ↗**会打开设置页面，然后点击Salesforce旁边的**移除**。

## 在Salesforce中撤销访问权限

在Salesforce中打开个人设置，然后前往Connected Apps OAuth Usage，或联系管理员，撤销The Machine的访问权限。之后它将无法读取或更改任何内容。
