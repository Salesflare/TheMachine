---
title: Fireflies
area: connections
summary: 查看Fireflies录制的会议摘要和转录内容。此连接仅读取信息。
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## 读取的内容

你参加过的会议中，Fireflies生成的摘要和转录内容：连接时读取最近7天的内容，之后有新内容时也会读取。Fireflies仍在整理摘要的会议，会在整理完成后导入。

每条内容都会添加到日历中对应的会议：优先匹配Fireflies命名的会议，否则匹配含有相同Zoom或Google Meet链接的会议，再否则匹配同一时间的会议。Fireflies的概览、行动项和关键词会添加到“备注”下，包含发言者的转录内容会添加到“转录”下，并标记为**来自Fireflies**。你自己添加的内容会保留。

会议结束后，The Machine会读取这些内容，找出承诺、决定或尚未完成的事项，例如“我会发送演示文稿”，并且只为明确的后续步骤创建待办。会议参与者会根据邮箱地址关联到你的[Graph](graph.md)。

## 可以执行的操作

不会在Fireflies中执行任何操作。此连接只读取信息，不会更改、分享或删除会议。

## 需要的权限

你的Fireflies API密钥。此连接会读取你在Fireflies中可以查看的会议，但只会导入你参加过的会议。Fireflies的免费套餐每天允许500次API请求，足够使用：The Machine每15分钟检查一次，每场会议只读取一次。

## 连接

1. 在Fireflies中，点击**集成**>**Fireflies API**。复制你的API密钥。
2. 在控制面板中，点击**连接**>**会议**>Fireflies。或者，在托管的Machine设置页面app.themachine.computer/setup中，点击**更多来源**>Fireflies。在自己的电脑上，`assistant connect fireflies`也会提示你输入密钥。
3. 粘贴密钥，选择**工作**或**个人**，然后点击**连接**。

系统会立即验证密钥，并使用你的Fireflies邮箱地址为连接命名。如果Fireflies之后不再接受此密钥，请在**连接**中为Fireflies输入新密钥。如果Fireflies暂时繁忙或离线，系统会自动重试。

## 移除连接

- 在控制面板中，点击**连接**，打开Fireflies，点击**详情**，然后点击**断开连接**。已导入的内容会保留。
- 在托管的Machine上，也可以在设置页面中点击它旁边的**移除**。
