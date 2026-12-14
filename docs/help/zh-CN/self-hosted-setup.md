---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装这款开源应用。免费使用自己的模型和数据。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 967e37b77aedb893
---
免费在自己的电脑上运行The Machine。它采用AGPL开源协议，你的数据由你自己掌控。安装需要使用终端，连接账号则不需要。

## 运行条件

- OpenClaw 2026.11.10或更高版本，这是The Machine运行所依赖的开源智能体。安装程序会提供安装选项。
- Python 3.12或更高版本，以及Node.js 24（24.22.1或更高版本）或26.12.1或更高版本，不支持25。
- Tailscale，用于在手机上访问控制面板。
- 普通用户账号，不能是root。

## 安装

在Linux或macOS上（macOS版处于测试阶段）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

在Windows上（测试版），应用会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会设置带有Ubuntu和应用所需全部内容的WSL2，然后运行`./install.sh`。

安装程序会找到你的账号，逐个连接，并在启用任何功能前显示上周的预览。

## 安装后

- 连接邮箱：在**待办**顶部，点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将Machine与你的账号配对。如果没有账号，下面就有**使用你自己的应用**。
- 然后点击**使用Google登录**（Outlook用户点击**使用Microsoft登录**）。邮箱和日历会一起连接。
- 连接其他来源：点击**连接**，然后选择来源类型。使用你自己的Google客户端或Entra应用：在终端中运行`assistant connect`。
- 运行`assistant doctor`检查所有内容。它会针对每个问题给出修复方法。
- 安装程序会安装最新的已签名版本，并且每晚在没有任务运行时，仅通过已签名版本自动更新。Linux和Windows使用系统定时器，Mac使用后台任务；如果Mac整夜处于睡眠状态，它会在唤醒后更新。如果更新失败，或你的Machine一周内都没有更新，待办会提示你。若要改为手动更新，请在config.json中设置`"auto_update": false`，然后再次运行`./install.sh`。
- 将Machine与你的账号配对后，登录时手机应用就会打开它。取消配对会移除这个关联。

完整指南请见代码仓库：[入门指南](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
