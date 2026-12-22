---
title: Trakkr
area: connections
summary: Trakkr每日追踪AI回答提及你品牌的情况，只读取数据。
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a5897258e8152dc0
---
## 读取的内容

连接时读取Trakkr为你的品牌保存的AI回答得分，涵盖最近30天；之后每天读取新数据。数据来自ChatGPT、Claude、Perplexity和Gemini等平台。

每天会读取你的可见度得分（0到100，AI回答越早提到你的品牌，得分越高）、提及情况（提到你的品牌的回答数量）、平均排名和提及次数，以及竞争对手的得分。每天还会更新一份30天概览，显示你的品牌在各AI模型中的得分，以及AI回答最常引用的网站。

[页面](pages.md)和聊天可以使用这些数据，并将其作为来源链接。它们不会创建待办。

## 可以做什么

Trakkr不会执行任何操作。它只读取数据，不会更改你的品牌、提示词或设置。

## 需要提供什么

Trakkr API密钥。Trakkr的Scale套餐包含API功能。它最多读取此密钥可访问的5个活跃品牌。

## 连接

1. 在Trakkr中，打开**导出**、**API密钥**。创建密钥并复制。
2. 在控制面板中，打开**连接**、**+ 添加**，选择Trakkr。在自己的电脑上，`assistant connect trakkr`也会要求输入密钥。
3. 粘贴密钥，保留**工作**（或选择**个人**），然后点击**连接**。

系统会立即验证密钥，并以你的品牌命名此连接。如果Trakkr之后拒绝该密钥，**连接**中的Trakkr会提示你换一个密钥。

目前正在少数几台Machine上先行试用Trakkr，因此它可能还不会显示在**+ 添加**下。

## 移除

在控制面板中，打开**连接**，选择Trakkr，再打开**详情**，然后点击**断开连接**。已经导入的数据会保留。
