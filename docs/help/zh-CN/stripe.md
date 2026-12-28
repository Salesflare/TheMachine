---
title: Stripe
area: connections
summary: 失败付款、争议、取消和大额新订阅。只读取信息。
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 7380af1e4ab5a608
---
## 会读取哪些内容

Stripe账号中可能需要你处理的事件：失败付款、争议、取消和大额新订阅，以及对应的客户。客户的电子邮件地址会将事件关联到[Graph](graph.md)中的该客户及其组织。

失败付款会说明付款用途（首次付款、续订）以及Stripe何时会重试。它不会说明银行卡被拒的原因：Stripe的事件不包含这个信息，你需要在Stripe中打开事件查看原因。

在你自己连接的Stripe账号中，如果Stripe不会再重试，失败付款就会变成待办；如果争议需要回复，也会变成待办。几个金额较小的事件可能会合并为一个待办。如果Stripe仍在重试，或者队友已经在处理，就不会生成待办。失败付款或争议不会将待办标记为已完成。在队友与你共享的账号中，这些事项由队友处理。

你的Machine每15分钟读取一次新事件。要立即读取，请在**待办**中点击**立即检查**。

## 可以执行哪些操作

它不会在Stripe中执行任何操作，也不会退款、重试或更改任何内容。它只申请读取权限，安装前Stripe会显示这一点。

## 连接Stripe

使用Stripe登录，这是最简单的方式：

1. 在控制面板中依次点击**连接**、**客户**和Stripe。或者，在托管式Machine的设置页面app.themachine.computer/setup中点击**更多来源**，再选择Stripe。在自己的电脑上，需要先将Machine与你的账号配对。
2. 点击**使用Stripe登录**。Stripe会询问要连接哪个账号，并显示The Machine可以读取的内容。
3. 点击**安装**。你会回到原来的页面，Stripe也就连接好了。

在自己的电脑上，也可以粘贴受限密钥：

1. 在Stripe中创建受限密钥，为Events、Customers和Account开启Read权限，其他所有项目都设为None。为查看争议对应的客户，还要为Charges开启Read权限。
2. 在Settings>Business details中找到你的账号ID（acct_...）。
3. 如上所述打开Stripe（或运行`assistant connect stripe`），打开**也可以粘贴受限密钥**，粘贴账号ID和密钥，然后点击**连接**。

在自己的电脑上，如果暂时无法使用“使用Stripe登录”，连接页面会说明原因，并直接打开此表单。

## 为团队连接一次

在工作Fleet中，所有者或管理员只需连接一次Stripe，就能与团队共享：

1. 在自己的Machine上连接Stripe（见上文）。Fleet选项卡中的**分享的连接**框里也有**连接Stripe**。
2. 在Fleet选项卡中打开**分享Stripe**。默认选中所有人，取消选中不应获得连接的成员，然后点击**分享**。

队友的Machine之后也可以读取Stripe。连接页面会显示分享者，只有Fleet管理员可以更改或停止共享。你的Machine每小时会续期他们的访问权限，因此你的Machine关闭期间，他们的Stripe会暂停。队友不会获得你的登录信息。再次使用Stripe登录不会取消共享。详情请参阅[Fleet](fleet.md)。

如果你共享的是粘贴的密钥，队友可能仍保留着这个密钥。因此，使用Stripe登录会在原密钥旁添加登录连接，密钥仍会继续共享。要切换方式，请先点击**停止分享**，再在Stripe中撤销密钥，然后分享登录连接。

如果队友也自行连接了同一个Stripe账号，只会读取一次：共享的连接会暂时停用。

如果Stripe是通过某项服务连接的，而该服务使用同一个密钥连接其他应用，就无法共享。请直接为团队连接Stripe。

## 移除Stripe

- 在控制面板中点击**连接**，打开Stripe，点击**详情**，再点击**断开连接**。已经导入的内容会保留。
  再次连接同一个账号后会接着之前的进度继续，不会重复导入内容。
- 在托管式Machine上，也可以在设置页面中点击Stripe旁边的**移除**。
- 如果Stripe已与Fleet共享，请先在Fleet选项卡中点击**停止分享**。

## 在Stripe中撤销访问权限

- 使用Stripe登录：在Stripe中依次打开Settings、Installed apps，然后卸载The Machine。访问权限会立即失效。在托管式Machine上，Stripe通常会在几分钟内自动断开连接。在自己的电脑上，或通过Fleet共享时，连接仍会显示在列表中，并会要求你重新登录，直到你断开连接。
- 使用受限密钥：在Stripe中依次打开Developers、API keys，然后删除或轮换密钥。
