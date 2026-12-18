---
title: 设置
area: settings
summary: 查看各项设置的位置，包括浅色模式、安全和账号设置。
covers: settings:general
code: dashboard.html
order: 1
translated: 36a8792ad525d549
---
点击顶部的齿轮图标，打开**设置**。其中包含以下标签页：

- **账号**：顶部有**你的地址**（被视为你的地址）和**退出登录**。托管版Machine还会显示你的套餐、账单、备份、Fleet、好友、登录信息和数据，最底部有**取消套餐**和**删除账号**。在自己的电脑上运行并已与Network配对的Machine，会显示你的Fleet、用户名、好友和登录信息，每项都有链接，可打开账号中的相应部分（并在那里登录）；底部有**删除账号**。尚未配对时，顶部会显示**加入Network**。请参阅[套餐与账单](plans-and-billing.md)。
- **常规**：语言和地区、此设备、语音输入、你的Machine的浏览器、你的Fleet、导出和导入，以及Machine运行的版本。没有“账号”标签页时，**加入Network**会显示在最后。
- **安全**：标准或谨慎。请参阅[安全级别](security-levels.md)。开启**支持访问权限**时也会显示此项，请参阅[联系支持团队](get-support.md#support-access)。
- **动态**：The Machine为你做过的所有事，按时间从新到旧排列。请参阅[动态](activity.md)。
- **通知**：你会在哪里收到哪些通知，以及你的工作时间。请参阅[通知](notifications.md)和[工作时间](work-hours.md)。
- **写作**：签名和你的写作风格。请参阅[写作](writing.md)。
- **技能**：你的Machine会遵循的操作指南。请参阅[技能](skills.md)。
- **应用**：The Machine的手机和电脑应用，然后是你已连接的Claude、ChatGPT和其他AI，以及它们可以执行的操作。在电脑上，这里会列出Windows、Mac和Linux版桌面应用，Windows和Linux版提供**下载**，Mac版提供**Mac App Store**，并标明适用于**这台电脑**的应用。请参阅[移动应用](mobile-app.md)、[桌面应用](desktop-app.md)和[连接其他AI](ai-connections.md)。
- **模型**：为你读取和起草内容的AI，以及它的限制。请参阅[模型](model.md)。这里也有**Codex和Claude Code**，请参阅[将待办转交给Claude Code或Codex](hand-to-agent.md)。以及下方的**按含义搜索**。

没有内容可显示的标签页会隐藏。

## 常规

- **语言和地区**：**地区**决定日期、时间和数字的显示方式（Oct 24或24 Oct）。**时间格式**可选择12小时制（2:05 PM）或24小时制（14:05）。待办、Telegram、摘要和Fleet消息都会遵循这两项设置。托管版Machine会使用你注册时选择的时区。
- **语言**：English、Nederlands、Français、Deutsch、Español、Italiano、Português (Brasil)、简体中文、日本語、한국어或Русский。默认使用浏览器的语言。更改语言后，控制面板、帮助、通知、Telegram、每周回顾，以及你的Machine撰写的待办都会立即切换语言。旧内容保持原样。队友会用自己的语言收到Fleet和Family问题，发给其他人的草稿则会使用对话中的语言。
- **此设备**：仅适用于当前浏览器或手机的**安装应用**、带有**发送测试**选项的**通知**，以及**浅色模式**。请参阅[安装应用并开启通知](phone-app.md)。使用[Omarchy](omarchy.md)时，还会显示**Omarchy主题**。从12月中旬到1月初，**节日装扮**可以关闭雪景和机器人的帽子。
- **语音输入**：设置如何将语音转换为文字，以及实时对话的声音。请参阅[语音输入](voice-input.md)和[实时语音对话](talk-live.md)。
- **打开Machine的浏览器 ↗**：你的Machine用于访问LinkedIn等网站的浏览器。
- **Fleet规则**：请参阅[分享规则](sharing-rules.md)。
- **导出**：
  - **全部**：将你的Machine掌握的所有信息导出到一个加密文件中，以便迁移或留存；也可以通过**导入**导入文件。请参阅[迁移到另一台电脑](moving.md)。
  - **给另一个AI的知识**：你的Machine学到的内容，会导出为任何AI都能读取的文件。请参阅[给另一个AI的知识](knowledge-export.md)。

## 版本

你的Machine当前运行的版本。更新会自动安装。托管版Machine有新版本可用时，点击**立即更新**即可马上安装。更新需要几分钟，你的数据会保留。

在自己的电脑上，夜间任务会在Linux、Windows和macOS上安装每个新的签名版本。如果更新失败或延迟一周以上，你会收到待办提醒。请参阅[在自己的电脑上运行](self-hosted-setup.md)。

## 按含义搜索

在**设置**的**模型**中设置。它会根据邮件、消息和笔记的内容来查找，而不只是匹配字词。托管版Machine会在本机通过一个小型AI完成搜索，不会向外发送任何内容。内存达到8 GB时，此功能会自动开启。内存为4 GB时，可以通过开关开启。它大约会占用半个GB内存，因此Machine繁忙时可能会变慢。关闭后，待办准备过程仍会按字词查找相关消息。

在自己的电脑上，此功能对应`embeddings`块，位于`config.json`中。更改后请重启Machine。

## 在这台Machine上

如果你的Machine在自己的电脑上运行，有些操作会在电脑的终端中完成：

- 设置文件`config.json`：所有设置都集中在一处。更改后请重启Machine。
- `assistant connect`：添加来源，例如`assistant connect gmail`或`assistant connect outlook`。
- `assistant telegram on`或`off`：Telegram上的消息。请参阅[Telegram](telegram.md)。
- `assistant doctor`：检查所有内容，并为每个问题输出修复方法。

## 你的地址

这里会列出Machine找到的所有属于你的地址：你的账号、Gmail或Outlook别名、日历，以及Slack和Intercom个人资料。来自其中任何地址的邮件和会议都会被视为与你有关。对于不属于你的地址，点击**移除**。

共享地址（如info@或Google Group）不会自动被视为你的地址。Machine不确定的地址会列在**可能是你的**下。你可以选择：

- **只有我来回复**：此地址会被视为你的地址。发到这里的邮件可能会成为你的待办。
- **团队负责：其他人也会回复**：此地址不属于你。只发到此地址的邮件不会为你创建待办或草稿，但仍会补充Graph信息。
- **不是我的**：此地址不会被视为你的地址。

请根据目前由谁回复来选择。像support@这样的团队收件箱属于团队。像partnerships@这样只有你回复的地址属于你。其他人也开始回复后，再更改设置。

点击地址所在行的**更改**，之后可以切换设置。你自己的登录地址始终属于你。

### 你公司的域名

你自己的地址所用的域名会被视为你公司的域名。如果你还使用另一个域名，例如在acme.com之外也使用acme.co，可以在**你公司的域名**下输入，然后点击**添加**。

这些域名下的人会被视为同事，而不是客户：他们的对话不会出现在Team Graph中，也不会为其创建组织。点击**移除**即可删除域名。不能添加gmail.com等免费邮箱域名。

如果Gmail确认你可以使用自己的某个别名发信，该别名也可以作为草稿的**发件人**。请参阅[Gmail](gmail.md#what-it-can-send)。
