---
title: 在自己的电脑上选择AI
area: getting-started
summary: 在你自己运行的Machine上使用ChatGPT套餐、Claude套餐或API密钥。
covers: self-hosted
code: machine/engine/own_ai.py, machine/app/own_ai.py, dashboard/settings-own-ai.js
order: 3
translated: 4e92441e62c97326
---
在自己的电脑上运行且不使用OpenClaw时，可以在**设置**>**模型**中选择AI。在选好之前，控制面板会显示**选择你的AI**。

- **继续使用ChatGPT**：使用你的ChatGPT套餐。也开启**也适用于它自主完成的工作**：不开启的话，Machine不会为你检查或准备任何内容。
- **使用Claude**：通过你Machine所在电脑上的Claude Code使用Claude套餐。先在那台电脑上安装Claude Code并登录。
- **API密钥**：来自Anthropic、OpenAI、Google Gemini、Mistral或OpenRouter。选择提供商，粘贴密钥，然后点击**使用此密钥**。你的Machine使用多少，就向提供商支付多少费用。密钥会保留在那台电脑上，之后不会再显示。

你的Machine会先用一个简短问题测试新的选择。如果没有回复，它会说明原因，并继续使用之前的AI。

在终端中，`assistant ai`也能完成相同操作。
