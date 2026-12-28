---
title: 设置
area: settings
summary: 了解各项设置的位置，从浅色模式到安全和账号设置。
covers: settings:general
code: dashboard.html
order: 1
translated: 5e07aafff603877a
---
点击顶部的齿轮图标，打开**设置**。其中包括以下标签页：

- **账号**：顶部有**你的地址**（会被视为你本人的地址）和**退出登录**。托管版Machine还会显示你的套餐、账单、备份、Fleet、好友、登录和数据设置，页面最底部有**取消套餐**和**删除账号**。如果Machine运行在你自己的电脑上，并且已配对Network，则会显示你的Fleet、用户名、好友和登录信息，每项都有一个链接，可打开账号的对应部分（在该处登录），页面底部有**删除账号**。尚未配对时，顶部会显示**加入Network**。请参阅[套餐与账单](plans-and-billing.md)。
- **常规**：语言和地区、此设备、语音输入、你的Machine使用的浏览器、Fleet、导出和导入，以及Machine运行的版本。如果没有“账号”标签页，**加入Network**会显示在末尾。
- **安全**：标准或谨慎模式。请参阅[安全级别](security-levels.md)。开启支持访问权限时，也会显示**支持访问权限**，请参阅[联系支持团队](get-support.md#support-access)。
- **动态**：The Machine为你执行的所有操作，按时间从新到旧排列。请参阅[动态](activity.md)。
- **通知**：你会在何处收到哪些通知，以及你的工作时间。请参阅[通知](notifications.md)和[工作时间](work-hours.md)。
- **写作**：签名和写作方式。请参阅[写作](writing.md)。
- **应用**：The Machine的手机和电脑应用，然后是你连接的Claude、ChatGPT和其他AI，以及它们各自可以执行的操作。在电脑上，这里会列出适用于Windows、Mac和Linux的桌面应用，Windows和Linux应用旁有**下载**，Mac应用旁有**Mac App Store**，并标明哪一个适用于**这台电脑**。请参阅[手机应用](mobile-app.md)、[桌面应用](desktop-app.md)和[连接其他AI](ai-connections.md)。
- **模型**：为你阅读和撰写内容的AI，以及它的限制。请参阅[模型](model.md)。这里也有**Codex和Claude Code**，请参阅[转交给Claude Code或Codex](hand-to-agent.md)。下方还有**按含义搜索**。

没有可显示内容的标签页会隐藏。

## 常规

- **语言和地区**：**地区**决定日期、时间和数字的显示方式（Oct 24或24 Oct）。**时间格式**可选择12小时制（2:05 PM）或24小时制（14:05）。待办、Telegram、摘要和Fleet消息都会采用这两项设置。托管版Machine会使用你注册时选择的时区。
- **语言**：English、Nederlands、Français、Deutsch、Español、Italiano、Português (Brasil)、简体中文、日本語、한국어或Русский。默认使用浏览器的语言。选择语言后，控制面板、帮助、通知、Telegram、每周回顾以及你的Machine撰写的待办会立即切换语言。旧内容会保留原样。队友收到的Fleet和Family问题会使用各自的语言，发给其他人的草稿则会使用对应对话的语言。
- **此设备**：仅针对当前浏览器或手机的**安装应用**、**通知**和**发送测试**，以及**浅色模式**。请参阅[安装应用并开启通知](phone-app.md)。在[Omarchy](omarchy.md)上还会显示**Omarchy主题**。从12月中旬到1月初，可以通过**节日装扮**关闭雪景和机器人帽子。
- **语音输入**：语音如何转换为文字，以及实时对话的声音。请参阅[语音输入](voice-input.md)和[实时对话](talk-live.md)。
- **打开Machine的浏览器 ↗**：你的Machine浏览LinkedIn等网站时使用的浏览器。
- **Fleet规则**：请参阅[分享规则](sharing-rules.md)。
- **导出**：
  - **全部**：将你的Machine掌握的所有信息保存到一个加密文件中，以便迁移或留存；也可以通过**导入**导入文件。请参阅[迁移到另一台电脑](moving.md)。
  - **给另一个AI的知识**：将你的Machine学到的内容保存为任何AI都能读取的文件。请参阅[给另一个AI的知识](knowledge-export.md)。

## 版本

你的Machine当前运行的版本。更新会自动安装。托管版Machine有新版本时，点击**立即更新**即可马上安装。安装需要几分钟，你的数据会保留。点击**源代码**可查看当前运行版本的代码。

在你自己的电脑上，定时任务会在Linux、Windows和macOS上安装每个新的签名版本。如果更新失败或落后超过一周，系统会创建一条待办提醒你。请参阅[在自己的电脑上运行](self-hosted-setup.md)。

## 按含义搜索

在**设置**的**模型**中。它会根据邮件、消息和笔记的内容搜索，而不只是匹配其中的词语。托管版Machine会在本机运行一个小型AI来完成搜索，不会向任何地方发送数据。内存达到8 GB时，此功能会自动开启。内存为4 GB时，可以通过开关开启。它会占用大约半GB内存，因此Machine繁忙时可能会变慢。关闭此功能后，待办准备过程仍会按词语查找相关消息。

在你自己的电脑上，这项设置位于`embeddings`的`config.json`区块。更改后请重启Machine。

## 在这台Machine上

如果你的Machine运行在自己的电脑上，有些操作会在终端中完成：

- 设置文件`config.json`：所有设置都集中在一处。更改后请重启Machine。
- `assistant connect`：添加数据源，例如`assistant connect gmail`或`assistant connect outlook`。
- `assistant telegram on`或`off`：Telegram消息。请参阅[Telegram](telegram.md)。
- `assistant doctor`：检查所有内容，并为每个问题输出修复方法。在The Machine自己的引擎运行期间，它也会报告处理量、失败情况，以及你使用OpenClaw时OpenClaw的处理情况，这些信息只以数字显示。

## 你的地址

这里会列出Machine找到的所有你的地址：你的账号、Gmail或Outlook别名、日历、Slack和Intercom个人资料。来自这些地址的邮件和会议都会被视为你的内容。不是你的地址，请点击**移除**。

info@或Google群组等共享地址本身不会被视为你的地址。Machine不确定的地址会列在**可能是你的**下方。选择一项：

- **只有我来回复**：此地址会被视为你的地址。发往此地址的邮件可能会变成你的待办。
- **团队负责：其他人也会回复**：此地址不属于你。只发给此地址的邮件不会为你创建待办或草稿，但仍会补充到Graph中。
- **不是我的**：此地址不会被视为你的地址。

根据今天由谁回复来选择。support@这类团队收件箱属于团队。partnerships@这类只有你回复的地址则属于你。如果其他人也开始回复，请切换选项。

之后可以点击该地址所在行的**更改**来切换选项。你自己的登录地址始终属于你。

### 你公司的域名

你自己的地址所用的域名会被视为你公司的域名。如果你还会使用其他域名，例如除了acme.com还会使用acme.co，请在**你公司的域名**下输入，然后点击**添加**。

这些域名下的人会被视为同事，而不是客户：他们的对话不会进入Team Graph，也不会为他们创建组织。点击**移除**即可删除域名。gmail.com等免费邮箱域名无法添加。

如果Gmail确认你可以使用自己的别名发信，该别名也可以作为草稿的**发件人**。请参阅[Gmail](gmail.md#what-it-can-send)。
