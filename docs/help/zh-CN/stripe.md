---
title: Stripe
area: connections
summary: 失败付款、争议、取消订阅和新增的大额订阅。只能读取信息。
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 60538f290ede889c
---
## 可读取的信息

你的Stripe账号中可能需要你处理的事件：失败付款、争议、取消订阅和新增的大额订阅，以及相关客户。客户的邮箱会将事件关联到[Graph](graph.md)中的此人及其组织。

失败付款事件会说明付款用途（首次付款或续费）以及Stripe何时会重试，但不会说明银行卡被拒的原因。Stripe事件中不包含该信息，如需了解原因，请在Stripe中打开事件。

在你自己连接的Stripe账号中，如果Stripe不再重试，失败付款会生成一条待办；如果争议需要回复，也会生成一条待办。几笔金额较小的付款可能会合并为一条待办。如果Stripe仍在重试，或队友已经在处理，就不会生成待办。失败付款或争议都不会将待办标记为已完成。在队友与你共享的账号中，这些事件由队友处理。

你的Machine每15分钟读取一次新事件。要立即读取，请在**待办**中点击**立即检查**。

## 能做什么

它不会在Stripe中执行任何操作，也不会退款、重试或更改任何内容。它只申请读取权限，安装前Stripe会显示这一点。

## 连接

使用Stripe登录即可轻松连接：

1. 在控制面板中依次点击**连接**、**客户**、Stripe。或者，在托管版Machine的设置页面 app.themachine.computer/setup 中点击**更多来源**、Stripe。在自己的电脑上，请先将Machine与你的账号配对。
2. 点击**使用Stripe登录**。Stripe会询问要连接哪个账号，并显示The Machine可以读取的内容。
3. 点击**安装**。你会返回刚才的页面，Stripe也就连接好了。

在自己的电脑上，也可以粘贴受限密钥：

1. 在Stripe中创建受限密钥，将Events、Customers和Account的权限设为Read，其他所有权限设为None。将Charges的权限设为Read，才能查看争议涉及的客户。
2. 在“设置”>“业务详情”中找到你的账号ID（acct_...）。
3. 按上述步骤打开Stripe（或运行`assistant connect stripe`），点击**也可以粘贴受限密钥**，粘贴账号ID和密钥，然后点击**连接**。

在自己的电脑上，如果暂时无法使用“使用Stripe登录”，连接页面会显示这一点，并直接打开此表单。

## 为团队连接一次

在工作Fleet中，所有者或管理员只需连接一次Stripe，然后与团队共享：

1. 在自己的Machine上连接Stripe（见上文）。Fleet标签页的**共享连接**框中也有**连接Stripe**。
2. 在Fleet标签页中打开**分享Stripe**。默认会勾选所有人，取消勾选不应获得访问权限的人，然后点击**分享**。

队友的Machine也可以读取这些信息。连接页面会显示分享者，只有Fleet管理员可以更改或停止共享。你的Machine每小时会续期他们的访问权限，因此在Machine关闭时，他们将无法访问Stripe。没人会获得你的登录凭据。再次使用Stripe登录不会取消共享。详情请见：[Fleet](fleet.md)。

如果共享的是粘贴的密钥，队友可能仍然持有该密钥。因此，使用Stripe登录会在现有密钥旁添加登录方式，密钥仍会保持共享。如要切换，先点击**停止分享**，在Stripe中撤销密钥，然后再分享登录方式。

如果队友也自行连接了同一个Stripe账号，系统只会读取一次，共享的连接会暂时停用。

如果Stripe是通过一个可用同一密钥连接其他应用的服务连接的，就无法共享。请改为直接为团队连接Stripe。

## 移除

- 在控制面板中点击**连接**，打开Stripe，依次点击**详情**和**断开连接**。已导入的信息会保留。
- 在托管版Machine上，也可以在设置页面中点击Stripe旁边的**移除**。
- 如果已与Fleet共享，请先在Fleet标签页中点击**停止分享**。

## 在Stripe中撤销访问权限

- 使用Stripe登录：在Stripe中依次打开“设置”、“已安装的应用”，然后卸载The Machine。访问权限会立即失效。在托管版Machine上，Stripe通常会在几分钟内自动断开连接。在自己的电脑上，或与Fleet共享时，连接仍会显示在列表中，并会提示你重新登录，直到你断开连接为止。
- 受限密钥：在Stripe中依次打开“开发者”、“API密钥”，然后删除或轮换密钥。
