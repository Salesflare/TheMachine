---
title: 仿冒发件人
area: security
summary: 如果邮件来自冒充你联系过的人的地址，相关待办会标明这一点，草稿也绝不会发给这个地址。
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## 能识别哪些情况

有些骗局会使用看起来像你认识的地址：`examp1e.com` 和 `example.com`、`example-billing.com`，只差一个字母，或有两个字母调换了位置。The Machine会将每个发件人的域名与​​你联系过的域名进行比较。

如果两个地址看起来很像，你曾主动给其中一个写过邮件、见过对方，或亲自设置过它，那么这个地址就是真的，即使另一个地址先给你写了邮件也是如此。如果没有这样的区别，较新的地址会被视为仿冒地址。

同一个名称使用不同后缀，例如 `example.nl` 和 `example.com`，代表的是同一个组织，不算仿冒。gmail.com 这类免费邮箱也不会被视为仿冒地址。

## 待办中的提示

涉及这类邮件的待办会明确说明，例如：“这不是Alex。邮件来自examp1e.com，而不是example.com。”发件人只会显示邮箱地址，不会显示头像，也不会链接到被冒充的人。

## The Machine不会做什么

- 绝不会在你的Graph中为仿冒发件人分配角色，也不会将其域名设为项目所属组织。
- 绝不会将仿冒发件人与被冒充的人合并，即使他们在同一个对话中使用相同的名称发邮件也不例外，也绝不会在**是同一个人？**下推荐他们。
- 准备好的回复会发送到记录中的地址，而不是仿冒地址。

你始终可以自己决定：仍然可以为他们分配角色、将他们合并，或向任何地址写邮件。
