---
title: Stripe
area: connections
summary: 付款失败、争议、取消订阅和新订阅金额较大的通知。它只能读取信息。
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## 它会读取什么

你的Stripe账号中可能需要你处理的事件：付款失败、争议、取消订阅和新订阅金额较大的通知，以及相关客户。客户的邮箱会将事件关联到[Graph](graph.md)中的对应人员和组织。

付款失败事件会说明付款用途（首次付款、续订）以及Stripe何时会再次尝试付款。它不会说明银行卡被拒的原因：Stripe事件不会提供这项信息。如需了解原因，请在Stripe中打开该事件。

## 它能做什么

它不会在Stripe中执行任何操作，也不会退款、重试付款或修改任何内容。它只请求读取权限，安装前Stripe会显示这一点。

## 连接

通过Stripe登录，这是最简单的方式：

1. 在控制面板中依次点击**连接**、**客户**、Stripe。或者，在托管的Machine的设置页面 app.themachine.computer/setup 中点击**更多来源**，再选择Stripe。在自己的电脑上，请先将它与你的账号配对。
2. 点击**使用Stripe登录**。Stripe会询问要连接哪个账号，并显示The Machine可以读取的内容。
3. 点击**安装**。你会回到原来的页面，Stripe也已连接。

在自己的电脑上，也可以改为粘贴受限密钥：

1. 在Stripe中创建受限密钥：为Events、Customers和Account设置Read，其他所有项目设置为None。
2. 在“设置”>“企业详情”中找到你的账号ID（acct_...）。
3. 按上述步骤打开Stripe（或运行`assistant connect stripe`），点击**也可以粘贴受限密钥**，粘贴账号ID和密钥，然后点击**连接**。

在自己的电脑上，如果暂时无法使用“使用Stripe登录”，连接页面会说明情况，并直接打开此表单。

## 为团队连接一次

在工作Fleet中，所有者或管理员可以连接一次Stripe，然后与团队共享：

1. 在自己的Machine上连接Stripe（见上文）。Fleet标签页的**共享连接**框中也有**连接Stripe**。
2. 在Fleet标签页中打开**分享Stripe**。默认选中所有人；取消勾选不应获得连接的人，然后点击**分享**。

队友的Machine随后也能读取Stripe数据。连接页面会显示分享者，只有Fleet管理员可以修改或停止共享。你的Machine每小时都会续期他们的访问权限；你的Machine关闭期间，他们无法访问Stripe。没人会获得你的登录信息。再次通过Stripe登录不会取消共享。详情请见：[Fleets](fleet.md)。

如果分享的是粘贴的密钥，队友可能仍持有该密钥。因此，通过Stripe登录会在原密钥旁添加登录连接，密钥仍会继续共享。如要切换，先点击**停止分享**，再在Stripe中撤销密钥，最后分享登录连接。

如果队友也自行连接了同一个Stripe账号，数据只会读取一次，共享连接会暂停使用。

如果Stripe是通过某项服务连接的，而该服务使用同一个密钥连接其他应用，则无法共享。请直接连接Stripe，再与团队共享。

## 移除连接

- 在控制面板中点击**连接**，打开Stripe，点击**详情**，然后点击**断开连接**。已导入的内容会保留。
- 在托管的Machine上，如果你通过Stripe登录，页面会显示**断开连接 ↗**，点击后会打开设置页面，再点击旁边的**移除**。
- 如果已与Fleet共享，请先在Fleet标签页点击**停止分享**。

## 在Stripe中撤销访问权限

- 如果你通过Stripe登录，请在Stripe中打开“设置”>“已安装的应用”，然后移除The Machine。
- 如果使用受限密钥，请在Stripe中打开“开发者”>“API密钥”，然后删除或轮换该密钥。
