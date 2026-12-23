---
title: 设置
area: settings
summary: 查看各项设置的位置，从浅色模式到安全设置和账号设置。
covers: settings:general
code: dashboard.html
order: 1
translated: 849b22af0209212d
---
点击顶部的齿轮，打开**设置**。其中包含以下标签页：

- **账号**：顶部显示**你的地址**（被视为你的地址）和**退出登录**。托管版Machine还会显示你的套餐、账单、备份、Fleet、好友、登录信息和数据，底部有**取消套餐**和**删除账号**。在你自己的电脑上运行并已配对Network的Machine，会显示你的Fleet、用户名、好友和登录信息，每项都带有一个链接，可打开账号中的相应页面（并在该页面登录），底部有**删除账号**。尚未配对时，顶部会显示**加入Network**。请参阅[套餐与账单](plans-and-billing.md)。
- **常规**：语言和地区、此设备、语音输入、你的Machine使用的浏览器、你的Fleet、导出和导入，以及当前运行的版本。如果没有“账号”标签页，**加入Network**会显示在末尾。
- **安全**：标准或谨慎模式。请参阅[安全级别](security-levels.md)。启用时还会显示**支持访问权限**：请参阅[联系支持团队](get-support.md#support-access)。
- **动态**：The Machine为你执行的所有操作，按时间从近到远排列。请参阅[动态](activity.md)。
- **通知**：通知会送达哪些地方，以及你的工作时间。请参阅[通知](notifications.md)和[工作时间](work-hours.md)。
- **写作**：签名和写作风格。请参阅[写作](writing.md)。
- **应用**：The Machine的手机和电脑应用，以及你已连接的Claude、ChatGPT等AI，还有每个应用可以执行的操作。在电脑上，这里会列出适用于Windows、Mac和Linux的桌面应用，提供Windows和Linux版的**下载**入口，以及Mac版的**Mac App Store**入口，并标出适用于**这台电脑**的应用。请参阅[手机应用](mobile-app.md)、[桌面应用](desktop-app.md)和[连接其他AI](ai-connections.md)。
- **模型**：为你阅读和起草内容的AI，以及它的限制。请参阅[模型](model.md)。这里还会显示**Codex和Claude Code**：请参阅[将待办转交给Claude Code或Codex](hand-to-agent.md)。下方还有**按含义搜索**。

没有内容可显示的标签页会隐藏。

## 常规

- **语言和地区**：**地区**决定日期、时间和数字的显示方式（Oct 24或24 Oct）。**时间格式**可选择12小时制（2:05 PM）或24小时制（14:05）。待办、Telegram、摘要和Fleet消息都会遵循这两项设置。托管版Machine会采用注册时选择的时区。
- **语言**：English、Nederlands、Français、Deutsch、Español、Italiano、Português (Brasil)、简体中文、日本語、한국어或Русский。默认使用浏览器的语言。选择语言后，控制面板、帮助、通知、Telegram、每周回顾和你的Machine撰写的待办会立即切换语言。较早的文字会保留原样。队友会用自己的语言收到Fleet和Family问题，发给其他人的草稿则会沿用对话的语言。
- **此设备**：仅适用于当前浏览器或手机的**安装应用**、带有**发送测试**选项的**通知**，以及**浅色模式**。请参阅[安装应用并开启通知](phone-app.md)。使用[Omarchy](omarchy.md)时，还会显示**Omarchy主题**。从12月中旬到1月初，**节日装扮**可以关闭雪景和机器人帽子。
- **语音输入**：设置语音转文字的方式，以及实时对话的语音。请参阅[语音输入](voice-input.md)和[实时语音对话](talk-live.md)。
- **打开Machine的浏览器 ↗**：你的Machine用于访问LinkedIn等网站的浏览器。
- **Fleet规则**：请参阅[分享规则](sharing-rules.md)。
- **导出**：
  - **全部**：将你的Machine掌握的所有内容导出为一个加密文件，方便迁移或保存；也可以使用**导入**导入文件。请参阅[迁移到另一台电脑](moving.md)。
  - **给另一个AI的知识**：将你的Machine学到的内容导出为其他AI都能读取的文件。请参阅[给另一个AI的知识](knowledge-export.md)。

## 版本

你的Machine当前运行的版本。更新会自动安装。托管版Machine有新版本可用时，点击**立即更新**即可马上安装。更新需要几分钟，你的数据会保留。点击**源代码**可查看当前运行版本的代码。

在你自己的电脑上，每晚都会运行一项任务，在Linux、Windows和macOS上安装每个新发布的签名版本。如果更新失败或延迟一周以上，系统会创建一条待办提醒你。请参阅[在自己的电脑上运行](self-hosted-setup.md)。

## 按含义搜索

在**设置**中的**模型**里。它会根据邮件、消息和笔记的含义来查找内容，而不只是匹配文字。托管版Machine会在本机使用一个小型AI进行搜索，不会向任何地方发送数据。内存达到8 GB时，此功能默认开启。内存为4 GB时，可通过开关开启。此功能会占用约半GB内存，因此Machine繁忙时可能会变慢。关闭后，待办准备工作仍会按文字查找相关消息。

在你自己的电脑上，它是`embeddings`中`config.json`的部分。修改后请重启Machine。

## 在这台Machine上

你的Machine在自己的电脑上运行时，有些操作会在终端中完成：

- 设置文件`config.json`：所有设置都集中在一处。修改后请重启Machine。
- `assistant connect`：添加数据源，例如`assistant connect gmail`或`assistant connect outlook`。
- `assistant telegram on`或`off`：Telegram上的消息。请参阅[Telegram](telegram.md)。
- `assistant doctor`：检查所有内容，并为每个问题打印出修复方法。

## 你的地址

这里列出Machine找到的所有你的地址：你的账号、Gmail或Outlook别名、日历，以及Slack和Intercom个人资料。来自这些地址的邮件和会议都会被视为与你有关。不是你的地址，可点击**移除**。

info@或Google群组等共享地址不会自动被视为你的地址。Machine无法确定的地址会列在**可能是你的**下方。请选择一项：

- **只有我来回复**：此地址会被视为你的地址。发到这里的邮件可能会成为你的待办。
- **团队负责：其他人也会回复**：此地址不属于你。只发到此地址的邮件不会为你创建待办或草稿，但仍会补充到Graph中。
- **不是我的**：此地址不会被视为你的地址。

根据目前由谁回复来选择。例如，support@这样的团队收件箱属于团队；partnerships@这样的地址如果只有你回复，就属于你。其他人也开始回复后，请更改设置。

之后可点击地址所在行的**更改**来切换设置。你自己的登录地址始终属于你。

### 你公司的域名

你自己的地址所用的域名会被视为公司域名。如果你也会使用其他域名，例如除了acme.com还会使用acme.co，请在**你公司的域名**下方输入，然后点击**添加**。

这些域名下的人员会被视为同事，而不是客户：他们的对话不会出现在Team Graph中，也不会为其创建组织。点击**移除**可删除域名。不能添加gmail.com等免费邮箱域名。

如果Gmail确认你可以使用某个别名发信，你也可以将自己的Gmail别名设为草稿的**发件人**。请参阅[Gmail](gmail.md#what-it-can-send)。
