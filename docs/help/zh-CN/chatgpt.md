---
title: ChatGPT
area: connections
summary: 使用ChatGPT登录，即可在你的ChatGPT套餐中运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## 适用场景

使用ChatGPT登录后，你的Machine会使用你自己的ChatGPT套餐，通过ChatGPT读取内容并起草内容。The Machine没有自己的AI：请求会直接发送给OpenAI，并由你的账号处理，且受OpenAI的条款约束。

## 登录

如果使用托管的Machine，请在设置页面点击**使用ChatGPT登录**，然后在ChatGPT中输入页面显示的设置码。之后退出了账号？点击**重新连接ChatGPT**。

OpenAI拒绝了设置码？打开[ChatGPT安全设置](https://chatgpt.com/settings/security)，滚动到页面底部，然后开启“为Codex、Excel、PowerPoint和Word启用设备设置码登录”开关。然后重新输入设置码。

找不到这个开关？你使用的是工作套餐，请参阅下文。

在自己的电脑上，在终端中运行`openclaw models auth login`。

## 工作套餐

使用ChatGPT Business、Enterprise或Edu时，工作区可以决定成员能否使用设置码登录。在工作区允许之前，OpenAI页面会提示你联系工作区管理员，而设置页面上的设置码也会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置，权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex本地”（部分工作区显示为“Codex和Work本地”）。
3. 开启“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）和“为Codex CLI启用设备设置码身份验证”。

然后在设置页面点击**获取新设置码**。不是管理员？把这些步骤发给管理员。在此期间，可以在同一步骤点击**使用套餐内AI**，无需登录即可开始使用，之后再切换到ChatGPT。

## 使用限额

ChatGPT套餐有5小时限额和每周限额。在**设置**中打开**模型**，即可查看每项限额的使用量和重置时间。后台任务会在达到限额前很久暂停，为你自己的聊天留出空间。达到限额时，控制面板顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

在**设置**中打开**技能**，点击**导入**，选择**来自ChatGPT**，然后点击**查找我的技能**。导入的只有技能说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（如果使用自己的电脑，也可以用同样的方式登录其他服务商）。要在OpenAI一侧撤销访问权限，请在ChatGPT安全设置中退出此会话。
