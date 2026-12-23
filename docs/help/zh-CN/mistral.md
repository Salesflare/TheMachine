---
title: Mistral
area: connections
summary: 使用Mistral的API密钥，让你的Machine运行Mistral模型。Le Chat Pro包含API额度。
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## 适用场景

Mistral是一家欧洲AI服务商。使用Mistral API密钥后，你的Machine会使用Mistral模型读取和撰写内容。我们不会训练AI模型：请求会直接发送给Mistral，并由你的账号处理，且遵循Mistral的条款。如果选择内置AI，则会在Microsoft Azure OpenAI上运行。请求也可能在欧盟以外处理。

## 获取密钥

Mistral不支持通过其他应用登录，因此需要使用API密钥。在[Mistral控制台](https://console.mistral.ai/)中打开API密钥页面并创建密钥。Le Chat Pro每月包含API额度，用完后，Mistral会按使用量收费。

## 连接

如果使用托管版Machine，请打开设置页面，前往“你的AI”，再打开**其他AI服务**。选择Mistral作为服务商，粘贴密钥，然后点击**保存密钥**。系统会先通过Mistral验证密钥，再让你的Machine发送一个很小的请求进行测试。如果密钥有误，页面会立即提示，且不会保存密钥。

Mistral Large会成为主模型。你也可以使用Mistral Small，它价格更低，适合聊天或作为备用模型。

如果在自己的电脑上运行，请参阅[模型指南](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)。

## 使用情况

**设置**中的**模型**会显示“使用你的Mistral API密钥”。API密钥没有使用限制，因此后台任务不会因此暂停。请参阅[模型](model.md)。

## 移除

在设置页面的“你的AI”下，找到**密钥**中的Mistral，然后点击旁边的**移除**。密钥会从你的Machine中删除。如果Mistral正在运行主模型，另一个已连接的模型会接替它。如需撤销密钥本身，请在Mistral控制台中删除它。
