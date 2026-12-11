---
title: Slack
area: connections
summary: 在收件箱中查看你参与的Slack对话，并以自己的身份发送消息。
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c318882d06fc9c40
---
## 它会读取什么

你参与的对话，包括频道、私密频道、私信和群组消息。连接时读取最近7天的内容，此后读取所有新内容。它不会自行加入频道或打开对话。低活跃频道大约每天读取一次；待办需要查看最新消息时，The Machine会立即读取。

大约一年前的旧消息会稍后分批导入，作为[历史记录](history.md)。

人员显示姓名，应用显示应用名称，不会显示Slack ID。Slack账号已不存在的用户会显示为已离开Slack的用户。

## 它可以发送什么

在[收件箱](people.md#reply-from-the-timeline)中打开Slack频道或群组私信，然后在底部的输入框中输入内容。要回复特定消息，将鼠标悬停在消息上并选择**在线程中回复**，也可以在手机上点击该消息。你要回复的消息会显示边框。回复已在线程中的消息时，回复会留在该线程中。点击**×**即可返回频道。

点击**发送**后消息才会发出；按Enter键会换行。输入`@name`不会通知任何人。输入`@channel`、`@here`或`@everyone`时，发送前会显示警告。如果你的连接无法发消息，或你已不再是成员，就只能查看对话。

待办仍可以为某个人草拟私信。回复待办来源的Slack消息时，回复会发到该消息的线程中。草稿会显示**在讨论串中**，并等待你确认。

## 它会保留什么

读取的内容会保存在你的Machine上，直到你删除这些内容或Machine。托管服务不会保存消息副本或Slack登录信息，也不会使用你的Slack数据训练AI模型。The Machine会使用AI，而AI可能出错，因此每条消息发出前都会由你查看。

有新消息到达时，Slack会告诉托管服务哪个对话有新内容。托管服务只会将这条信息传给你的Machine，不会保存任何内容。

## 连接

1. 依次点击**连接**、**聊天**、**Slack**，然后选择**使用Slack登录**，并在Slack中授权。在自己的电脑上，请先通过themachine.computer将它与你的账号配对。
2. 新消息和私信会优先导入：有新消息的对话会先被读取，通常几分钟内就会完成。Slack允许应用每分钟读取大约一个对话，因此旧消息会在几小时内逐步补全。

也可以使用Maton API密钥：登录maton.ai，在那里连接Slack，然后从首页复制Maton API密钥。接着在Slack下方点击**也可以使用Maton API密钥**并粘贴密钥，或者在自己的电脑上运行`assistant connect slack`。通过Maton连接的Slack会继续照常工作。

## 移除连接

- 在控制面板中，依次点击**连接**、打开Slack、点击**详情**，然后选择**断开连接**。已导入的内容会保留。
- 如果使用托管版Machine，也可以在设置页面的Slack旁点击**移除**。

## 在Slack中卸载

使用Slack登录时，请在Slack中打开工作区的“管理应用”页面，然后移除The Machine。它会立即停止读取，并要求你重新登录；已导入的内容会保留。通过Maton连接时，请在Maton中移除Slack连接，并删除你提供的Maton API密钥。Slack管理员也可以在工作区的“管理应用”中移除任一应用。
