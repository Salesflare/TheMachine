---
title: ChatGPT
area: connections
summary: 使用ChatGPT登录，即可在你的ChatGPT套餐上运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## 适用场景

使用ChatGPT登录后，你的Machine会用它来阅读和起草内容，使用的是你自己的ChatGPT套餐。我们不会训练AI模型：请求会直接发送给OpenAI，并受你的账号和OpenAI条款约束。

## 登录

在托管的Machine上，前往设置页面并点击**使用ChatGPT登录**。之后退出了登录？点击**重新连接ChatGPT**。

**第1步。** 打开[ChatGPT安全设置](https://chatgpt.com/settings/security)。在页面底部，开启“允许使用设备设置码登录Codex、Excel、PowerPoint和Word”。如果已经开启，请转到第2步。找不到这个选项？你使用的是工作套餐，请参阅下文。

**第2步。** 点击**复制设置码并打开OpenAI**，然后在那里粘贴设置码。不想使用ChatGPT？点击**使用其他方式**。

等了大约一分钟还没反应？请在[ChatGPT安全设置](https://chatgpt.com/settings/security)中再次检查开关。如果设置码过期了，请点击**新建设置码**。

如果页面提供**使用内置AI**，点击它即可开始使用，无需登录。内置AI运行在Microsoft Azure OpenAI上。请求也可能在欧盟以外处理。设置码会在**同时连接ChatGPT**下保持有效：批准后，系统就会切换到ChatGPT。如果设置码过期，内置AI会继续运行，你可以获取新的设置码。

在自己的电脑上，在终端中运行`openclaw models auth login`。

## 工作套餐

对于ChatGPT Business、Enterprise或Edu，工作区会决定成员能否使用设置码登录。在工作区允许之前，OpenAI页面会要求你联系工作区管理员，而设置页面上的设置码也会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置：权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex Local”（部分工作区会显示“Codex and Work Local”）。
3. 开启“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）以及“启用Codex CLI的设备设置码验证”。

然后输入设置码，或在设置码过期后点击**新建设置码**。你不是管理员？把这些步骤发给管理员。与此同时，如果设置页面提供**使用内置AI**，你可以无需登录直接开始使用。

## 使用限额

ChatGPT套餐有5小时限额和每周限额。**设置**中的**模型**会显示每项限额的使用情况和重置时间。为给你自己的聊天留出空间，后台任务会在达到限额前很久暂停。达到限额后，仪表板顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

在**心得**中，打开**技能**，点击**导入**，选择**来自ChatGPT**，然后点击**查找我的技能**。导入的只有技能说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（如果使用自己的电脑，则按相同方式登录其他服务商）。如要在OpenAI端撤销访问权限，请在ChatGPT安全设置中退出该会话。
