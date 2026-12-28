---
title: Rankshift
area: connections
summary: 来自Rankshift的每日数据，显示AI回答提及你品牌的频率。只读取数据。
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## 它会读取什么

Rankshift会追踪你的品牌在ChatGPT、Perplexity和Gemini等AI回答中的数据：连接后读取最近30天的数据，之后每天更新。

每天的数据包括：品牌曝光度（品牌出现在多少条AI回答中）、声量占比、网站被引用的频率、各AI模型中的曝光度，以及Rankshift与你一起追踪的竞争对手。每天还会更新一份30天概览，列出AI回答最常引用的网站。

你可以在聊天中询问这些数据，也可以在搜索中查看。它们不会创建待办。

## 它能做什么

Rankshift中没有可执行的操作。它只读取数据，不会更改你的提示词、品牌或设置。

## 它需要什么

Rankshift API令牌。一个令牌只能读取一个项目。Rankshift付费套餐包含API访问权限。

## 连接

1. 在Rankshift中打开**集成**、**API**。创建令牌并复制。
2. 在控制面板中打开**连接**、**分析**、Rankshift。在你自己的电脑上，`assistant connect rankshift`也会要求你提供令牌。
3. 粘贴令牌，保留**工作**（或选择**个人**），然后点击**连接**。

系统会立即验证令牌，并使用你的品牌名称为连接命名。如果项目尚未将任何品牌标记为你的品牌，系统会提示你先在Rankshift中进行标记。如果Rankshift之后不再接受该令牌，你可以在**连接**中为Rankshift提供新令牌。

## 移除连接

在控制面板中打开**连接**，点击Rankshift、**详情**，然后点击**断开连接**。已经导入的数据会保留。
