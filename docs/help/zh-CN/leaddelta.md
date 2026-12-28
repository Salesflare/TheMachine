---
title: LeadDelta
area: connections
summary: LinkedIn联系人的邮箱、电话和职位信息，会添加到你已认识的人名下。它只读取数据。
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## 读取哪些内容

LeadDelta保存的LinkedIn联系人信息：姓名、邮箱地址、电话、职位、公司和所在地。它大约每天读取一次完整列表。

它只会把信息添加到[Graph](graph.md)中已有的人名下，不会添加新人。它会先按邮箱地址匹配；如果Graph中只有一个人、联系人列表中也只有一个人拥有该姓名，则按姓名匹配。匹配成功后，会为这个人添加职位、公司、所在地、电话和邮箱地址。这样，之后收到他们发来的邮件时，从第一封邮件起就能识别出发件人是谁。

如果某人的职位或公司发生变化，其页面会显示一次变更，格式与LinkedIn联系人撰写的那行内容相同。它不会导入消息，也不会创建待办。

## 可以执行哪些操作

它不会在LeadDelta中执行任何操作。它只读取数据，不会更改联系人、添加标签或删除联系人。

## 需要提供什么

LeadDelta付费套餐提供的API密钥。LeadDelta不支持应用登录，只能使用这个密钥。这个密钥也可能更改你的LeadDelta数据，因此The Machine只会请求访问联系人列表。

## 连接

1. 在LeadDelta中，依次点击**集成**、**API密钥**、**生成API密钥**，然后复制密钥。
2. 在仪表板中，依次点击**连接**、**客户**、LeadDelta。或者，在托管Machine的设置页面app.themachine.computer/setup中，点击**更多来源**，再选择LeadDelta。在自己的电脑上，`assistant connect leaddelta`也会要求你提供密钥。
3. 粘贴密钥，然后点击**连接**。

系统会立即验证密钥。如果LeadDelta之后不再接受该密钥，**连接**中的LeadDelta会提示你提供新密钥。

## 移除

- 在仪表板中，点击**连接**，打开LeadDelta，选择**详情**，然后点击**断开连接**。已经添加的信息会保留。
- 使用托管Machine时，也可以在设置页面中点击它旁边的**移除**。
- 在某人的页面点击**永久删除**，也会移除LeadDelta添加的该联系人的信息。下次读取时，这些信息不会重新添加。

## 在LeadDelta中撤销密钥

在LeadDelta中，依次点击**集成**、**API密钥**，然后生成新密钥或移除该密钥。
