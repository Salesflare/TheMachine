---
title: Rankshift
area: connections
summary: Rankshift提供品牌在AI回答中被提及频率的每日数据。它只读取数据。
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## 读取的内容

Rankshift会跟踪你的品牌在ChatGPT、Perplexity和Gemini等AI回答中的数据：连接时的过去30天数据，以及此后的每日数据。

每天的数据包括：你的可见度（品牌出现在多少条AI回答中）、声量占比、网站被引用的频率、各AI模型中的可见度，以及Rankshift同时跟踪的竞争对手。每天还会更新过去30天的概览，列出AI回答最常引用的网站。

[页面](pages.md)和聊天可以使用这些数据，并将其作为来源链接。它们不会创建待办。

## 可以执行的操作

Rankshift中没有可执行的操作。它只读取数据，不会更改你的提示词、品牌或设置。

## 需要提供的信息

Rankshift API令牌。一个令牌只能读取一个项目。API访问权限包含在Rankshift的付费套餐中。

## 连接

1. 在Rankshift中，依次点击**集成**、**API**。创建并复制令牌。
2. 在控制面板中，依次点击**连接**、**+ 添加**、Rankshift。在你自己的电脑上，`assistant connect rankshift`也会要求你提供令牌。
3. 粘贴令牌，保留**工作**（或选择**个人**），然后点击**连接**。

系统会立即验证令牌，并以你的品牌名称命名此连接。如果项目还没有将任何品牌标记为自有品牌，系统会提示你先在Rankshift中进行标记。如果Rankshift之后拒绝该令牌，**连接**中的Rankshift会提示你换用新令牌。

目前只在少数几台Machine上试用Rankshift，因此它可能还不会显示在**+ 添加**下。

## 移除

在控制面板中，依次打开**连接**、Rankshift、**详情**，然后点击**断开连接**。已导入的数据会保留。
