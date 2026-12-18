---
title: 设置
area: settings
summary: 了解各项设置的位置，从浅色模式到安全和账号设置。
covers: settings:general
code: dashboard.html
order: 1
translated: 25c91cae69b14b0e
---
点击顶部的齿轮，打开**设置**。其中的标签页包括：

- **账号**：顶部显示**你的地址**（会被视为你的地址）和**退出登录**。托管版Machine还会显示你的套餐、账单、备份、Fleet、好友、登录和数据设置，底部有**取消套餐**和**删除账号**。在你自己的电脑上运行并已与Network配对的Machine中，会显示你的Fleet、用户名、好友和登录设置，每项都带有链接，可打开账号的对应部分（并在那里登录），底部还有**删除账号**。尚未配对时，顶部会显示**加入Network**。请参阅[套餐与账单](plans-and-billing.md)。
- **常规**：语言和地区、此设备、语音输入、你的Machine使用的浏览器、你的Fleet、导出和导入，以及Machine当前运行的版本。如果没有“账号”标签页，**加入Network**会显示在最后。
- **安全**：标准或谨慎。请参阅[安全级别](security-levels.md)。启用**支持访问权限**时也会显示此项，请参阅[联系支持团队](get-support.md#support-access)。
- **动态**：The Machine为你完成的所有操作，按时间从新到旧排列。请参阅[动态](activity.md)。
- **通知**：通知会发送到哪里，以及你的工作时间。请参阅[通知](notifications.md)和[工作时间](work-hours.md)。
- **写作**：签名和写作方式。请参阅[写作](writing.md)。
- **应用**：The Machine的手机和电脑应用，以及你连接的Claude、ChatGPT和其他AI，还有它们各自可以执行的操作。在电脑上，这里会列出适用于Windows、Mac和Linux的桌面应用；Windows和Linux应用旁有**下载**，Mac应用旁有**Mac App Store**，并会标出适用于**这台电脑**的应用。请参阅[移动应用](mobile-app.md)、[桌面应用](desktop-app.md)和[连接其他AI](ai-connections.md)。
- **模型**：为你读取内容和起草内容的AI，以及它的限制。请参阅[模型](model.md)。这里还会显示**Codex和Claude Code**，请参阅[将待办转交给Claude Code或Codex](hand-to-agent.md)。下方还有**按含义搜索**。

没有可显示内容的标签页会隐藏。

## 常规

- **语言和地区**：**地区**决定日期、时间和数字的显示方式（Oct 24或24 Oct）。**时间格式**可选择12小时制（2:05 PM）或24小时制（14:05）。待办、Telegram、摘要和Fleet消息都会遵循这两项设置。托管版Machine会使用你注册时选择的时区。
- **语言**：可选English、Nederlands、Français、Deutsch、Español、Italiano、Português (Brasil)、简体中文、日本語、한국어或Русский。默认使用浏览器的语言。选择语言后，控制面板、帮助、通知、Telegram、每周回顾，以及你的Machine写出的待办都会立即切换语言。旧内容会保持原样。队友会用自己的语言收到Fleet和Family问题，发给其他人的草稿则会使用对应对话的语言。
- **此设备**：可为当前浏览器或手机设置**安装应用**、**通知**（含**发送测试**）和**浅色模式**。请参阅[安装应用并开启通知](phone-app.md)。使用[Omarchy](omarchy.md)时，还会显示**Omarchy主题**。从12月中旬到1月初，**节日装扮**可关闭雪景和机器人帽子。
- **语音输入**：设置语音转文字的方式，以及实时对话中的语音。请参阅[语音输入](voice-input.md)和[实时语音对话](talk-live.md)。
- **打开Machine的浏览器 ↗**：你的Machine用于访问LinkedIn等网站的浏览器。
- **Fleet规则**：请参阅[分享规则](sharing-rules.md)。
- **导出**：
  - **全部**：将你的Machine掌握的所有内容导出到一个加密文件，用于迁移或保存；也可以通过**导入**导入文件。请参阅[迁移到另一台电脑](moving.md)。
  - **给另一个AI的知识**：将你的Machine学到的内容导出为任何AI都能读取的文件。请参阅[给另一个AI的知识](knowledge-export.md)。

## 版本

你的Machine当前运行的版本。更新会自动安装。托管版Machine有新版本可用时，点击**立即更新**即可安装。安装需要几分钟，你的数据会保留。

在你自己的电脑上，夜间任务会在Linux、Windows和macOS上安装每个经过签名的新版本。如果更新失败或落后超过一周，待办会通知你。请参阅[在自己的电脑上运行](self-hosted-setup.md)。

## 按含义搜索

在**设置**的**模型**中。它会根据邮件、消息和笔记的含义搜索，而不只是匹配其中的字词。托管版Machine会在Machine本地使用一个小型AI完成搜索，不会将任何内容发送到其他地方。内存达到8 GB时，此功能会自动开启。内存为4 GB时，可通过开关开启。此功能大约会占用半个GB内存，因此Machine繁忙时可能会变慢。关闭此功能后，待办准备过程仍会按字词查找相关消息。

在你自己的电脑上，此功能位于`embeddings`块的`config.json`中。更改后请重启Machine。

## 在这台Machine上

如果你的Machine在自己的电脑上运行，有些操作会在终端中完成：

- 设置文件`config.json`：所有设置都集中在一处。更改后请重启Machine。
- `assistant connect`：添加数据源，例如`assistant connect gmail`或`assistant connect outlook`。
- `assistant telegram on`或`off`：Telegram消息。请参阅[Telegram](telegram.md)。
- `assistant doctor`：检查所有内容，并为每个问题输出修复方法。

## 你的地址

Machine找到的所有你的地址：你的账号、Gmail或Outlook别名、日历，以及Slack和Intercom个人资料。来自这些地址的邮件和会议都会被视为你的。若某个地址不属于你，请点击**移除**。

共享地址（例如info@或Google Group）不会自动被视为你的地址。Machine无法确定归属的地址会显示在**可能是你的**下方。请选择一项：

- **只有我来回复**：此地址会被视为你的。发到这里的邮件可能会成为你的待办。
- **团队负责：其他人也会回复**：此地址不属于你。只发到此地址的邮件不会为你创建待办或草稿，但仍会补充Graph信息。
- **不是我的**：此地址不会被视为你的。

根据目前由谁回复来选择。像support@这样的团队收件箱属于团队。像partnerships@这样只有你回复的地址则属于你。如果其他人也开始回复，请更改设置。

之后可点击该地址所在行的**更改**来切换设置。你自己的登录地址始终属于你。

### 你公司的域名

你自己的地址所用的域名会被视为你公司的域名。如果你还会使用其他域名，例如除了acme.com还会使用acme.co，请在**你公司的域名**下方输入，并点击**添加**。

这些域名下的联系人会被视为同事，而不是客户：相关对话不会进入Team Graph，也不会为其创建组织。点击**移除**即可删除域名。不能添加gmail.com等免费邮箱域名。

如果Gmail确认你可以使用某个别名发信，你也可以用自己的Gmail别名作为草稿的**发件人**。请参阅[Gmail](gmail.md#what-it-can-send)。
