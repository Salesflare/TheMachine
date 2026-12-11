---
title: Salesflare CRM
area: connections
summary: 客户、联系人和商机，让它了解哪些人最重要。它通过你的API密钥读取数据。
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: ebad7aa388906369
---
## 它会读取什么

Salesflare中的客户、联系人和商机，以及每个客户的动态：同事发出但你未参与的邮件，还有带备注的会议。

在[收件箱](inbox.md)中，Salesflare邮件对话会显示在客户姓名下方，并显示主题，就像Gmail一样。打开对话即可查看邮件内容。

## 它可以更改什么

什么都不能更改。（在自己的电脑上，`join_pipelines`设置可以将你添加到指定销售流程中的客户。默认关闭。）

## 连接

1. 在Salesflare中，打开[设置，API密钥](https://app.salesflare.com/#/settings/apikeys)，创建一个密钥。
2. 如果使用托管版Machine：打开app.themachine.computer/setup上的设置页面，前往**更多来源**，打开Salesflare CRM，粘贴密钥，然后点击**连接**。
3. 在控制面板中，依次点击**连接**、**客户**和Salesflare CRM，粘贴密钥，然后点击**连接**。卡片随后会显示同步进度。

## 同步详情

在**连接**>**客户**下，Salesflare会显示同步进度：本轮已检查的客户、因Salesflare响应过慢而跳过的客户，以及API密钥无法打开的客户（**无法访问**）。如果一轮同步持续数小时，系统会提示同步可能卡住了。

卡片会统计本周读取的客户数量，以及导入的邮件和会议数量。

少数客户无法访问，不需要处理，其他数据仍会照常导入。如果API密钥无法打开任何客户，卡片会显示**需要你帮忙**：请使用有权查看这些客户的用户所对应的密钥。新密钥会从头开始重新读取最近一周的数据。如果Salesflare持续超时，但每次重试最终都能成功，系统会提示Salesflare**有时响应较慢**。

如果Salesflare尚未为你的团队启用API密钥的动态访问权限，卡片会显示提示。在Salesflare支持团队启用该功能前，不会导入邮件或会议。第一天每10分钟检查一次，之后大约每小时检查一次。启用后会自动继续同步。

- **停止**：点击**开始**前不会导入新内容。之后会从上次停止的位置继续。
- **重新启动同步**：从头开始重新读取最近一周的数据。已导入的内容不会丢失。
- **API密钥**：打开Salesflare的API密钥页面，以创建新密钥。

## 移除

- 在控制面板中，依次点击**连接**，打开Salesflare，点击**详情**，然后点击**断开连接**。已导入的内容会保留。
- 使用托管版Machine时，也可以在设置页面中点击Salesflare旁边的**移除**。

## 在Salesflare中撤销访问权限

在Salesflare的“设置”>“API密钥”中删除API密钥。
