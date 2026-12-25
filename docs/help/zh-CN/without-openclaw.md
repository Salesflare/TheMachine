---
title: 停止在自己的电脑上使用OpenClaw
area: getting-started
summary: 让你安装了OpenClaw的Machine独立完成工作，使用你已有的模型和密钥。
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
适用于在你自己的电脑上安装了OpenClaw的Machine。它可以独立完成所有工作，你不必重新设置任何内容。OpenClaw仍归你使用：它自己的AI、密钥、工具、聊天记录和文件都保持原样。这里只会关闭The Machine的插件，并安装一个轻量插件，像之前一样避免将密钥保存到聊天记录中。不想这样？请在第3步添加`--without-key-guard`。

## 如果你使用OpenClaw，并希望The Machine不再依赖它

1. 在终端中运行`assistant openclaw unused`。这不会更改任何内容，只会列出哪些内容会保留、哪些不会，以及哪些功能会减少。
2. 如果系统提示登录，请运行`assistant openclaw sign-ins`并打开链接。使用**ChatGPT套餐**需要登录The Machine本身，并开启**也适用于它自主完成的工作**。使用**Claude套餐**则需要在这台电脑上通过Claude Code启用。
3. 如果你接受列表中的内容，请运行`assistant openclaw unused --yes`。你的Machine会先逐一询问每个密钥和地址一个简短问题。如果其中任何一项没有响应，它会继续使用OpenClaw，并说明原因。

如果备用模型尚未在此处登录，并且只会在主模型出错时启用，它会继续保留。列表中会标出它。

之后，你可以在**设置**>**模型**中选择AI。在OpenClaw中所做的更改将不再影响The Machine。

保留OpenClaw的文件夹`~/.openclaw`。助手的笔记和技能、工具规则以及工具服务器都还在。OpenClaw程序本身可能会停止运行。如果文件夹不存在，控制面板会说明缺少什么。

要恢复使用，请启动OpenClaw，然后运行`assistant openclaw back`。这样会重新启用那里的The Machine插件。如果你的Machine无法以这种方式启动，它会像之前一样脱离OpenClaw运行。否则，它会重新使用OpenClaw的设置，并删除自己的密钥副本，包括你之后在The Machine中添加的密钥副本。
