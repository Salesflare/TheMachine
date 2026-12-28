---
title: Google Search Console
area: connections
summary: 了解网站在Google搜索中的表现，数据来自Google Search Console。它只读取数据。
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: 07f0357171e8d56a
---
## 它会读取哪些数据

对于你关注的每个网站：每天的点击次数、展示次数、点击率和平均排名。连接时会读取最近30天的数据，之后每天读取新数据。Google需要两三天才能让某一天的数据稳定下来，所以最新数据会晚几天。

每天还会更新最近28天的数据概览，包括与前28天的对比、热门搜索词和网页，以及点击次数明显增加或减少的搜索词和网页。Google会省略不常见的搜索词，因此搜索词数据的总和会少于总数。

你可以在聊天中询问这些数据，也可以在搜索中查看。它们不会生成待办。

## 它能做什么

在Search Console中，它什么也做不了。它只读取数据，不会更改你的网站、站点地图或用户。

## 它需要什么权限

你选择的Google账号需要授予查看Search Console数据的权限。这是单独的登录授权：该账号已经在这里使用的功能（例如邮件和日历）会保持原样。

如果你在自己的电脑上运行Machine，只要在那里连接了Gmail或Google日历，并使用自己的Google应用，就可以使用此功能。我们托管的Machine暂不支持。

## 连接

1. 在控制面板中依次点击**连接**、**分析**、Google Search Console。在自己的电脑上，`assistant connect search_console`也能完成相同操作。
2. 保留**工作**（或选择**个人**），然后点击**连接**。
3. 选择你用来打开Search Console的Google账号，点击**打开Google**，然后在Google页面中允许访问。
4. 勾选要关注的网站，数量不限，然后点击**关注**。最近28天内有点击的网站已默认勾选。

**网域资源**包含整个网域及其所有地址。**URL前缀**只包含以该确切地址开头的网址。列表中某个网域下的网址会缩进显示，且默认不勾选：网域的统计数据已经包含了它的访问量。也可以勾选它，单独查看。每项都有自己的统计数据，不要把它们相加。

如果在Machine所在电脑的浏览器中操作，允许访问后会自动继续。如果在手机或另一台电脑上操作，浏览器会停在一个无法打开的页面。这是正常的：复制该页面的网址，返回控制面板，然后点击**粘贴**。如果关闭了Google页面，或回来得太晚，设置仍然有效：点击**再次打开 Google**。

如果提示Google Cloud项目中的Search Console API已关闭，请在那里点击**打开Google Cloud**。使用创建Google应用的账号登录，点击启用，等待一分钟，然后点击**重试**。如果之后Google结束了登录授权，**连接**中的Search Console会提示你重新登录。

## 更改网站

在**连接**中打开Search Console，点击**详情**，然后点击**网站**旁边的**更改**。无需重新登录。取消勾选的网站不会再有新数据，已有数据会保留。只有需要重新登录时才点击**重新连接**。

## 移除

在控制面板中依次点击**连接**、打开Search Console、**详情**，然后点击**断开连接**。它的登录授权会从你的Machine中移除。已经导入的数据会保留。
