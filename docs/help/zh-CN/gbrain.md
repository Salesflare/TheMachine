---
title: GBrain
area: connections
summary: 可选。将你自己的GBrain智能体记忆与The Machine保持同步，并允许检查功能读取这些记忆。
covers: gbrain
code: machine/knowledge/gbrain.py, dashboard.html
order: 90
translated: cd0e9d4ccc1e378b
---
## 开启

GBrain是一种开源智能体记忆工具，有些人已经在使用。除非你主动开启，否则它会保持关闭状态，而且只会在你自己电脑上的Machine中启用。先安装GBrain，然后打开**连接**>**其他**>**GBrain**。

你的Machine会决定哪些内容会写入GBrain：来自你的Graph并附有返回链接的联系人和项目，以及它对你工作方式的了解。消息内容不会写入。GBrain可能会将这些内容发送给自己的AI服务提供商。勾选**我同意**，然后点击**连接GBrain**。

## 功能

检查功能可以读取你的GBrain记忆（搜索和阅读页面，不会写入），以便生成更好的待办。你的Machine会在每个页面中用清晰的标记括出自己写入的内容。你编辑或删除这部分后，Machine会保留页面现状，不再改动。你在GBrain中为某个人写的备注会同步回你的Machine，因此检查功能和聊天都能看到这些备注，并将其与那个人关联。备注会保留在你的Machine上。

只有勾选**包括工作联系人和公司**后，工作联系人和公司才会写入。队友的Team Graph数据绝不会写入。

## 关闭

再次打开**GBrain**，然后点击**关闭**。你的记忆和页面会保留。你的Machine只会移除自己与GBrain的链接，以及同步回来的备注。
