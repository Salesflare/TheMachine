---
title: ChatGPT
area: connections
summary: 使用ChatGPT登录，即可在你的ChatGPT套餐下运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 93a2ee5fe628f599
---
## 用途

使用ChatGPT登录后，你的Machine就能使用它来阅读和起草内容，费用计入你自己的ChatGPT套餐。我们不会训练AI模型：请求会直接发送给OpenAI，并受你的账号和OpenAI条款约束。

## 登录

如果使用托管的Machine，请在设置页面点击**使用ChatGPT登录**。之后退出登录了？点击**重新连接ChatGPT**。

**步骤1。**打开[ChatGPT安全设置](https://chatgpt.com/settings/security)。在页面底部，开启“为Codex、Excel、PowerPoint和Word启用设备代码登录”。如果已经开启，请转到步骤2。找不到这个选项？你使用的是工作套餐，请查看下方说明。

**步骤2。**点击**复制代码并打开OpenAI**，然后在那里粘贴代码。不想使用ChatGPT？点击**使用其他方式**。

等了大约一分钟还没反应？请在[ChatGPT安全设置](https://chatgpt.com/settings/security)中再次检查开关。如果代码过期，请点击**新代码**。

如果页面提供**使用内置AI**，点击即可开始使用，无需登录。内置AI运行在Microsoft Azure OpenAI上。请求也可能在欧盟以外处理。代码仍会显示在**也连接ChatGPT**下方：批准后，系统就会改用ChatGPT。如果代码过期，内置AI会继续运行，你可以获取新代码。

如果使用自己的电脑，请在**设置**>**模型**下点击**继续使用ChatGPT**。如果你的Machine在那里使用OpenClaw，请在终端中运行`openclaw models auth login`。

## 工作套餐

如果你使用ChatGPT Business、Enterprise或Edu，工作区会决定成员能否使用代码登录。在允许之前，OpenAI页面会要求你联系工作区管理员，而设置页面上的代码也会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置、权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex Local”（部分工作区显示为“Codex and Work Local”）。
3. 开启“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）和“为Codex CLI启用设备代码身份验证”。

然后输入代码，或在代码过期后点击**新代码**。你不是管理员？把这些步骤发给管理员。同时，如果设置页面提供**使用内置AI**，你可以无需登录就开始使用。

## 使用限额

ChatGPT套餐有5小时限额和每周限额。**设置**>**模型**会显示每项限额的使用量和重置时间。后台任务会在达到限额前很久暂停，为你自己的聊天留出余量。达到限额后，控制面板顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

在**心得**>**技能**中，点击**导入**，选择**来自ChatGPT**，然后点击**查找我的技能**。导入的只有技能说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（如果使用自己的电脑，也可以用同样的方式登录其他服务商）。如需在OpenAI一侧撤销访问权限，请在ChatGPT安全设置中退出该会话。
