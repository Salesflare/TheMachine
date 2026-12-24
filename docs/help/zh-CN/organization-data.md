---
title: 组织详情
area: graph
summary: 通过网址查询每家组织的行业、规模、所在地和Logo。
covers: enrichment
code: machine/sources/enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 2e38f4609fd17456
---
## 详情来源

- 使用托管版Machine时，系统会免费为你查询组织详情。
- 在自己的电脑上使用时，默认关闭。添加查询服务的密钥后即可启用，例如Apollo、People Data Labs或Hunter。请参阅[配置指南](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md)。

系统只会发送组织的网址，不会发送你的消息，也不会发送你认识的人。托管版Machine或The Machine Network上的Machine每天最多查询1,000次，其他情况每天最多查询50次。每项详情每90天更新一次。常见网站和邮件服务商（如gmail.com）不会被查询。人物信息另有查询方式，请参阅[职位和照片](people.md#job-title-and-photo)。

如果查询结果没有Logo，The Machine会使用组织网站指定的图标，并将其保存在你的Machine上。没有任何Logo服务会知道你与哪些组织有往来。如果两者都有，待办事项等小区域会显示方形图标。

如果查询结果包含组织的专长，组织描述下方最多会显示5项，你也可以在“组织”列表中按专长筛选：点击**筛选**，然后选择**专长**。如果查询某个人时同时获取了其公司的详情，这些信息也会填入对应组织，无需单独查询该组织。过去90天内查询的详情会保持不变。

## 更正错误信息

在组织页面中：

- 点击**编辑**，修改名称、行业、规模、所在地、成立年份、描述、网站、LinkedIn、备注以及你与该组织的关系。修改会保留。清空字段即可重新使用查询结果。
- 如果选错了公司，请在**编辑**中点击**公司选错了，清除详情**。
- 清除后会显示**再查一次**，点击即可获取最新详情。
