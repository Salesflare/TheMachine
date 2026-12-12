---
title: 设置托管版Machine
area: getting-started
summary: 登录、开启免费试用、连接邮箱并选择AI。几分钟即可完成。
code: onboarding.py, dashboard.html
site: Mail and Calendar, Your AI, Continue with Google, Continue with Microsoft, Turn on, Add more any time, More sources, Open your dashboard, Sources, Ask for a source, Build it, Add a passkey, Use an authenticator app instead, Add to Claude, Back, Start free trial, Skip for now
order: 1
translated: 88d842a3c7a98d56
---
托管版Machine运行在欧盟的云端，仅供你使用。我们会让它持续运行并保持更新。

## 注册

1. 前往app.themachine.computer，点击**使用Google继续**或**使用Microsoft继续**。系统会为你创建账号。使用Google时，同一页面会请求访问你的Gmail和日历。允许访问后，邮箱就会连接好，无需再经过Google的第二个页面。 没有勾选Gmail？下一个页面会再请求一次。点击**暂时跳过**可稍后再连接。
2. 选择Machine的规格和地址。前{trial_days}天免费，试用期结束前不会扣费。如果设置过程中没有要求填写银行卡，请在试用期结束前前往账号页面添加。
3. 点击**添加通行密钥**，然后使用指纹、面容或设备PIN码。如果更想使用身份验证器应用，请打开**改用身份验证器应用**，扫描二维码，输入6位数字，然后点击**开启**。

如果你是从ChatGPT或Claude中的The Machine开始使用，请在设置通行密钥后点击**开始免费试用**。系统会使用Included AI为你设置Machine，无需选择AI，然后完成连接。之后可以随时在**设置**中的**模型**切换到ChatGPT或Claude登录。请在设置页面连接邮箱。

## 设置页面

设置过程分步进行，每个页面一个步骤：套餐、通行密钥，然后是**邮箱和日历**和**你的AI**。页面顶部会显示当前步骤。你的Machine会在后台启动，无需等待。

1. **邮箱和日历**：点击**连接Google**或**连接Microsoft**。系统会默认使用你注册时使用的账号。如果你注册时已允许访问Gmail和日历，设置会跳过此步骤，直接进入AI设置。工作或个人账号类型会根据邮箱地址确定，之后可以在账号页面更改。请参阅[Gmail](gmail.md)和[Microsoft](microsoft.md)。
2. **你的AI**：使用ChatGPT或Claude登录，或者粘贴AI服务提供商提供的密钥。使用Claude时，请粘贴Claude页面上的代码。如果没有套餐，可以开通ChatGPT或Claude，也可以使用密钥：此步骤会链接到各服务提供商的密钥页面，费用由服务提供商按使用量收取。请参阅[ChatGPT](chatgpt.md)。
点击**返回**或使用浏览器的返回按钮，即可回到上一步。邮箱和AI都连接成功后，系统会带你进入控制面板。

你的第一批待办会显示在那里：你的Machine会先检查最新邮件，再检查最近7天的邮件。如果没有需要你处理的内容，系统会告知你读取了哪些内容，以及接下来可以连接什么。如果检查失败，系统会在几分钟内重试；如果一直失败，列表会显示相关提示。

设置过程不会询问任何可选项。之后，你可以随时在设置页面点击**随时添加更多**，查看**更多来源**，例如Slack、WhatsApp、GitHub、[Telegram](telegram.md)和[Codex](hand-to-agent.md)。有帮助时，控制面板也会推荐来源，例如邮件持续收到GitHub相关内容时，会推荐连接GitHub。

Machine准备就绪后，页面顶部会显示**打开你的控制面板**。点击**添加到Claude**，即可向Claude询问邮件和待办相关内容。要接收通知，请将The Machine添加到手机主屏幕。请参阅[安装应用并开启通知](phone-app.md)。

## 申请添加来源

找不到需要的来源？在**来源**页面的**申请添加来源**下，写明服务名称以及要读取的内容，然后点击**开始构建**。你的AI会在你的Machine上构建并测试该来源。如果你选择分享，The Machine会帮你将它发布到GitHub，供所有人使用。无需GitHub账号；如需署名，请[连接GitHub](github.md)。

## 稍后回来

你可以随时通过app.themachine.computer/setup打开设置页面，并在此添加或移除来源。在控制面板中，**设置**里有**打开账号**。
