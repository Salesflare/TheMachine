---
title: 在自己的电脑上运行
area: getting-started
summary: 在Linux、macOS或Windows上安装这款开源应用。免费使用自己的模型和数据。
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
你可以免费在自己的电脑上运行The Machine。它是开源软件（AGPL），你的数据也会留在你这里。安装需要使用终端，连接账号则不需要。

## 运行条件

- OpenClaw 2026.11.10或更高版本，这是The Machine运行所依赖的开源智能体。安装程序会提供安装选项。
- Python 3.12或更高版本，以及Node.js 24（24.22.1或更高版本）或26.12.1或更高版本，不支持25。
- Tailscale，用于从手机访问你的控制面板。
- 普通用户账号，不能是root。

## 安装

在Linux或macOS上（macOS版仍处于测试阶段）：

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

在Windows上（测试版），应用会在WSL2中运行。在PowerShell中运行`irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`。它会配置带有Ubuntu的WSL2，并安装应用所需的一切，然后运行`./install.sh`。

安装程序会查找你的账号，逐个连接，并在启用任何功能之前显示上周的预览。

## 安装后

- 连接邮箱：在**待办**顶部点击**Gmail**（或**Outlook**），然后点击**配对这台Machine**，将它与你的账号配对。如果没有账号，下面还有**使用你自己的应用**。
- 然后点击**使用Google登录**（Outlook用户点击**使用Microsoft登录**）。邮箱和日历会一起连接。
- 连接其他来源：点击**连接**，然后选择对应的来源类型。要使用自己的Google客户端或Entra应用，请在终端中运行`assistant connect`。
- 运行`assistant doctor`检查所有项目。它会为每个问题提供修复方法。
- 安装程序会安装最新的已签名版本，之后的更新也会以已签名版本发布。
- 将它与你的账号配对后，登录手机应用即可打开它。取消配对会移除这项关联。

完整指南请查看代码仓库中的[入门指南](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md)。
