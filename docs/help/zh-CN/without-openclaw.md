---
title: 让The Machine不再依赖你电脑上的OpenClaw
area: getting-started
summary: 让安装在你电脑上的Machine独立完成工作，继续使用你现有的模型和密钥。
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
如果你的Machine是在自己的电脑上通过OpenClaw安装的，可以按本文操作。它之后就能独立完成所有工作，无需重新设置。OpenClaw仍归你所有：它自己的AI、密钥、工具、聊天记录和文件都会保持原样。只有The Machine的插件会在OpenClaw中关闭，并安装一个小插件，像之前一样避免密钥出现在已保存的聊天记录中。不想这样做？在第3步添加`--without-key-guard`。

## 如果你在使用OpenClaw，并希望The Machine独立工作

1. 在终端中运行`assistant openclaw unused`。这一步不会进行任何更改，只会列出哪些内容会保留、哪些不会，以及哪些功能会受限。
2. 如果系统要求登录，请运行`assistant openclaw sign-ins`并打开链接。使用**ChatGPT套餐**时，需要登录The Machine本身，并开启**也适用于它自主完成的工作**。使用**Claude套餐**时，则需要在这台电脑上通过Claude Code登录。
3. 确认列表没问题？运行`assistant openclaw unused --yes`。你的Machine会先分别针对每个密钥和地址提出一个简短问题。如果某项没有响应，它会继续使用OpenClaw，并说明原因。

如果备用模型只会在主模型出错时启用，而且没有在这里登录，它会继续保留在原处。列表中会列出它。

之后，你可以在**设置**中的**模型**里选择AI。在OpenClaw中所做的更改将不再影响The Machine。

保留OpenClaw的文件夹`~/.openclaw`。助手的笔记和技能、工具规则以及工具服务器都会保留。OpenClaw程序本身可能会停止运行。如果文件夹不见了，控制面板会说明缺少什么。

## 在OpenClaw中使用The Machine

你在OpenClaw中的聊天将无法再使用The Machine的插件工具。要在OpenClaw中再次使用The Machine，请将它作为AI连接：请参阅[AI连接](ai-connections.md)中的“来自OpenClaw”。

- 恢复使用：待办、The Machine学到的内容、记住内容、例行程序和修改草稿。
- 只能在控制面板中使用：忘记内容、监控网页和报告错误。

## 返回

要返回，请启动OpenClaw，然后运行`assistant openclaw back`。这会重新启用OpenClaw中的The Machine插件。如果你的Machine无法以这种方式启动，它会像之前一样在不使用OpenClaw的情况下运行。否则，它会重新使用OpenClaw的设置，并删除自己的密钥副本，包括你后来在The Machine中添加的密钥。
