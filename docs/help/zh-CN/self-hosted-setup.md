---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装这款开源应用。免费使用自己的模型和数据。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
在自己的电脑上免费运行The Machine。它采用AGPL开源协议，你的数据会留在自己这里。安装需要使用终端，连接账号则不需要。

## 系统要求

- OpenClaw 2026.11.10或更新版本，The Machine运行所依赖的开源智能体。安装程序会询问是否安装它。
- Python 3.12或更新版本，以及Node.js 24（24.22.1或更新版本）或26.12.1或更新版本，不能使用25。
- Tailscale，用来通过手机访问你的控制面板。
- 普通用户账号，不能是root。

## 安装

在Linux或macOS上（macOS目前为Beta版）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

在Windows上（Beta版），它会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会使用Ubuntu配置WSL2并安装应用所需的一切，然后运行`./install.sh`。

如果你已经在这里登录了Claude Code，并且使用付费Claude套餐，安装程序会询问是否允许你的Machine使用它，这样你就不必再次登录模型。

安装程序会找到你的账号，逐个连接，并在启用任何功能前显示上周的数据预览。

## 安装后

- 连接邮箱：在**待办**页面顶部，点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将它与你的账号配对。如果没有账号，下面就有**使用你自己的应用**。
- 接着点击**使用Google登录**（Outlook用户点击**使用Microsoft登录**）。邮件和日历会一起连接。
- 连接其他来源：点击**连接**，再选择来源类型。要使用自己的Google客户端或Entra应用，请在终端中运行`assistant connect`。
- 在运行你的Machine的电脑上，运行`assistant open`即可在没有Tailscale的情况下打开控制面板。首次安装会在最后自动为你打开。上次使用后的30天内，该浏览器会保持登录状态。运行`assistant open --sign-out`即可退出登录。尚未在Mac或Windows上测试。
- 运行`assistant doctor`检查所有内容。它会为每个问题提供修复方法。
- 安装程序会安装最新的签名版本，并在每晚系统空闲时自动更新，且只安装签名版本。在Linux和Windows上，这由系统定时器负责；在Mac上，则由后台任务负责。Mac如果整晚都处于睡眠状态，会在唤醒后更新。如果更新失败，或你的Machine一周没有更新，待办中会显示提醒。若要改为手动更新，请在config.json中设置`"auto_update": false`，然后再次运行`./install.sh`。
- 将它与你的账号配对后，登录手机应用即可打开它。安装程序会在最后提供配对选项；之后也可以运行`assistant pair`。若要取消配对，请运行`assistant unpair`。

完整指南请参阅代码仓库：[开始使用](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
