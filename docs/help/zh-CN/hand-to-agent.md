---
title: 将任务转交给Claude Code或Codex
area: cards
summary: 将编码待办转交给Claude Code或Codex，结果会返回到待办中。
covers: hand-to-agent
code: agent_jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: bc2ecc7591ba9489
---
## 转交待办

1. 在待办中打开**…**，然后点击**转交…**，再选择**Codex**或**Claude Code**。这里只会显示已设置的工具。
2. 查看摘要和它将获得的内容，可以添加备注，然后点击**转交**。点击**查看完整任务**可以查看完整说明。

待办会先显示正在处理，之后显示结果，并附上**它做了什么**和**显示更改**。点击**要求修改**可以告诉它需要修改的内容。在**…**中点击**转交…**可以重新开始。点击**隐藏**可以收起结果。转交一个已卡住的待办后，任务运行期间会显示**正在处理…**，而不是**卡住**。

任务不会代你发送任何内容。如果任务需要你发布或部署，点击待办上的**执行**即可完成该步骤。它撰写的回复会保留为草稿，由你自行发送。

## 在Codex应用中

- 任务完成后，点击**在Codex中打开**，即可在Codex应用中打开该任务的对话。
- 点击**要求修改**会在同一个Codex对话中继续操作，待办也会跟进。
- 如果代理重写了草稿，也可以更新与草稿不再相符的描述。草稿仍由你自行阅读并发送。
- 任务在30分钟没有进展后会停止，最长运行时间为6小时。重启不会让任务停止。

## 设置

在**设置**的**模型**中，找到**Codex和Claude Code**：

- **Codex**：选择任务的运行位置。在你的Machine或你的电脑上运行时，无需在这里进行其他设置；点击**更改**可打开设置页面。
- **Codex云端**：填写Codex提供的环境ID，也可以选择一个**分支**作为起点。
- **Claude Code**：填写Claude Code会话的链接。

Claude会通过The Machine连接器返回结果。在claude.ai的“设置”>“连接器”>“添加自定义连接器”中添加一次连接器，并填写会话下方显示的地址。

## Codex的运行位置

如果使用托管版Machine，请在设置页面的**随时添加更多**下选择**Codex**：

- **你的Machine**（默认）：点击**连接Codex**，然后输入OpenAI显示的设置码。它使用与你的模型相同的ChatGPT套餐，任务会在你的Machine上运行。无需使用终端。如果登录的是同一个ChatGPT账号，你的Machine还可以查看并使用你的用量限额重置时间。
- **其他方式**、**在我的电脑上**：任务会在你自己的电脑上运行，并使用已在该电脑上登录的Codex。数据经过加密传输，且仅适用于这台电脑。在电脑上安装The Machine，在“账号”页面配对，运行`codex login`，并保持The Machine运行。结果会返回到待办中。电脑关机时，任务会等待。
- **其他方式**、**Codex云端**：任务会在OpenAI云端运行。点击**连接Codex**。它使用与你的模型相同的ChatGPT套餐，OpenAI还会要求输入另一个Codex设置码。然后在“设置”中输入Codex云端环境。

也可以从控制台登录：点击**连接**、**代码**、**Codex**，然后点击**复制代码并打开OpenAI**。自托管的Machine会自行完成同样的登录流程。

在托管版Machine上，连接GitHub或Codex后，“设置”中会显示**Codex和Claude Code**。开发者可以查看[代理指南](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md)。
