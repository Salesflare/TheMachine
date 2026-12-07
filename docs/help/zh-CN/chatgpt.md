---
title: ChatGPT
area: connections
summary: 使用ChatGPT登录，即可在你的ChatGPT套餐下运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
translated: 145ac64088278c43
---
## 用途

使用ChatGPT登录后，你的Machine会通过你的ChatGPT套餐读取和起草内容。The Machine没有自己的AI：请求会直接发送给OpenAI，并遵循你的账号条款和OpenAI的条款。

## 登录

如果使用托管的Machine，请在设置页面点击**使用ChatGPT登录**，然后在ChatGPT中输入页面显示的设置码。之后退出登录了？点击**重新连接ChatGPT**。

设置码在输入前过期了，或登录超时了？AI设置步骤会提供**改用内置AI**，无需登录；也可以点击**重试**获取新设置码。

OpenAI拒绝了设置码？打开[ChatGPT安全设置](https://chatgpt.com/settings/security)，滚动到页面底部，然后打开“为Codex、Excel、PowerPoint和Word启用设备代码登录”开关。接着重新输入设置码。

没看到这个开关？你使用的是工作套餐，请查看下文。

在自己的电脑上，在终端中运行`openclaw models auth login`。

## 工作套餐

使用ChatGPT Business、Enterprise或Edu时，工作区可以决定成员是否能通过设置码登录。在工作区允许之前，OpenAI页面会要求你联系工作区管理员，而设置页面上的设置码会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置、权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex Local”（部分工作区中显示为“Codex and Work Local”）。
3. 打开“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）和“为Codex CLI启用设备代码验证”。

然后在设置页面点击**获取新设置码**。你不是管理员？把这些步骤发给管理员。在此期间，可以点击设置码下方的**使用内置AI**（或设置码过期后点击**使用内置AI**），无需登录即可开始使用，之后再切换到ChatGPT。

## 使用限额

ChatGPT套餐有5小时限额和每周限额。在**设置**中的**模型**里，可以查看每项限额的使用情况和重置时间。后台任务会在达到限额前很早就暂停，为你自己的聊天留出空间。达到限额后，控制面板顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

在**设置**中点击**技能**，再点击**导入**，选择**来自ChatGPT**，然后点击**查找我的技能**。导入的只有技能说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（如果使用自己的电脑，也可以用相同方式登录其他服务提供商）。若要在OpenAI端撤销访问权限，请在ChatGPT安全设置中退出该会话。
