---
title: Salesflare CRM
area: connections
summary: 账号、联系人和商机，让它了解哪些人最重要。使用你的API密钥读取数据。
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 901dec186142b216
---
## 读取的内容

Salesflare中的账号、联系人和商机，以及每个账号的动态：你未参与的同事邮件，以及带备注的会议。

在[收件箱](inbox.md)中，Salesflare邮件对话会按客户名称列出，并显示主题，和Gmail中的邮件一样。打开对话即可查看邮件内容。如果最新邮件生成的待办已标记为已完成或不需要，对应的条目会保留该链接。状态为**看起来已完成**的待办不会显示在收件箱条目中。

## 可以进行的更改

不会更改任何内容。（在你自己的电脑上，`join_pipelines`设置可以让它把你添加到所选销售管道中的账号。默认关闭。）

## 连接

1. 在Salesflare中，打开[设置、API密钥](https://app.salesflare.com/#/settings/apikeys)并创建密钥。
2. 在托管版Machine上：打开app.themachine.computer/setup中的设置页面，前往**更多来源**，打开Salesflare CRM，粘贴密钥，然后点击**连接**。
3. 在控制面板中：点击**连接**、**客户**，再点击Salesflare CRM，粘贴密钥，然后点击**连接**。随后，它的卡片会显示同步进度。

## 同步详情

在**连接**>**客户**下，Salesflare会显示同步进度：本轮检查的账号数、因Salesflare响应过慢而跳过的账号数，以及API密钥无法打开的账号数（**无权访问**）。如果一轮同步持续数小时，会提示同步可能卡住了。

统计卡片会显示本周读取的账号数，以及导入的邮件和会议数。

少数账号无权访问不需要处理，其余数据仍会照常导入。如果API密钥无法打开任何账号，卡片会显示**需要你帮忙**：请使用有权查看这些账号的用户的密钥。新密钥会从头开始，再次读取最近一周的数据。如果Salesflare不断超时，但每次重试都能成功，状态会显示Salesflare**偶尔较慢**。

如果Salesflare尚未为你的团队启用API密钥的动态访问权限，卡片会说明这一点。在Salesflare支持团队启用之前，不会导入邮件或会议。第一天每10分钟检查一次，之后大约每小时检查一次；启用后会自动继续同步。

- **停止**：在你点击**开始**之前，不会导入新内容。之后会从上次停止的位置继续。
- **重新启动同步**：从头开始，再次读取最近一周的数据。已导入的内容不会丢失。
- **API密钥**：打开Salesflare的API密钥页面，以便创建新密钥。

## 移除

- 在控制面板中：点击**连接**，打开Salesflare，点击**详情**，然后点击**断开连接**。已导入的内容会保留。
- 在托管版Machine上，也可以在设置页面中点击Salesflare旁边的**移除**。

## 在Salesflare中撤销访问权限

在Salesflare的“设置”>“API密钥”中删除该API密钥。
