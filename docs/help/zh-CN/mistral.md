---
title: Mistral
area: connections
summary: 使用Mistral提供的API密钥，让你的Machine运行Mistral模型。Le Chat Pro包含API额度。
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## 适用场景

Mistral是一家欧洲AI服务商。使用Mistral API密钥，你的Machine可以用Mistral模型阅读和起草内容。The Machine没有自己的AI：请求会直接发送给Mistral，并遵循你的账号和Mistral的条款。

## 获取密钥

Mistral不支持其他应用登录，因此需要使用API密钥。在[Mistral控制台](https://console.mistral.ai/)中打开API密钥页面并创建密钥。Le Chat Pro每月包含API额度，额度用完后，Mistral会按使用量收费。

## 连接

如果使用托管版Machine，请打开设置页面，前往Your AI，然后打开**其他AI服务**。选择Mistral作为服务商，粘贴密钥，然后点击**保存密钥**。系统会先向Mistral验证密钥，再让你的Machine用它发送一个很小的请求。如果密钥有误，会立即显示错误，且不会保存。

Mistral Large会成为主模型。你也可以使用Mistral Small，它价格更低，适合聊天或用作备用模型。

如果在自己的电脑上运行，请参阅[模型指南](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)。

## 使用情况

在**设置**中，**模型**会显示“正在使用你的Mistral API密钥”。API密钥没有使用限制，因此后台工作不会因此暂停。请参阅[模型](model.md)。

## 移除

在设置页面的Your AI下，点击**密钥**中Mistral旁边的**移除**。密钥会从你的Machine中删除。如果Mistral运行的是主模型，另一个已连接的模型会接替它。要取消密钥本身，请在Mistral控制台中删除它。
