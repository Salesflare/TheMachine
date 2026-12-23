---
title: LeadDelta
area: connections
summary: 将LinkedIn连接人的邮箱、电话和职位信息添加到你已认识的人身上。它只读取数据。
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## 读取哪些信息

LeadDelta保存的LinkedIn连接人信息：姓名、邮箱地址、电话、职位、公司和所在地。它大约每天读取一次完整列表。

它只会把信息添加到[Graph](graph.md)中已有的人身上，不会添加新人。它会先按邮箱地址匹配；如果Graph中只有一个人、连接人列表中也只有一个人使用该姓名，则按姓名匹配。匹配后，会添加对方的职位、公司、所在地、电话和邮箱地址。这样，对方之后发来的邮件就会从第一封邮件开始归到这个人名下。

如果某人的职位或公司发生变化，他们的个人资料页会显示一次，文案与LinkedIn连接人填写的相同。它不会导入邮件，也不会创建待办。

## 它能做什么

LeadDelta不会执行任何操作。它只读取数据，不会修改、标记或删除联系人。

## 它需要什么

需要LeadDelta付费套餐提供的API密钥。LeadDelta不支持应用登录，只提供这个密钥。这个密钥也可能修改你的LeadDelta数据，因此The Machine只会请求读取联系人列表。

## 连接

1. 在LeadDelta中，依次点击**集成**、**API密钥**、**生成API密钥**。复制密钥。
2. 在控制面板中，依次点击**连接**、**客户**，然后选择LeadDelta。或者，在托管版Machine的设置页面app.themachine.computer/setup中，点击**更多来源**，然后选择LeadDelta。在自己的电脑上，`assistant connect leaddelta`也会提示你输入密钥。
3. 粘贴密钥，然后点击**连接**。

系统会立即检查密钥。如果LeadDelta之后不再接受这个密钥，你可以在**连接**中打开LeadDelta并输入新密钥。

## 移除

- 在控制面板中，点击**连接**，打开LeadDelta，点击**详情**，然后点击**断开连接**。已经添加的信息会保留。
- 如果使用托管版Machine，也可以在设置页面中点击它旁边的**移除**。
- 在某个人的页面上点击**永久删除**，也会移除LeadDelta添加的相关信息；下次读取时，这些信息不会重新添加。

## 在LeadDelta中撤销密钥

在LeadDelta中，依次点击**集成**、**API密钥**，然后创建新密钥或移除密钥。
