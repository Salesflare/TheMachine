---
title: 设置托管版Machine
area: getting-started
summary: 登录并开始免费试用，连接邮箱并选择AI。几分钟即可完成。
code: onboarding.py, dashboard.html
site: Mail and Calendar, Your AI, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Sources, Ask for a source, Build it, Add a passkey, Use your phone, Use an authenticator app instead, Back, Start free trial, Skip for now, Save key, Use Included AI, Other ways
order: 1
translated: 70e0e473f60115fb
---
托管版Machine在欧盟的云端运行，只为你服务。我们负责让它持续运行并保持更新。

## 注册

1. 前往app.themachine.computer，点击**继续使用Google**或**继续使用Microsoft**。这会创建你的账号。使用Google时，同一页面会询问是否连接Gmail和日历。允许连接后，邮箱就会连好，不会再出现Google页面。如果没有勾选Gmail，下一页会再问一次。点击**暂时跳过**，可以稍后再连接。
2. 选择Machine的规格和地址。前{trial_days}天免费，试用结束前不会扣费。如果设置时没有要求添加银行卡，请在试用结束前前往账号页面添加。
3. 点击**添加通行密钥**，然后使用指纹、面容或设备PIN。如果电脑没有这些功能，点击**使用手机**，然后扫描浏览器显示的二维码。想用身份验证器应用？打开**改用身份验证器应用**，扫描二维码，输入六位数字，然后点击**开启**。如果取消了通行密钥设置，这一步会显示其他方式。

如果你之前在ChatGPT或Claude中使用The Machine，设置通行密钥后，点击**开始免费试用**，就会在内置AI上设置你的Machine，不需要经过AI设置步骤，然后完成连接。你可以随时在**设置**中的**模型**里改用ChatGPT或Claude账号登录。在设置页面连接邮箱。

## 设置页面

设置分为几个步骤，每个页面一个步骤：套餐、通行密钥，然后是**邮件和日历**以及**你的AI**。页面顶部会显示当前步骤。你的Machine会在后台启动，不用等待。

1. **邮件和日历**：点击**连接Google**或**连接Microsoft**。系统会先使用你注册时用的账号。如果你注册时已允许连接Gmail和日历，设置会跳过这一步，直接进入AI设置。系统会根据邮箱地址判断这是工作邮箱还是个人邮箱，你可以之后在账号设置中更改。请参阅[Gmail](gmail.md)和[Microsoft](microsoft.md)。
2. **你的AI**：使用**使用内置AI**无需登录，你的Machine会立即启动，并使用适合日常使用的小型模型。如果你有ChatGPT或Claude套餐，可以登录以使用更强大的模型，也可以之后在**设置**中的**模型**里登录。使用Claude时，请粘贴Claude页面上的代码。请参阅[ChatGPT](chatgpt.md)。
   你也可以在**其他方式**中输入AI服务商提供的密钥，服务商会按使用量向你收费。点击**保存密钥**后，系统会先验证密钥。如果服务商拒绝了密钥，这一步会在密钥下方说明原因，而且不会保存密钥。
点击**返回**或使用浏览器的返回按钮，可以回到上一步。邮箱和AI连接成功后，你会进入控制面板。

第一批待办会出现在控制面板上：你的Machine会先检查最新邮件，然后检查最近7天的邮件。如果没有需要你处理的内容，它会告诉你已读取的内容，以及接下来可以连接什么。如果检查失败，系统会在几分钟内重试；如果一直失败，列表会显示这一情况。

设置过程中不会要求你连接任何可选服务。之后，你可以随时在设置页面点击**随时添加更多**，然后选择**更多来源**，例如Slack、WhatsApp、GitHub、[Telegram](telegram.md)和[Codex](hand-to-agent.md)。有帮助时，控制面板也会推荐来源，例如收到更多GitHub邮件后推荐连接GitHub。

Machine准备就绪后，页面顶部会显示**打开你的控制面板**。要接收通知，请将The Machine添加到手机主屏幕：请参阅[安装应用并开启通知](phone-app.md)。

## 申请添加来源

找不到需要的来源？在**来源**页面的**申请添加来源**下，写明服务名称和要读取的内容，然后点击**开始构建**。你的AI会在你的Machine上构建并测试这个来源。如果你选择分享，The Machine会帮你把它分享到GitHub，供所有人使用。无需GitHub账号；[连接GitHub](github.md)即可获得署名。

## 稍后继续

你的设置页面会一直保留在app.themachine.computer/setup。你可以随时在这里添加或移除来源。在控制面板中，点击**设置**，然后选择**打开账号**。
