---
title: 设置托管的Machine
area: getting-started
summary: 登录，开始免费试用，连接邮箱并选择AI。几分钟就能完成。
code: onboarding.py, dashboard.html
site: Mail and Calendar, Your AI, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Sources, Ask for a source, Build it, Add a passkey, Use your phone, Use an authenticator app instead, Back, Start free trial, Skip for now, Save key
order: 1
translated: 762c07f298e4dbe4
---
托管的Machine在欧盟的云端运行，只供你使用。我们会让它持续运行并保持更新。

## 注册

1. 前往app.themachine.computer，点击**继续使用Google**或**继续使用Microsoft**。这会创建你的账号。使用Google时，同一页面会询问是否连接Gmail和日历。允许访问后，邮箱就连接好了，不会再出现Google授权页面。如果没有勾选Gmail，下一页会再询问一次。点击**暂时跳过**，以后再连接。
2. 选择Machine的规格和地址。前{trial_days}天免费，试用结束前不会扣费。如果设置过程中没有要求你添加银行卡，请在试用结束前前往账号页面添加。
3. 点击**添加通行密钥**，然后使用指纹、面部识别或设备PIN码。电脑没有这些选项？点击**使用手机**，扫描浏览器显示的二维码。想用身份验证器应用？打开**改用身份验证器应用**，扫描二维码，输入六位数，然后点击**开启**。如果取消了通行密钥，页面会显示其他方式。

从ChatGPT或Claude中的The Machine迁移过来？添加通行密钥后，点击**开始免费试用**，即可在Included AI上设置你的Machine，无需选择AI，然后完成连接。之后随时可以在**设置**中的**模型**切换到你的ChatGPT或Claude登录方式。在设置页面连接邮箱。

## 设置页面

设置分为几个步骤，每个页面完成一步：套餐、通行密钥，然后是**邮箱和日历**与**你的AI**。页面顶部会显示当前步骤。你的Machine会在后台启动，不用等待。

1. **邮箱和日历**：点击**连接Google**或**连接Microsoft**。系统会先使用你注册时的账号。如果注册时已允许访问Gmail和日历，设置会跳过这一步，直接进入AI设置。系统会根据邮箱地址判断你使用的是工作账号还是个人账号，之后可以在账号页面更改。详见[Gmail](gmail.md)和[Microsoft](microsoft.md)。
2. **你的AI**：登录ChatGPT或Claude，或者粘贴AI服务提供商提供的密钥。使用Claude时，粘贴Claude页面上的代码。没有套餐？可以订阅ChatGPT或Claude，也可以使用密钥：此步骤会链接到各服务提供商的密钥页面，费用由服务提供商按使用量收取。点击**保存密钥**后，系统会先向服务提供商验证密钥。如果服务提供商拒绝该密钥，页面会在密钥下方说明原因，不会保存密钥。详见[ChatGPT](chatgpt.md)。
**返回**和浏览器的后退按钮都会带你回到上一步。邮箱和AI连接成功后，你就会进入控制面板。

第一批待办会显示在那里：你的Machine会先检查最新邮件，然后检查最近7天的邮件。如果没有需要你处理的内容，它会说明已读取的内容，以及接下来可以连接的服务。检查失败时，系统会在几分钟内重试；如果一直失败，列表会显示相关提示。

设置过程中不会询问任何可选项。之后，你可以随时在设置页面点击**随时添加更多**，通过**更多来源**连接Slack、WhatsApp、GitHub、[Telegram](telegram.md)和[Codex](hand-to-agent.md)等服务。控制面板也会在有帮助时推荐连接服务，例如GitHub邮件不断到达时。

你的Machine准备好后，页面顶部会显示**打开你的控制面板**。要接收通知，请将The Machine添加到手机主屏幕，详见[安装应用并开启通知](phone-app.md)。

## 请求添加来源

找不到需要的来源？前往**来源**，在**请求添加来源**下方填写服务名称和要读取的内容，然后点击**开始构建**。你的AI会在你的Machine上构建并测试该来源。如果你选择分享，The Machine会代你将其发布到GitHub，供所有人使用。无需GitHub账号；[连接GitHub](github.md)即可注明你的贡献。

## 稍后继续

你的设置页面会一直保留在app.themachine.computer/setup。你可以随时在那里添加或移除来源。在控制面板中，打开**设置**，然后点击**打开账号**。
