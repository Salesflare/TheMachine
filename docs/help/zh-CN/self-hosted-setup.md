---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装开源应用。免费使用自己的模型和数据。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
在自己的电脑上免费运行The Machine。它采用AGPL开源协议，你的数据由你自己掌控。安装需要使用终端，连接账号则不需要。

## 运行要求

- AI：你的ChatGPT或Claude套餐，或一个API密钥。
- Python 3.12或更高版本，以及Node.js 24（24.16或更高版本）或26.1或更高版本，不支持25。
- Tailscale，用手机访问你的控制面板。
- 普通用户账号，不是root账号。

## 安装

在Linux或macOS上（macOS仍处于测试阶段）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

在Windows上（测试版），应用会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会安装配置带有Ubuntu的WSL2和应用所需的一切，然后运行`./install.sh`。

你已经在这台电脑上登录Claude Code，并订阅了付费Claude套餐吗？安装程序会询问是否允许你的Machine使用它，这样你就不用再次登录模型。否则，你可以在控制面板中选择AI：请参阅[选择AI](choose-your-ai.md)。

如果这台电脑上已经在使用OpenClaw，你的Machine会与它配合使用，并沿用它的模型和登录信息。

安装程序会找到你的账号，逐一连接，并在启用任何功能前显示上周的预览。

## 安装后

- 连接邮箱：在**待办**顶部点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将它与你的账号配对。如果没有账号，下方有**使用你自己的应用**。
- 然后点击**使用Google登录**（Outlook用户请点击**使用Microsoft登录**）。邮箱和日历会一起连接。
- 如果你跳过了预览，等AI通过简短测试并收到第一封邮件后，你的Machine就会立即开始首次检查。**待办**会显示进度，之后显示它读取的内容。
- 连接其他来源：点击**连接**，然后选择来源类型。要使用自己的Google客户端或Entra应用，请在终端中运行`assistant connect`。
- 在运行你的Machine的电脑上，运行`assistant open`即可在不使用Tailscale的情况下打开控制面板。首次安装会在最后自动为你打开控制面板。最后一次使用后，该浏览器会保持登录状态30天。运行`assistant open --sign-out`即可退出登录。目前尚未在Mac或Windows上测试。
- 运行`assistant doctor`检查所有内容。它会为每个问题显示修复方法。
- 它会安装最新的已签名版本，并在没有任务运行时，每晚仅使用已签名版本自动更新。在Linux和Windows上，更新由系统定时器运行；在Mac上，则由后台任务运行。如果Mac整晚处于睡眠状态，它会在唤醒后更新。如果更新失败，或你的Machine一周没有保持最新，待办会提醒你。要改为手动更新，请在config.json中设置`"auto_update": false`，然后再次运行`./install.sh`。
- 将它与你的账号配对后，登录手机应用即可打开它。安装程序会在最后提供此操作；之后也可以运行`assistant pair`。要撤销配对，请运行`assistant unpair`。

完整指南请参阅代码库中的[入门指南](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
