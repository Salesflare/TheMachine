---
title: Stripe
area: connections
summary: 失败付款、争议、取消和金额较大的新订阅。它只读取数据。
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## 它会读取哪些内容

你的Stripe账号中可能需要你处理的事件：失败付款、争议、取消和金额较大的新订阅，以及相关客户。客户的邮箱会将事件关联到[Graph](graph.md)中的那个人及其组织。

失败付款事件会说明付款用途（首次付款、续费）以及Stripe何时会再次尝试付款。但不会说明银行卡被拒的原因：Stripe的事件不会提供这项信息，需要在Stripe中打开事件查看原因。

你的Machine每15分钟读取一次新事件。如要立即读取，请点击**待办**中的**立即检查**。

## 它能做什么

它不会在Stripe中执行任何操作，也不会退款、重试付款或更改任何内容。它只请求读取权限，安装前Stripe会显示这一点。

## 连接

使用Stripe登录，轻松完成连接：

1. 在控制面板中，依次点击**连接**、**客户**、Stripe。如果使用托管版Machine，也可以在app.themachine.computer/setup的设置页面中点击**更多来源**，然后选择Stripe。使用自己的电脑时，请先将Machine与你的账号配对。
2. 点击**使用Stripe登录**。Stripe会询问要连接哪个账号，并显示The Machine可以读取的内容。
3. 点击**安装**。你会返回原来的页面，Stripe也已连接。

使用自己的电脑时，也可以粘贴受限密钥：

1. 在Stripe中创建受限密钥，为Events、Customers和Account设置Read权限，其他所有项目都设为None。
2. 在“设置”>“商家详情”中找到你的账号ID（acct_...）。
3. 按照上述步骤打开Stripe（或运行`assistant connect stripe`），点击**也可以粘贴受限密钥**，粘贴账号ID和密钥，然后点击**连接**。

使用自己的电脑时，如果暂时无法使用“使用Stripe登录”，**连接**会显示提示，并直接打开此表单。

## 为团队连接一次

在工作Fleet中，所有者或管理员只需连接一次Stripe，然后分享给团队：

1. 在你自己的Machine上连接Stripe（见上文）。Fleet标签页中的**共享连接**框也有**连接Stripe**。
2. 在Fleet标签页中，打开**分享Stripe**。默认会选中所有人，取消选中不应获得连接的成员，然后点击**分享**。

之后，队友的Machine也可以读取Stripe。**连接**会显示分享者，只有Fleet管理员可以更改或停止分享。你的Machine每小时会续期一次他们的访问权限，因此当你的Machine关闭时，他们的Stripe访问也会暂停。任何人都无法获得你的登录信息。再次使用Stripe登录不会取消分享。详情请参阅[Fleet](fleet.md)。

如果分享的是已粘贴的密钥，队友可能仍持有该密钥，因此使用Stripe登录会在密钥旁添加登录方式，密钥仍会保持分享状态。如要切换，先点击**停止分享**，在Stripe中撤销密钥，然后再分享登录方式。

如果队友也自行连接了同一个Stripe账号，数据只会读取一次，共享的连接会暂停使用。

如果Stripe是通过某项服务连接的，且同一个密钥也能打开其他应用，就无法分享。请直接为团队连接Stripe。

## 移除连接

- 在控制面板中，依次点击**连接**、Stripe、**详情**和**断开连接**。已经导入的内容会保留。
- 使用托管版Machine时，也可以在设置页面中点击它旁边的**移除**。
- 如果已分享给Fleet，请先在Fleet标签页中点击**停止分享**。

## 在Stripe中撤销访问权限

- 使用Stripe登录：在Stripe中依次打开“设置”、“已安装的应用”，然后卸载The Machine。访问权限会立即失效。使用托管版Machine时，Stripe通常会在几分钟内自动断开连接。使用自己的电脑或已分享给Fleet时，连接仍会显示，并会要求你重新登录，直到你断开连接。
- 使用受限密钥：在Stripe中依次打开“开发者”、“API密钥”，然后删除或轮换该密钥。
