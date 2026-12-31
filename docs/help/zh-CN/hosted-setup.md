---
title: 设置托管版Machine
area: getting-started
summary: 登录，开启免费试用期，连接邮箱并选择AI。几分钟就能完成。
code: onboarding.py, dashboard.html
site: Ask for a new source, Share it with everyone, Mail and Calendar, Your AI, Copy link, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Build it, Add a passkey, Use your phone, Use an authenticator app instead, Use an authenticator app, Try again, Back, Start free trial, Skip for now, Save key, Use Included AI, Other ways
order: 1
translated: 7d0c54ccf1e5fa9d
---
托管版Machine在欧盟的云端运行，仅供你使用。我们会负责运行和更新。

## 注册

1. 前往app.themachine.computer，点击**使用Google继续**或**使用Microsoft继续**来创建账号。使用Google时，同一页面会请求访问Gmail和日历。允许访问后，邮箱就连接好了，无需再次进入Google页面。如果没有勾选Gmail，下一页会再次询问。点击**暂时跳过**，之后再连接。
2. 选择你的Machine的网址；如果设置过程中询问，还要选择规格。前{trial_days}天免费，试用期结束前不会收费。如果设置过程中没有要求填写银行卡，请在试用期结束前前往账号页面添加银行卡。
3. 点击**添加通行密钥**，然后使用指纹、面容或设备PIN码。电脑不支持这些方式？点击**使用手机**，扫描浏览器显示的二维码。想用身份验证器应用？打开**改用身份验证器应用**，扫描二维码，输入六位数字，然后点击**开启**。关闭了通行密钥窗口？点击**重试**，或选择**使用身份验证器应用**。如果是在LinkedIn等应用内注册，请先使用身份验证器应用。

如果你是在LinkedIn、Instagram或其他应用内打开链接，Google不允许在这些应用中登录。点击**复制链接**，然后在浏览器中打开。

如果你是从ChatGPT或Claude中的The Machine进入，设置通行密钥后，点击**开始免费试用**，即可在内置AI上设置Machine，无需选择AI，然后完成连接。之后可以随时在**设置**>**模型**中切换到ChatGPT或Claude账号。请在设置页面连接邮箱。

## 设置页面

设置分为多个步骤，每个页面显示一个步骤，顶部会显示当前进度。最后两步是**邮件和日历**和**你的AI**。你的Machine会在后台启动。

1. **邮件和日历**：点击**连接Google**或**连接Microsoft**。系统会先使用你注册时的账号。如果注册时已允许访问Google中的Gmail和日历，设置过程会跳过此步骤，直接进入AI设置。系统会根据邮箱地址判断账号用于工作还是个人用途，你之后可以在账号设置中更改。请参阅[Gmail](gmail.md)和[Microsoft](microsoft.md)。
2. **你的AI**：选择**使用内置AI**无需登录，Machine会立即启动，并使用适合日常使用的小型模型。如果你有ChatGPT或Claude套餐，可以登录使用更强大的模型，也可以之后随时在**设置**>**模型**中登录。使用Claude时，请粘贴Claude页面上的代码。请参阅[ChatGPT](chatgpt.md)。
   在**其他方式**下可以填写AI服务商提供的密钥，服务商会按使用量向你收费。点击**保存密钥**后，系统会先验证密钥。如果服务商不接受该密钥，当前步骤会在密钥下方说明原因，且不会保存密钥。
点击**返回**或使用浏览器的后退按钮，可返回上一步。邮箱和AI连接成功后，系统会打开控制面板。

你的Machine会在AI通过简短测试并收到第一封邮件后，立即开始首次查看。它会先检查最新邮件，然后检查最近7天的邮件；如果这周找到的待办较少，还会检查上个月的邮件。摘要准备好之前，“待办”会显示首次查看结果。如果检查失败并需要重试，“待办”会说明情况。

设置过程中不会询问任何可选内容。之后，你可以随时在设置页面点击**随时添加更多**，然后选择**更多来源**，例如Slack、WhatsApp、GitHub、[Telegram](telegram.md)和[Codex](hand-to-agent.md)。在有帮助时，控制面板也会推荐连接来源，例如当GitHub邮件持续到达时推荐连接GitHub。

Machine准备好后，页面顶部会显示**打开你的控制面板**。要接收通知，请将The Machine添加到手机主屏幕。请参阅[安装应用并开启通知](phone-app.md)。

## 请求添加来源

在“连接”页面中，点击任意类别底部的**缺少来源？请求添加**。填写服务名称，以及要读取的内容，然后点击**开始构建**。你的AI会在你的Machine上构建并测试来源。同一窗口会显示你的请求：来源准备好后，点击**连接**；如果你的AI有问题，点击**回答**。设置页面也可以添加来源：点击**更多来源**，然后选择**请求添加新来源**。

默认勾选**与所有人分享**：The Machine会将新来源提供给GitHub上的所有人，其中不包含你的任何内容。取消勾选即可仅供自己使用。无需GitHub账号；[连接GitHub](github.md)后即可获得署名。

如果你的Machine暂时无法构建来源，该页面会说明情况。

## 稍后返回

设置页面会一直保留在app.themachine.computer/setup，你可以随时在此添加或移除来源。在控制面板中，点击**设置**，然后选择**打开账号**。
