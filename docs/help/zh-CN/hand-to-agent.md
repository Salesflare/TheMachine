---
title: 转交给Claude Code或Codex
area: cards
summary: 将编程待办转交给Claude Code或Codex，结果会返回到待办中。
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 2eca25792460cc5d
---
## 转交待办

1. 在待办中打开**…**，然后点击**转交…**，选择**Codex**或**Claude Code**。这里只会显示已设置的工具。
2. 查看摘要和它会获取的内容，可以添加备注，然后点击**转交**。点击**查看完整任务**可查看完整说明。

待办会先显示**正在处理…**，随后显示结果，并提供**它做了什么**和**显示更改**。点击**要求修改**，即可让它修改内容。打开**…**并点击**转交…**，即可重新开始。点击**隐藏**可收起结果。卡住的待办转交后，任务运行期间会显示**正在处理…**，而不是**卡住**。

任务不会代你发送任何内容。如果任务需要你发布或部署，点击待办中的**执行**即可完成这一步。它写好的回复会保留为草稿，需要你自己发送。

## 在Codex应用中

- 任务完成后，点击**在Codex中打开**，即可在Codex应用中打开该任务的对话。
- 点击**要求修改**会在同一个Codex对话中继续操作，待办也会同步更新。
- 如果智能体重写了草稿，也可以更新与草稿不再相符的描述。你仍需自己阅读并发送草稿。
- 任务在30分钟没有进展后会停止，或最多运行6小时。重启不会让它停止。

## 设置

在**设置**的**模型**中，找到**Codex和Claude Code**：

- **Codex**：选择运行位置。在你的Machine或你的电脑上运行，无需在这里进行其他设置；点击**更改**可打开设置页面。
- **Codex云端**：填写Codex提供的环境ID，也可以选择要从哪个**分支**开始。
- **Claude Code**：填写Claude Code会话的链接。

Claude会通过The Machine连接器发回结果。在claude.ai中添加一次即可：依次打开“设置”>“连接器”>“添加自定义连接器”，并填写会话下方显示的地址。

## Codex的运行位置

如果使用托管版Machine，请在设置页面的“随时添加更多”>“Codex”中选择运行位置：

- **在你的Machine上**（默认）：点击**连接Codex**，然后输入它在OpenAI上显示的设置码。它使用与你的模型相同的ChatGPT套餐，任务会在你的Machine上运行。无需使用终端。如果登录的是同一个ChatGPT账号，你的Machine还可以查看并使用你的用量限额重置信息。
- **其他方式**，**在我的电脑上**：任务会在你自己的电脑上运行，并使用该电脑上登录的Codex。数据会加密传输，且仅供这台电脑使用。在电脑上安装The Machine，在账号页面完成配对，运行`codex login`并保持The Machine运行。结果会返回到待办中。电脑关机时，任务会等待。
- **其他方式**，**Codex云端**：任务会在OpenAI的云端运行。点击**连接Codex**。它使用与你的模型相同的ChatGPT套餐，OpenAI还会要求你输入一个用于Codex的设置码。然后在设置中输入Codex云端环境。

也可以从控制面板登录：依次点击**连接**>**代码**>**Codex**，然后点击**复制代码并打开OpenAI**。自托管的Machine会自行完成同样的登录。

在托管版Machine上，连接GitHub或Codex后，设置中会显示**Codex和Claude Code**。开发者可以查看[智能体指南](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md)。
