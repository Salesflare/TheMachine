---
title: 设置托管版Machine
area: getting-started
summary: 登录并开始免费试用，连接邮箱，选择AI。几分钟即可完成。
code: onboarding.py, dashboard.html
site: Mail and Calendar, Your AI, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Sources, Ask for a source, Build it, Add a passkey, Use an authenticator app instead, Back, Start free trial, Skip for now, Save key
order: 1
translated: 0f56ce1279b3b237
---
托管版Machine专属运行在欧盟的云端。我们会让它持续运行并保持更新。

## 注册

1. 前往app.themachine.computer，点击**使用Google继续**或**使用Microsoft继续**。这会创建你的账号。使用Google时，同一屏幕会询问你是否连接Gmail和日历。允许访问后，邮箱就会连接，无需再经过Google的第二个页面。如果没有勾选Gmail，下一屏会再次询问。点击**暂时跳过**，之后再设置。
2. 选择你的Machine的规格和地址。前{trial_days}天免费，试用期结束前不会收费。如果设置时没有要求添加银行卡，请在试用期结束前前往账号页面添加。
3. 点击**添加通行密钥**，使用指纹、面容或设备PIN码。想用身份验证器应用？打开**改用身份验证器应用**，扫描二维码，输入六位数验证码，然后点击**开启**。

如果你之前在ChatGPT或Claude中使用The Machine，设置通行密钥后，点击**开始免费试用**，即可使用内含AI设置你的Machine，无需进行AI设置步骤，然后完成连接。之后随时可以在**设置**中的**模型**切换到ChatGPT或Claude账号登录。请在设置页面连接邮箱。

## 设置页面

设置分步进行，每个屏幕完成一项：套餐、通行密钥，然后是**邮件和日历**与**你的AI**。页面顶部会显示当前步骤。你的Machine会在后台启动，你无需等待。

1. **邮件和日历**：点击**连接Google**或**连接Microsoft**。系统会使用你注册时的账号开始连接。如果你注册时使用Google，并已允许访问Gmail和日历，设置会跳过这一步，直接进入AI设置。系统会根据邮箱地址判断这是工作账号还是个人账号，之后可以在账号页面更改。请参阅[Gmail](gmail.md)和[Microsoft](microsoft.md)。
2. **你的AI**：登录ChatGPT或Claude，或粘贴AI服务提供商的密钥。使用Claude时，请粘贴Claude页面上的代码。没有套餐？可以开通ChatGPT或Claude，也可以使用密钥：此步骤会链接到各服务提供商的密钥页面，服务提供商会按使用量向你收费。点击**保存密钥**后，系统会先向服务提供商验证密钥。如果密钥未通过验证，步骤下方会说明原因，也不会保存密钥。请参阅[ChatGPT](chatgpt.md)。
**返回**和浏览器的返回按钮都会回到上一步。邮箱和AI都连接成功后，你就会进入控制面板。

你的Machine会先检查最新邮件，再检查最近7天的邮件，并把第一批待办放到控制面板。如果没有需要你处理的内容，它会说明已读取的内容，以及接下来可以连接的服务。检查失败后会在几分钟内重试；如果一直失败，列表会显示相关提示。

设置过程中不会询问任何可选项目。之后，你可以随时在设置页面点击**随时添加更多**，打开**更多来源**，例如Slack、WhatsApp、GitHub、[Telegram](telegram.md)和[Codex](hand-to-agent.md)。在适当的时候，控制面板也会推荐来源，例如持续收到GitHub相关邮件后，会推荐连接GitHub。

你的Machine准备就绪后，页面顶部会显示**打开你的控制面板**。如需接收通知，请将The Machine添加到手机主屏幕：请参阅[安装应用并开启通知](phone-app.md)。

## 申请添加来源

找不到需要的来源？打开**来源**，在**申请添加来源**下方写下服务名称和要读取的内容，然后点击**构建**。你的AI会在你的Machine上构建并测试来源。如果你选择分享，The Machine会代你将它提供给GitHub上的所有人。无需GitHub账号；如需注明贡献者，请[连接GitHub](github.md)。

## 稍后继续

设置页面会一直保留在app.themachine.computer/setup。你可以随时在这里添加或移除来源。在控制面板中，打开**设置**，然后点击**打开账号**。
