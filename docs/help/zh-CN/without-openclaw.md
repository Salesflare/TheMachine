---
title: 停止在自己的电脑上使用OpenClaw
area: getting-started
summary: 让你通过OpenClaw安装的Machine独立完成工作，继续使用你已有的模型和密钥。
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
适用于在你自己的电脑上安装了OpenClaw的Machine。它可以独立完成所有工作，你无需重新设置任何内容。OpenClaw仍归你所有：它自己的AI、密钥、工具、对话和文件都保持不变。只有The Machine的插件会在这台电脑上关闭。

## 如果你使用OpenClaw，并希望The Machine不再依赖它

1. 在终端中运行`assistant openclaw unused`。这一步不会更改任何内容，只会列出哪些内容会保留、哪些不会，以及哪些功能会减少。
2. 如果系统要求登录，请运行`assistant openclaw sign-ins`并打开链接。使用**ChatGPT套餐**需要登录The Machine本身，并开启**也适用于它自主完成的工作**。使用**Claude套餐**则需要在这台电脑上通过Claude Code登录。
3. 如果清单没问题，请运行`assistant openclaw unused --yes`。你的Machine会先针对每个密钥和地址简短询问一次。如果其中某项没有响应，它会继续使用OpenClaw，并说明原因。

仅在主模型出错时才接手、且未在此处登录的模型会保留在原处。清单会列出它。

此后，你可以在**设置**>**模型**中选择AI。在OpenClaw中所做的更改不再影响The Machine。

请保留OpenClaw的文件夹`~/.openclaw`。你的助手的笔记和技能、工具规则以及工具服务器都还在。OpenClaw程序本身可能会停止运行。如果文件夹不见了，控制面板会说明缺少什么。

要恢复原状，请启动OpenClaw，然后运行`assistant openclaw back`。这会重新启用那里的The Machine插件。如果你的Machine无法以这种方式启动，它会像之前一样在不使用OpenClaw的情况下继续运行。否则，它会重新使用OpenClaw的设置，并删除自己的密钥副本，包括你后来在The Machine中添加的密钥。
