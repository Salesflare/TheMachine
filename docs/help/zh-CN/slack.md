---
title: Slack
area: connections
summary: 你加入的频道和私信。只有经你批准后才会发送私信。
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: fb272d630b59b5f2
---
## 会读取哪些内容

你加入的对话，包括频道、私密频道、私信和群组消息。连接时会读取最近7天的内容，此后读取所有新内容。它不会自行加入频道或打开对话。安静的频道大约每天读取一次；待办需要查看最新消息时，The Machine会立即读取。

大约一年前的旧消息会在之后分批导入，详情请见[历史记录](history.md)。

显示人员时会使用姓名，显示应用时会使用应用名称，不会使用Slack ID。Slack账号已注销的人会显示为前Slack用户。

## 可以发送哪些内容

只有经你批准后，才会以你的身份向某个人发送私信。待办所依据的Slack消息如果需要回复，回复会发到该消息所在的对话中，也就是对应的私信或频道；草稿会显示**在讨论串中**。它不会在频道中另发新消息。

## 会保留哪些内容

读取的内容会保存在你的Machine上，直到你删除这些内容或Machine。托管服务不会保存消息副本或Slack登录信息，也不会使用你的Slack内容训练AI模型。The Machine使用AI，可能会出错，因此每条消息发送前都会让你查看。

收到消息时，Slack会告知托管服务哪个对话有新消息。托管服务只会将这条通知转给你的Machine，不会存储任何内容。

## 连接

1. 依次点击**连接**、**聊天**、**Slack**和**使用Slack登录**，然后在Slack中授权。在自己的电脑上，请先将它与你在themachine.computer上的账号配对。
2. 新消息和私信会优先同步：有新消息的对话会接着读取，通常几分钟内完成。Slack限制应用每分钟左右读取一个对话，因此旧消息会在几小时内逐步补齐。

也可以使用Maton API密钥：登录maton.ai，在那里连接Slack，然后从首页复制Maton API密钥。接着打开Slack下的**也可以使用Maton API密钥**并粘贴密钥，或在自己的电脑上运行`assistant connect slack`。通过Maton连接的Slack会照常运行。

## 移除

- 在控制面板中，点击**连接**，打开Slack，依次点击**详情**和**断开连接**。已导入的内容会保留。
- 如果使用托管版Machine，也可以在设置页面中点击它旁边的**移除**。

## 在Slack中卸载

使用Slack登录时：在Slack中打开工作区的“管理应用”页面，然后移除The Machine。它会立即停止读取，并要求你重新登录；已导入的内容会保留。通过Maton连接时：在Maton中移除Slack连接，并删除你提供的Maton API密钥。Slack管理员也可以在工作区的“管理应用”中移除任一应用。
