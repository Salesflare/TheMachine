---
title: 设置
area: settings
summary: 了解各项设置的位置，从浅色模式到安全和账号设置。
covers: settings:general
code: dashboard.html
order: 1
translated: 67bbd4f54042fb32
---
点击顶部的齿轮图标打开**设置**。其中包含以下标签页：

- **账号**：顶部显示**你的地址**（会被视为你的地址）和**退出登录**。托管版Machine还会显示套餐、账单、Fleet、好友、登录信息和数据，底部有**取消套餐**和**删除账号**。在自己的电脑上运行并已配对Network的Machine，会显示Fleet、用户名、好友和登录信息，每项都有链接，可打开账号对应页面（并在该页面登录），底部有**删除账号**。尚未配对时，顶部会显示**加入Network**。请参阅[套餐和账单](plans-and-billing.md)。
- **常规**：语言和地区、此设备、语音输入、你的Machine的浏览器、Fleet、导出和导入，以及当前运行的版本。如果没有“账号”标签页，**加入Network**会显示在末尾。
- **安全**：标准或谨慎。请参阅[安全级别](security-levels.md)。启用期间还会显示**支持访问权限**：请参阅[联系支持团队](get-support.md#support-access)。
- **动态**：The Machine为你完成的所有操作，按时间从新到旧排列。请参阅[动态](activity.md)。
- **通知**：通知发送到哪里，以及你的工作时间。请参阅[通知](notifications.md)和[工作时间](work-hours.md)。
- **写作**：签名和你的写作方式。请参阅[写作](writing.md)。
- **技能**：你的Machine会遵循的操作指南。请参阅[技能](skills.md)。
- **应用**：The Machine的手机和电脑应用，然后是你连接的Claude、ChatGPT等AI，以及每个应用可以执行的操作。在电脑上，这里会列出Windows、Mac和Linux版桌面应用，Windows和Linux版提供**下载**，Mac版提供**Mac App Store**，并标明适用于**这台电脑**的版本。请参阅[移动应用](mobile-app.md)、[桌面应用](desktop-app.md)和[连接其他AI](ai-connections.md)。
- **模型**：为你读取和撰写内容的AI，以及它的限制。请参阅[模型](model.md)。此外还有**Codex和Claude Code**：请参阅[将待办转交给Claude Code或Codex](hand-to-agent.md)，以及下方的**按含义搜索**。

没有内容可显示的标签页会隐藏。

## 常规

- **语言和地区**：**地区**决定日期、时间和数字的显示方式（Oct 24或24 Oct）。**时间格式**可选择12小时制（2:05 PM）或24小时制（14:05）。待办、Telegram、摘要和Fleet消息都会遵循这两项设置。托管版Machine会使用注册时选择的时区。
- **语言**：English、Nederlands、Français、Deutsch、Español、Italiano、Português (Brasil)、简体中文、日本語、한국어或Русский。默认使用浏览器的语言。选择语言后，控制面板、帮助、通知、Telegram、每周回顾和你的Machine撰写的待办会立即切换。之前的文本保持原样。队友收到的Fleet和Family问题会使用各自的语言，而发给其他人的草稿会使用对应对话的语言。
- **此设备**：**安装应用**、带有**发送测试**选项的**通知**，以及**浅色模式**，这些设置仅适用于当前浏览器或手机。请参阅[安装应用并开启通知](phone-app.md)。使用[Omarchy](omarchy.md)时，还会显示**Omarchy主题**。
- **语音输入**：了解语音如何转换为文字，以及Talk live使用的声音。请参阅[语音输入](voice-input.md)和[实时语音对话](talk-live.md)。
- **打开Machine的浏览器 ↗**：你的Machine访问LinkedIn等网站时使用的浏览器。
- **Fleet规则**：请参阅[分享规则](sharing-rules.md)。
- **导出**：
  - **全部**：将你的Machine知道的所有内容导出到一个加密文件，方便迁移或保存；使用**导入**可导入文件。请参阅[迁移到另一台电脑](moving.md)。
  - **给另一个AI的知识**：将你的Machine学到的内容导出为任何AI都能读取的文件。请参阅[给另一个AI的知识](knowledge-export.md)。

## 版本

你的Machine当前运行的版本。更新会自动安装。托管版Machine有新版本可用时，点击**立即更新**即可安装。安装需要几分钟，你的数据会保留。

在自己的电脑上，计划任务会在Linux、Windows和macOS上安装每个新签名版本。如果更新失败或落后一个星期，系统会创建一条待办提醒。请参阅[在自己的电脑上运行](self-hosted-setup.md)。

## 按含义搜索

在**设置**的**模型**中。它能根据邮件、消息和便笺的含义搜索内容，而不只是匹配文字。托管版Machine会在本机使用小型AI进行搜索，不会向任何地方发送数据。内存达到8 GB时会自动启用。内存为4 GB时，可通过开关启用。它会占用大约半个GB的内存，因此Machine繁忙时可能会变慢。关闭后，待办的准备工作仍会通过文字查找相关消息。

在自己的电脑上，它是`embeddings`中的`config.json`区块。更改后请重启Machine。

## 在这台Machine上

如果你的Machine在自己的电脑上运行，有几项操作会在终端中完成：

- 设置文件`config.json`：所有设置都集中在这里。更改后请重启Machine。
- `assistant connect`：添加来源，例如`assistant connect gmail`或`assistant connect outlook`。
- `assistant telegram on`或`off`：Telegram上的消息。请参阅[Telegram](telegram.md)。
- `assistant doctor`：检查所有内容，并为每个问题输出修复方法。

## 你的地址

这里会列出Machine找到的所有你的地址：你的账号、Gmail或Outlook别名、日历，以及Slack和Intercom个人资料。来自这些地址的邮件和会议都会被视为与你有关。不是你的地址，请点击**移除**。

info@或Google群组等共享地址不会自动被视为你的地址。Machine不确定的地址会列在**可能是你的**下方。请选择一项：

- **只有我来回复**：将其视为你的地址。发到这里的邮件可能会变成你的待办。
- **团队负责：其他人也会回复**：这不是你的地址。只发到这里的邮件不会为你创建待办或草稿，但仍会填充Graph。
- **不是我的**：不将其视为你的地址。

根据今天由谁回复来选择。support@这类团队收件箱属于团队。partnerships@这类只有你回复的地址则属于你。其他人也开始回复后，请更改设置。

稍后可点击对应行上的**更改**来切换选项。你自己的登录地址始终属于你。

### 你公司的域名

你自己的地址所用的域名会被视为你公司的域名。如果你还会使用其他域名，例如除了acme.com还会使用acme.co，请在**你公司的域名**下方输入，然后点击**添加**。

这些域名下的人会被视为同事，而不是客户：他们的对话不会出现在Team Graph中，也不会为他们创建组织。点击**移除**可将域名删除。不能添加gmail.com等免费邮箱域名。

如果Gmail确认你可以使用自己的别名发送邮件，这个别名也可以作为草稿的**发件人**。请参阅[Gmail](gmail.md#what-it-can-send)。
