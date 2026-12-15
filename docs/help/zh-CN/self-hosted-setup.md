---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装这款开源应用。免费使用，模型和数据都由你掌控。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
在自己的电脑上免费运行The Machine。它采用AGPL开源许可，你的数据由你掌控。安装需要使用终端，连接账号则不需要。

## 系统要求

- OpenClaw 2026.11.10或更新版本，这是The Machine运行所依赖的开源智能体。安装程序会提示你安装。
- Python 3.12或更新版本，以及Node.js 24（24.22.1或更新版本）或26.12.1或更新版本，不支持25。
- Tailscale，用来通过手机访问控制面板。
- 普通用户账号，不能是root。

## 安装

在Linux或macOS上（macOS目前为测试版）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

在Windows上（测试版），应用会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会安装配置带有Ubuntu的WSL2，并准备好应用所需的一切，然后运行`./install.sh`。

如果你已在这里登录Claude Code，并拥有付费Claude套餐，安装程序会询问是否允许你的Machine使用它，这样你就不必再次登录模型。

安装程序会查找你的账号，逐个连接，并在启用任何功能之前显示上周的预览。

## 安装后

- 连接邮箱：在**待办**顶部点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将它与你的账号配对。没有账号？下方就有**使用你自己的应用**。
- 然后点击**使用Google登录**（Outlook用户请点击**使用Microsoft登录**）。邮箱和日历会一起连接。
- 连接其他来源：点击**连接**，再选择对应的来源类型。要使用自己的Google客户端或Entra应用，请在终端中运行`assistant connect`。
- 在运行你的Machine的电脑上，`assistant open`可让你无需Tailscale即可打开控制面板。最后使用后的30天内，浏览器会保持登录状态。运行`assistant open --sign-out`可退出登录。目前尚未在Mac或Windows上测试。
- 运行`assistant doctor`检查所有内容。它会针对每个问题给出修复方法。
- 安装程序会安装最新的签名版本，并在每晚空闲时自动更新，只使用签名版本。在Linux和Windows上，更新通过系统定时器运行；在Mac上则通过后台任务运行。如果Mac整晚处于休眠状态，唤醒后会更新。如果更新失败，或你的Machine一周没有更新，待办会显示提醒。若要改为手动更新，请在config.json中设置`"auto_update": false`，然后再次运行`./install.sh`。
- 将它与你的账号配对后，登录手机应用时就会打开它。安装程序会在最后提供配对选项；之后也可以运行`assistant pair`。运行`assistant unpair`可取消配对。

完整指南请参阅代码仓库中的[入门指南](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
