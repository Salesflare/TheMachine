---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装开源应用。免费使用，模型和数据都由你自己掌控。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
免费在自己的电脑上运行The Machine。它采用AGPL开源协议，你的数据会留在自己手中。安装需要使用终端，连接账号则不需要。

## 运行条件

- OpenClaw 2026.11.10或更新版本，The Machine运行所依赖的开源智能体。安装程序会提供安装选项。
- Python 3.12或更新版本，以及Node.js 24（24.22.1或更新版本）或26.12.1或更新版本，不能使用25。
- Tailscale，用于通过手机访问控制面板。
- 普通用户账号，不能是root。

## 安装

在Linux或macOS上安装（macOS仍处于测试阶段）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

在Windows上安装（测试版），应用会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会使用Ubuntu配置WSL2并安装应用所需的所有内容，然后运行`./install.sh`。

如果你已在这里登录Claude Code，并且有付费Claude套餐，安装程序会询问是否允许你的Machine使用它，这样就不用再次登录模型。

安装程序会找到你的账号，逐个连接，并在启用任何功能之前显示上周的预览。

## 安装后

- 连接邮箱：在**待办**顶部点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将它与你的账号配对。如果没有账号，下面就有**使用你自己的应用**。
- 然后点击**使用Google账号登录**（Outlook则点击**使用Microsoft账号登录**）。邮箱和日历会一起连接。
- 连接其他来源：点击**连接**，然后选择对应的来源类型。使用自己的Google客户端或Entra应用：在终端中运行`assistant connect`。
- 运行`assistant doctor`检查所有内容。它会针对每个问题给出修复方法。
- 它会安装最新的签名版本，并且只在没有任务运行时，每晚自动更新到最新的签名版本。在Linux和Windows上，更新由系统定时器运行；在Mac上，则由后台任务运行。Mac整晚处于睡眠状态时，会在唤醒后更新。如果更新失败，或者你的Machine一周都没有更新，待办会提示你。如需改为手动更新，请在config.json中设置`"auto_update": false`，然后再次运行`./install.sh`。
- 将它与你的账号配对，登录后手机应用就会打开它。安装程序会在最后提供配对选项；之后也可以运行`assistant pair`。如需取消配对，请运行`assistant unpair`。

完整指南请参阅代码仓库：[开始使用](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
