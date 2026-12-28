---
title: ChatGPT
area: connections
summary: 登录ChatGPT，即可使用你的ChatGPT套餐运行你的Machine，并导入ChatGPT技能。
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## 用途

登录ChatGPT后，你的Machine会使用你的ChatGPT套餐来阅读和起草内容。我们不会训练AI模型：请求会直接发送给OpenAI，并遵循你的账号和OpenAI的条款。

## 登录

如果使用托管的Machine，请在设置页面点击**使用ChatGPT登录**。

之后退出登录了？点击待办顶部或相关邮件或Telegram消息中的**重新登录**。整个过程都在一个窗口中完成：点击**复制代码并打开OpenAI**，在打开的页面粘贴代码，然后返回。你的Machine会向ChatGPT提出一个简短问题，并告诉你是否成功。如果代码过期，点击**获取新验证码**。新登录获批前，旧登录仍然有效。

如果待办顶部的卡片提示你点击**使用ChatGPT登录**，这种方式不需要代码。在The Machine应用中，在ChatGPT页面确认后返回。如果使用浏览器，页面会跳转到一个无法打开的页面：复制该页面地址，返回后点击**粘贴地址**。此方式需要付费套餐。

如果你选择了内置AI，它会继续处理任务。点击**使用你的ChatGPT**即可切换。

首次登录时：

**步骤1。**打开[ChatGPT安全设置](https://chatgpt.com/settings/security)。滚动到底部，开启“为Codex、Excel、PowerPoint和Word启用设备代码登录”。如果已经开启，请转到步骤2。找不到这个选项？你使用的是工作套餐，请参阅下文。

**步骤2。**点击**复制代码并打开OpenAI**，然后在打开的页面粘贴代码。如果之后OpenAI不接受代码，请参阅**OpenAI不接受这个验证码？**，那里列出了相同的切换方法。不想使用ChatGPT？点击**改用其他方式**。

大约一分钟后还在等待？请在[ChatGPT安全设置](https://chatgpt.com/settings/security)中再次检查开关。如果代码过期，点击**新验证码**。

如果页面显示**使用内置AI**，点击它即可不登录直接开始使用。内置AI运行在Microsoft Azure OpenAI上。请求也可能在欧盟以外地区处理。代码会保留在**也连接ChatGPT**下：批准后，ChatGPT就会接手。如果代码过期，内置AI会继续运行，你可以获取新代码。

在自己的电脑上，前往**设置**>**模型**，点击**继续使用ChatGPT**。如果你的Machine在那里通过OpenClaw运行，请在终端中运行`openclaw models auth login`。

## 工作套餐

使用ChatGPT Business、Enterprise或Edu时，工作区会决定成员能否通过代码登录。在工作区允许之前，OpenAI页面会提示你联系工作区管理员，而设置页面上的代码也会过期。

工作区所有者或管理员可以在ChatGPT中开启此功能：

1. 打开[工作区设置，权限和角色](https://chatgpt.com/admin/permissions)。
2. 找到“Codex Local”（部分工作区中显示为“Codex and Work Local”）。
3. 开启“允许成员在本地使用Codex”（或“允许成员在本地使用Codex和Work”）和“为Codex CLI启用设备代码身份验证”。

然后输入代码。如果代码已过期，请点击**新验证码**。你不是管理员？把这些步骤发给管理员。在此期间，如果设置页面提供**使用内置AI**，点击它即可不登录直接开始使用。

## 使用限额

ChatGPT套餐有5小时限额和每周限额。**设置**>**模型**会显示各项限额的使用量和重置时间。后台任务会在达到限额前很久暂停，为你自己的聊天留出空间。达到限额后，控制面板顶部会显示重置时间。请参阅[模型](model.md)。

## 导入ChatGPT技能

前往**心得**>**技能**，点击**导入**，选择**来自ChatGPT**，然后点击**查找我的技能**。只会导入技能说明。请参阅[技能](skills.md)。

## 移除

在设置页面选择其他模型（或者在自己的电脑上，用同样的方式登录其他服务）。如需在OpenAI一侧撤销访问权限，请在ChatGPT安全设置中退出该会话。
