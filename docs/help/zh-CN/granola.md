---
title: Granola
area: connections
summary: 你在Granola中参加的会议笔记和转录内容。仅供读取。
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## 读取的内容

你参加的会议在Granola中的笔记和转录内容：连接时会读取最近7天的内容，之后会读取新内容。尚未写完的笔记会在Granola完成后导入。

每份内容都会关联到日历中对应的会议，优先匹配Granola命名的会议，否则匹配时间相同的会议。Granola的笔记会显示在“笔记”下，转录内容会显示在“转录”下，并标记为**来自Granola**。你自己添加的内容会保留。

会议结束后，The Machine会读取这些内容，找出其中的承诺、决定或尚未完成的事项，例如“我会把演示文稿发给你”，并且只为明确的后续步骤创建待办。参会者会根据邮箱地址关联到你的[Graph](graph.md)。

## 可以执行的操作

不会对Granola进行任何操作。它只读取笔记，不会修改、分享或删除笔记。

## 需要提供的信息

Granola的个人API密钥。Granola的Business和Enterprise套餐提供API密钥。该密钥可以读取你自己的笔记和与你分享的笔记，与你在Granola中看到的内容一致。

## 连接

1. 在Granola桌面应用中，依次点击**设置**、**连接器**、**API密钥**。创建一个具有Personal notes access权限的密钥，并复制它。
2. 在控制面板中，依次点击**连接**、**会议**、Granola。或者，在托管版Machine的设置页面app.themachine.computer/setup中，点击**更多来源**、Granola。在自己的电脑上，`assistant connect granola`也会提示你输入密钥。
3. 粘贴密钥，选择**工作**或**个人**，然后点击**连接**。

系统会立即验证密钥。如果Granola之后拒绝该密钥，你可以在**连接**中的Granola下获取新密钥。

## 移除连接

- 在控制面板中，点击**连接**，打开Granola，点击**详情**，然后点击**断开连接**。已导入的内容会保留。
- 在托管版Machine上，你也可以在设置页面中点击它旁边的**移除**。

## 在Granola中撤销密钥

在Granola桌面应用中，依次点击**设置**、**连接器**、**API密钥**，然后删除密钥。
