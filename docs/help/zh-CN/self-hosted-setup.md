---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装这款开源应用。免费使用自己的模型和数据。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
免费在自己的电脑上运行The Machine。它采用AGPL开源协议，你的数据会留在自己手中。安装需要使用终端，连接账号则不需要。

## 运行条件

- OpenClaw 2026.11.10或更高版本，The Machine运行所依赖的开源智能体。安装程序可以帮你安装。
- Python 3.12或更高版本，以及Node.js 24（24.22.1或更高版本）或26.12.1或更高版本，不能使用25。
- Tailscale，用于在手机上访问控制台。
- 普通用户账号，不能是root。

## 安装

在Linux或macOS上（macOS版处于测试阶段）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

在Windows上（测试版），应用会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会安装配置带有Ubuntu的WSL2和应用所需的一切，然后运行`./install.sh`。

已经在这里登录Claude Code，并且使用付费Claude套餐？安装程序会询问是否允许你的Machine使用它，这样你就不必再次登录模型服务。

安装程序会查找你的账号，逐个连接，并在启用任何功能之前显示上周的预览。

## 安装后

- 连接邮箱：在**待办**顶部点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将它与你的账号配对。如果没有账号，下面就是**使用你自己的应用**。
- 然后点击**使用Google登录**（Outlook请点击**使用Microsoft登录**）。邮件和日历会一起连接。
- 如果你跳过了预览，你的Machine会在AI通过简短测试并收到第一封邮件后开始首次检查。**待办**会显示进度，完成后显示读取的内容。
- 连接其他来源：点击**连接**，再选择来源类型。要使用自己的Google客户端或Entra应用，请在终端中运行`assistant connect`。
- 在运行你的Machine的电脑上，运行`assistant open`即可在没有Tailscale的情况下打开控制台。首次安装完成时会自动为你打开。自上次使用后，该浏览器会保持登录状态30天。运行`assistant open --sign-out`即可退出登录。目前还没有在Mac或Windows上测试。
- 运行`assistant doctor`检查所有内容。它会为每个问题显示修复方法。
- 安装程序会安装最新的签名版本，并且每晚在没有任务运行时自动更新，只安装签名版本。在Linux和Windows上使用系统定时器，在Mac上使用后台任务；如果Mac整晚处于睡眠状态，它会在唤醒后更新。如果更新失败，或者你的Machine一周没有更新，待办中会显示提醒。要改为手动更新，请在config.json中设置`"auto_update": false`，然后再次运行`./install.sh`。
- 将它与你的账号配对，登录后手机应用就会打开它。安装程序会在结束时提供配对选项；之后也可以运行`assistant pair`。要取消配对，请运行`assistant unpair`。

完整指南请参阅代码库中的[入门指南](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
