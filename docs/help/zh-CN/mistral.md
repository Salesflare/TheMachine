---
title: Mistral
area: connections
summary: 使用Mistral提供的API密钥，让你的Machine运行Mistral模型。Le Chat Pro包含API额度。
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## 适用场景

Mistral是一家欧洲AI服务商。使用Mistral API密钥后，你的Machine会通过Mistral模型读取和起草内容。我们不会训练AI模型：请求会直接发送给Mistral，并由你的账号处理，适用Mistral的条款。如果选择“内置AI”，则会使用Microsoft Azure OpenAI。请求也可能在欧盟以外处理。

## 获取密钥

Mistral不提供供其他应用使用的登录方式，因此需要使用API密钥。在[Mistral控制台](https://console.mistral.ai/)中打开API密钥页面并创建密钥。Le Chat Pro每月包含API额度，额度用完后，Mistral会按使用量收费。

## 连接Mistral

对于托管版Machine，打开设置页面，前往“你的AI”，然后打开**其他AI服务**。选择Mistral作为服务商，粘贴密钥并点击**保存密钥**。系统会先向Mistral验证密钥，然后让你的Machine发送一个很小的请求进行测试。如果密钥无效，会立即显示错误，并且不会保存。

Mistral Large会成为主模型。你也可以使用Mistral Small，它价格更低，可用于聊天或作为备用模型。

如果在自己的电脑上使用，请参阅[模型指南](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)。

## 使用情况

**设置**中的**模型**会显示“使用你的Mistral API密钥”。API密钥没有使用量限制，因此后台工作不会因此暂停。请参阅[模型](model.md)。

## 移除

在设置页面的“你的AI”下，找到**密钥**中的Mistral，然后点击旁边的**移除**。密钥会从你的Machine中删除；如果Mistral运行的是主模型，另一个已连接的模型会接替它。如需撤销密钥本身，请在Mistral控制台中删除它。在删除之前，密钥仍然有效，你的Machine较早创建的加密备份也可能保留密钥，直到备份过期。
