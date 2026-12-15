---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装这款开源应用。免费使用自己的模型和数据。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
你可以免费在自己的电脑上运行The Machine。它是开源软件（AGPL），你的数据也会留在自己手中。安装需要使用终端，连接账号则不需要。

## 运行所需条件

- OpenClaw 2026.11.10或更新版本，The Machine基于它运行。安装程序会提示你安装。
- Python 3.12或更新版本，以及Node.js 24（24.22.1或更新版本）或26.12.1或更新版本，不能使用25。
- Tailscale，用来从手机访问你的控制面板。
- 普通用户账号，不能是root。

## 安装

在Linux或macOS上（macOS版本处于测试阶段）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

在Windows上（测试版），应用会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会配置带有Ubuntu的WSL2，安装应用所需的所有内容，然后运行`./install.sh`。

安装程序会找到你的账号，逐个连接，并在启用任何功能前显示上周的预览。

## 安装后

- 连接邮箱：在**待办**顶部，点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将它与你的账号配对。如果没有账号，下面就有**使用你自己的应用**。
- 接着点击**使用Google登录**（Outlook用户点击**使用Microsoft登录**）。邮箱和日历会一起连接。
- 连接其他来源：点击**连接**，然后选择来源类型。要使用自己的Google客户端或Entra应用，请在终端中运行`assistant connect`。
- 运行`assistant doctor`检查所有项目。它会为每个问题提供修复方法。
- 安装程序会安装最新的签名版本，并在每晚没有任务运行时自动更新，且只使用签名版本。在Linux和Windows上，更新由系统定时器执行；在Mac上，则由后台任务执行。如果Mac整晚处于睡眠状态，它会在唤醒后更新。如果更新失败，或者你的Machine一周没有更新到最新版本，待办中会显示提示。要改为手动更新，请在config.json中设置`"auto_update": false`，然后再次运行`./install.sh`。
- 将它与你的账号配对后，登录时手机应用就会打开它。安装程序会在最后提示你配对；之后也可以运行`assistant pair`。取消配对会移除这项关联。

完整指南请参阅代码仓库：[入门指南](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
