---
title: Google Search Console
area: connections
summary: 通过Google Search Console查看你的网站在Google搜索中的表现。它只读取数据。
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## 它会读取哪些数据

对于你关注的每个网站，它会读取每天的点击次数、展示次数、点击率和平均排名。连接时读取最近30天的数据，之后每天读取新数据。Google需要两三天才能确定某一天的数据，因此最新数据会晚几天。

每天也会更新最近28天的数据概览：与之前28天的对比、热门搜索和网页，以及点击次数明显增加或减少的搜索和网页。Google会省略较少见的搜索，因此搜索数据的总和会少于你的总数。

你可以在聊天中询问这些数据，也可以在Search中查看。它们不会生成待办。

## 它能做什么

它在Search Console中不会执行任何操作。它只读取数据，不会更改你的网站、站点地图或用户。

## 它需要哪些权限

它需要使用你选择的Google账号查看Search Console数据。这是单独的登录授权：该账号已在此使用的功能（例如邮件和日历）会保持不变。

如果你在自己的电脑上使用Machine，并且已在其中通过自己的Google应用连接Gmail或Google Calendar，就可以使用它。我们托管的Machine暂不支持此功能。

## 连接

1. 在控制面板中依次点击：**连接**、**分析**、Google Search Console。在自己的电脑上，`assistant connect search_console`也能完成相同操作。
2. 保留**工作**（或选择**个人**），然后点击**连接**。
3. 选择你用来打开Search Console的Google账号，并在Google页面上允许访问。
4. 选择你的网站。如果Search Console中包含整个网域，它的各个独立网址都属于该网域，不会单独列出。

如果提示Google Cloud项目中的Search Console API已关闭，请点击那里的**打开Google Cloud**。使用创建Google应用的账号登录，点击**启用**，等待一分钟，然后点击**重试**。如果Google之后结束了登录授权，请在**连接**中打开Search Console并重新登录。

要关注其他网站，请在**连接**中打开Search Console，点击**详情**，然后点击**重新连接**。

## 移除

在控制面板中依次点击：**连接**，打开Search Console，点击**详情**，然后点击**断开连接**。它的登录授权会从你的Machine中移除。它已导入的数据会保留。
