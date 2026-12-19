---
title: ChatGPT
area: connections
summary: 使用ChatGPT登录，即可在你的ChatGPT套餐下运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## 用途

使用ChatGPT登录后，你的Machine就能通过它阅读和起草内容，使用的是你自己的ChatGPT套餐。我们不会训练AI模型：请求会直接发送给OpenAI，并受你的账号和OpenAI的条款约束。

## 登录

如果使用托管版Machine，请在设置页面点击**使用ChatGPT登录**。之后退出登录了？点击**重新连接ChatGPT**。

**第1步。** 打开[ChatGPT安全设置](https://chatgpt.com/settings/security)。在页面底部，开启“为Codex、Excel、PowerPoint和Word启用设备码登录”。如果已经开启，请跳到第2步。找不到这个选项？你使用的是工作套餐，请看下文。

**第2步。** 点击**复制设置码并打开OpenAI**，然后将设置码粘贴到打开的页面。如果不想使用ChatGPT，请点击**使用其他方式**。

等了大约一分钟还没反应？请在[ChatGPT安全设置](https://chatgpt.com/settings/security)中再次检查开关。如果设置码过期了，请点击**生成新设置码**。

如果页面提供**使用内置AI**，点击它即可开始使用，无需登录。内置AI运行在欧盟的Microsoft Azure OpenAI上。你仍可以在**也连接ChatGPT**下打开设置码：批准后，ChatGPT就会接管。如果设置码过期，内置AI会继续运行，你也可以生成新设置码。

在自己的电脑上，在终端运行`openclaw models auth login`。

## 工作套餐

使用ChatGPT Business、Enterprise或Edu时，工作区会决定成员能否使用设置码登录。在工作区允许之前，OpenAI页面会提示你联系工作区管理员，而设置页面上的设置码也会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置、权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex Local”（部分工作区中显示为“Codex and Work Local”）。
3. 开启“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）和“为Codex CLI启用设备码身份验证”。

然后输入设置码。如果设置码已过期，请点击**生成新设置码**。你不是管理员？把这些步骤发给管理员。与此同时，如果设置页面提供**使用内置AI**，无需登录即可开始使用。

## 使用限额

ChatGPT套餐有5小时限额和每周限额。在**设置**中的**模型**页面，可以查看各项限额的使用情况和重置时间。为你的聊天留出余量，后台任务会在达到限额前很早暂停。达到限额后，控制台顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

在**心得**中打开**技能**，点击**导入**，选择**来自ChatGPT**，再点击**查找我的技能**。只会导入技能的说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（如果使用自己的电脑，则按相同方式登录其他服务提供商）。如需在OpenAI端撤销访问权限，请在ChatGPT安全设置中退出该会话。
