---
title: ChatGPT
area: connections
summary: 使用ChatGPT登录，即可通过ChatGPT套餐运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## 用途

使用ChatGPT登录后，你的Machine会通过你自己的ChatGPT套餐读取和起草内容。The Machine本身不提供AI：所有请求都会直接发送给OpenAI，并遵循你的账号条款和OpenAI的条款。

## 登录

如果使用托管的Machine，请在设置页面点击**使用ChatGPT登录**，然后在ChatGPT中输入页面显示的设置码。之后退出了账号？点击**重新连接ChatGPT**。

OpenAI拒绝了设置码？打开[ChatGPT安全设置](https://chatgpt.com/settings/security)，滚动到页面底部，然后开启“为Codex、Excel、PowerPoint和Word启用设备代码登录”。再输入一次设置码。

看不到这个开关？你使用的是工作套餐，请查看下文。

如果在自己的电脑上使用，请在终端中运行`openclaw models auth login`。

## 工作套餐

使用ChatGPT Business、Enterprise或Edu时，工作区可以决定成员是否能使用设置码登录。在工作区允许之前，OpenAI页面会提示你联系工作区管理员，而设置页面上的设置码会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置，权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex Local”（部分工作区显示为“Codex and Work Local”）。
3. 开启“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）以及“为Codex CLI启用设备代码身份验证”。

然后在设置页面点击**获取新的设置码**。不是管理员？把这些步骤发给管理员。你也可以先点击设置码下方的**改用内置AI**，无需登录即可开始使用；设置码过期后，点击**使用内置AI**。之后可以再切换到ChatGPT。

## 使用限额

ChatGPT套餐有5小时限额和每周限额。**设置**中的**模型**会显示各项限额的使用情况和重置时间。后台任务会在达到限额前很早就暂停，为你自己的聊天留出空间。达到限额后，控制面板顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

在**设置**中点击**技能**，再点击**导入**，选择**来自ChatGPT**，然后点击**查找我的技能**。导入的只有技能说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（如果在自己的电脑上使用，也可以用同样的方式登录其他服务商）。若要在OpenAI一侧撤销访问权限，请在ChatGPT安全设置中退出该会话。
