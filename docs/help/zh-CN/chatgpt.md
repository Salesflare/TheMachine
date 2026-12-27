---
title: ChatGPT
area: connections
summary: 使用ChatGPT登录，即可在你的ChatGPT套餐中运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## 用途

使用ChatGPT登录后，你的Machine就能用它阅读和起草内容，费用计入你自己的ChatGPT套餐。我们不会训练AI模型：请求会直接发送给OpenAI，并遵循你的账号条款和OpenAI的条款。

## 登录

如果使用托管的Machine，请在设置页面点击**使用ChatGPT登录**。

之后退出登录了？点击待办顶部、相关邮件或Telegram消息中的**重新登录**。整个过程都在一个窗口中完成：点击**复制代码并打开OpenAI**，在那里粘贴代码，然后返回。接着，你的Machine会向ChatGPT发送一个简短的问题，并告诉你是否成功。如果代码过期，点击**获取新代码**。新代码获批前，旧的登录状态仍然有效。

如果你选择了套餐包含的AI，任务仍由它处理。点击**使用你的ChatGPT**即可切换。

首次登录时：

**第1步。**打开[ChatGPT安全设置](https://chatgpt.com/settings/security)。滚动到底部，开启“允许Codex、Excel、PowerPoint和Word使用设备代码登录”。如果已经开启，请转到第2步。找不到这个选项？你使用的是工作套餐，请参阅下文。

**第2步。**点击**复制代码并打开OpenAI**，然后在那里粘贴代码。如果之后OpenAI不接受这个验证码？请按相同步骤切换设置。不想使用ChatGPT？点击**使用其他方式**。

等待约一分钟后仍未完成？请在[ChatGPT安全设置](https://chatgpt.com/settings/security)中再次检查开关。如果代码过期，点击**新代码**。

如果页面提供**使用内置AI**，点击它即可免登录开始使用。内置AI运行在Microsoft Azure OpenAI上。请求也可能在欧盟以外处理。你可以在**同时连接ChatGPT**下继续使用当前代码：批准后，ChatGPT就会接管。如果代码过期，内置AI会继续运行，你也可以获取新代码。

如果在自己的电脑上使用，请在**设置**>**模型**下点击**继续使用ChatGPT**。如果你的Machine在这里通过OpenClaw运行，请在终端中运行`openclaw models auth login`。

## 工作套餐

在ChatGPT Business、Enterprise或Edu中，工作区可以决定成员是否能使用代码登录。在允许之前，OpenAI页面会要求你联系工作区管理员，而设置页面上的代码会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置、权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex Local”（部分工作区中显示为“Codex and Work Local”）。
3. 开启“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）和“为Codex CLI启用设备代码身份验证”。

然后输入代码，或者如果代码已过期，点击**新代码**。你不是管理员？把这些步骤发给管理员。在此期间，如果设置页面提供**使用内置AI**，你可以免登录开始使用。

## 使用量限制

ChatGPT套餐设有5小时使用量限制和每周使用量限制。**设置**>**模型**会显示每项限制的使用量和重置时间。后台任务会在达到限制前提前暂停，为你自己的聊天留出空间。达到限制时，控制面板顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

在**心得**>**技能**中，点击**导入**，选择**来自ChatGPT**，然后点击**查找我的技能**。只会导入技能说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（如果在自己的电脑上使用，请按相同步骤登录其他服务）。如需在OpenAI端撤销访问权限，请在ChatGPT安全设置中退出该会话。
