---
title: 设置托管版Machine
area: getting-started
summary: 登录，开启免费试用期，连接邮箱并选择AI。只需几分钟。
code: onboarding.py, dashboard.html
site: Mail and Calendar, Your AI, Copy link, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Sources, Ask for a source, Build it, Add a passkey, Use your phone, Use an authenticator app instead, Back, Start free trial, Skip for now, Save key, Use Included AI, Other ways
order: 1
translated: fe55da5bfb3173bf
---
托管版Machine运行在欧盟的云端，仅供你使用。我们会让它持续运行并保持更新。

## 注册

1. 前往app.themachine.computer，点击**使用Google继续**或**使用Microsoft继续**，即可创建账号。使用Google时，同一屏幕会请求访问Gmail和日历。允许访问后，邮箱就连接好了，无需再经过Google的第二个页面。如果没有勾选Gmail，下一屏会再次询问。点击**暂时跳过**，之后再设置。
2. 选择你的Machine的规格和地址。前{trial_days}天免费，试用期结束前不会扣费。如果设置过程中没有要求添加银行卡，请在试用期结束前前往账号页面添加。
3. 点击**添加通行密钥**，使用指纹、面容或设备PIN码。如果电脑没有这些方式，点击**使用手机**，然后扫描浏览器显示的二维码。想用身份验证器应用？打开**改用身份验证器应用**，扫描二维码，输入6位数字，然后点击**开启**。如果取消了通行密钥设置，这一步会显示其他验证方式。

如果你是在LinkedIn、Instagram或其他应用中打开链接，Google不允许在这些应用中登录。点击**复制链接**，然后在浏览器中打开。

如果你是从ChatGPT或Claude中的The Machine前来，设置通行密钥后，点击**开始免费试用**，即可在内置AI上设置Machine，无需设置AI，然后完成连接。之后随时可以在“设置”>“模型”中切换到ChatGPT或Claude账号登录。请在设置页面连接邮箱。

## 设置页面

设置分为几个步骤，每个屏幕一步：套餐、通行密钥，然后是**邮件和日历**和**你的AI**。顶部会显示当前步骤。你的Machine会在后台启动，不用等待。

1. **邮件和日历**：点击**连接Google**或**连接Microsoft**。系统会先使用你注册时所用的账号。如果你注册时已允许访问Gmail和日历，设置会跳过这一步，直接进入AI设置。系统会根据邮箱地址判断这是工作账号还是个人账号；之后可以在账号页面更改。请参阅[Gmail](gmail.md)和[Microsoft](microsoft.md)。
2. **你的AI**：选择**使用内置AI**无需登录，你的Machine会立即启动，使用适合日常任务的小型模型。已经订阅ChatGPT或Claude套餐？现在登录，或之后随时在“设置”>“模型”中登录，以使用更强大的模型。使用Claude时，请粘贴Claude页面上的代码。请参阅[ChatGPT](chatgpt.md)。
   在**其他方式**中，可以填写AI服务提供商的密钥，费用由服务提供商按使用量收取。点击**保存密钥**后，系统会先验证密钥。如果服务提供商拒绝该密钥，这一步会在密钥下方说明原因，并且不会保存密钥。
点击**返回**或使用浏览器的后退按钮，可以回到上一步。邮件和AI连接成功后，你会进入控制面板。

你会在那里收到第一批待办：你的Machine会先检查最新邮件，再检查过去7天的邮件。如果没有需要你处理的内容，它会告诉你读过哪些内容，以及接下来可以连接什么。如果检查失败，系统会在几分钟内重试；如果持续失败，列表会显示这一情况。

设置过程中不会询问任何可选内容。之后，你可以随时在设置页面点击**随时添加更多**，查看**更多来源**，例如Slack、WhatsApp、GitHub、[Telegram](telegram.md)和[Codex](hand-to-agent.md)。有帮助时，控制面板也会推荐来源，例如GitHub邮件持续到达后，就会推荐连接GitHub。

你的Machine准备好后，页面顶部会显示**打开你的控制面板**。如需接收通知，请将The Machine添加到手机主屏幕。请参阅[安装应用并开启通知](phone-app.md)。

## 申请添加来源

找不到需要的来源？在**来源**页面的**申请添加来源**下，填写服务名称和要读取的内容，然后点击**构建**。你的AI会在你的Machine上构建并测试这个来源。如果你选择分享，The Machine会代你将其提供给GitHub上的所有人。无需GitHub账号；[连接GitHub](github.md)即可注明贡献者信息。

## 稍后回来

设置页面会一直保留在app.themachine.computer/setup。你可以随时在此添加或移除来源。在控制面板中，**设置**里有**打开账号**。
