---
title: 转交给Claude Code或Codex
area: cards
summary: 将编程待办发送给Claude Code或Codex。结果会返回到待办中。
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 5f67204b01ea6dce
---
## 转交待办

1. 在待办中打开**…**，然后点击**转交…**，再选择**Codex**或**Claude Code**。这里只会显示你已设置的工具。
2. 查看摘要和它会获取的内容，可以添加备注，然后点击**转交**。点击**查看完整任务**可查看完整任务说明。

待办会显示正在处理，随后显示结果，并提供**它做了什么**和**显示更改**。点击**要求修改**可告知它需要更改的内容。点击**…**中的**转交…**可重新开始。点击**隐藏**可收起结果。转交的卡住待办在任务运行期间会显示**正在处理…**，而不是**卡住**。

任务不会替你发送任何内容。需要你执行发布或部署步骤时，点击待办上的**执行**即可运行该步骤。它写好的回复会保留为草稿，由你亲自发送。

## 在Codex应用中

- 任务完成后，点击**在Codex中打开**即可在Codex应用中打开该任务的对话。
- 点击**要求修改**会在同一个Codex对话中继续，待办也会跟进。
- 任务在没有进展30分钟后会停止，最长运行时间为6小时。重启不会让任务停止。

## 设置

在“设置”>“模型”中，找到**Codex和Claude Code**：

- **Codex**：选择运行位置。在你的Machine或你的电脑上运行时，无需在这里进行其他设置；点击**更改**可打开设置页面。
- **Codex云端**：填写Codex提供的环境ID，还可以选择一个**分支**作为起点。
- **Claude Code**：填写Claude Code会话的链接。

Claude会通过The Machine连接器发回结果。在claude.ai中依次打开Settings、Connectors、Add custom connector，然后使用会话下方显示的地址添加一次即可。

## Codex的运行位置

如果使用托管的Machine，请在设置页面的**随时添加更多**>**Codex**中选择运行位置：

- **在你的Machine上**（默认）：点击**连接Codex**，然后输入OpenAI显示的设置码。它使用与你的模型相同的ChatGPT套餐，任务会在你的Machine上运行。无需使用终端。登录同一个ChatGPT账号后，你的Machine还可以查看并使用你的用量限额重置信息。
- **其他方式**>**在我的电脑上**：任务会在你自己的电脑上运行，并使用已在该电脑上登录的Codex。连接会加密，且仅用于这台电脑。在这台电脑上安装The Machine，在账号页面配对，运行`codex login`并保持The Machine运行。结果会返回到待办中。电脑关机时，任务会等待。
- **其他方式**>**Codex云端**：任务会在OpenAI云端运行。点击**连接Codex**。它使用与你的模型相同的ChatGPT套餐，OpenAI还会要求你输入另一个Codex验证码。然后在设置中填写Codex云端环境。

也可以从控制面板登录：“连接”>**代码**>**Codex**>**获取验证码**。自托管的Machine会自行完成相同的登录流程。

在托管的Machine上，连接GitHub或Codex后，设置中会显示**Codex和Claude Code**。开发者请参阅[代理指南](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md)。
