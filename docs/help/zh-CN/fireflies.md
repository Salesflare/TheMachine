---
title: Fireflies
area: connections
summary: Fireflies录制的会议摘要和转录稿。它只读取内容。
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## 它会读取什么

你参加过的会议中，Fireflies生成的摘要和转录稿：连接时读取最近7天的内容，之后读取新生成的内容。Fireflies仍在整理摘要的会议，会等整理完成后再导入。

每条内容都会添加到日历中对应的会议下：优先匹配Fireflies命名的会议；否则匹配Zoom或Google Meet链接相同的会议；再否则匹配时间相同的会议。Fireflies的概览、待办事项和关键词会添加到“备注”下，带有发言人标记的转录稿会添加到“转录稿”下，并标记为**来自Fireflies**。你自己添加的内容会保留。

会议结束后，The Machine会读取其中承诺了什么、决定了什么或还有什么未完成，比如“我会把演示文稿发给你”，并且只为明确的后续步骤创建待办。会议中的人员会通过邮箱地址关联到你的[Graph](graph.md)。

## 它能做什么

它在Fireflies中什么也不能做。它只读取会议，不会更改、分享或删除会议。

## 它需要什么

你的Fireflies API密钥。它会读取你在Fireflies中能看到的会议，但只会导入你参加过的会议。Fireflies免费套餐每天允许500次API请求，足够使用：The Machine每15分钟检查一次，每场会议只读取一次。

## 连接

1. 在Fireflies中，依次点击**集成**、**Fireflies API**。复制API密钥。
2. 在控制面板中，依次点击**连接**、**会议**、Fireflies。或者，在托管的Machine设置页面app.themachine.computer/setup中，点击**更多来源**、Fireflies。在自己的电脑上，`assistant connect fireflies`也会提示你输入密钥。
3. 粘贴密钥，选择**工作**或**个人**，然后点击**连接**。

系统会立即验证密钥，并使用你的Fireflies邮箱地址为连接命名。如果Fireflies之后拒绝该密钥，**连接**中的Fireflies会提示你换一个密钥。如果Fireflies暂时繁忙或离线，系统会自动重试。

## 移除

- 在控制面板中，点击**连接**，打开Fireflies，依次点击**详情**、**断开连接**。已经导入的内容会保留。
- 如果使用托管的Machine，也可以在设置页面中点击Fireflies旁边的**移除**。
