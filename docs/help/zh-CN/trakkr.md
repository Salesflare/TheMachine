---
title: Trakkr
area: connections
summary: 查看Trakkr提供的每日评分，了解AI回答提及你品牌的情况。它只读取数据。
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a6b5993db8d62830
---
## 它会读取什么

连接时，Trakkr会读取过去30天内AI回答中提及你品牌的评分，来源包括ChatGPT、Claude、Perplexity和Gemini。之后每天都会读取当天的数据。

每天的数据包括：你的可见度评分（0到100，AI回答越早提到你，分数越高）、提及覆盖率（提到你的回答数量）、平均排名和提及次数，以及竞争对手的评分。每天还会更新30天概览，显示你在各AI模型中的评分，以及AI回答最常引用的网站。

你可以在聊天中询问这些数据，也可以在搜索中查看。它们不会生成待办。

## 它能做什么

Trakkr不会执行任何操作。它只读取数据，不会更改你的品牌、提示词或设置。

## 它需要什么

Trakkr API密钥。Trakkr的Scale套餐包含API权限。它最多会读取该密钥可访问的5个活跃品牌。

## 连接方式

1. 在Trakkr中，点击**导出**>**API密钥**。创建密钥并复制。
2. 在仪表板中，点击**连接**>**分析**>Trakkr。在你自己的电脑上，`assistant connect trakkr`也会提示你输入密钥。
3. 粘贴密钥，保留**工作**（或选择**个人**），然后点击**连接**。

它会立即验证密钥，并用你的品牌名称命名此连接。如果Trakkr之后不再接受该密钥，**连接**中的Trakkr会提示你提供新密钥。

## 移除

在仪表板中，点击**连接**，打开Trakkr，再点击**详情**>**断开连接**。已导入的内容会保留。
