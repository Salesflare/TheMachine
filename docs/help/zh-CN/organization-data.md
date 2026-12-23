---
title: 组织详情
area: graph
summary: 按网址查询每个组织的行业、规模、地点和徽标。
covers: enrichment
code: enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 5d8d83739f6bbe60
---
## 详情来源

- 使用托管版Machine时，系统会免费为你查询组织详情。
- 在你自己的电脑上，这项功能默认关闭。添加查询服务的密钥后即可启用，例如Apollo、People Data Labs或Hunter。请参阅[配置指南](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md)。

系统只会发送组织的网址，不会发送你的消息，也不会发送你在那里认识的人。托管版Machine或The Machine Network上的Machine每天最多查询1,000个组织，其他情况每天最多查询50个。每条详情每90天更新一次。gmail.com等常见网站和邮件服务商不会被查询。个人信息有单独的查询方式，请参阅[职位和照片](people.md#job-title-and-photo)。

如果查询结果没有徽标，The Machine会使用组织网站指定的图标，并将其保存在你的Machine上。没有任何徽标服务会知道你与哪些组织有往来。如果同时有徽标和图标，待办条目旁等小区域会显示方形图标。

如果查询结果中有组织专长，组织描述下方最多会显示5项。你也可以按专长筛选组织列表：点击**筛选**，再点击**专长**。如果查询某个人时也查到了其公司的详情，这些详情会补充到组织信息中，因此无需单独查询该组织。最近90天内查询的详情会保持不变。

## 更正错误信息

在组织页面上：

- 点击**编辑**可更改名称、行业、规模、地点、成立年份、描述、网站、LinkedIn、备注，以及组织对你的意义。你所做的更改会保留。清空某个字段即可重新使用查询结果。
- 如果查到了错误的公司，请在**编辑**中点击**公司选错了，清除详情**。
- 清除详情后会显示**再查一次**，点击即可获取最新详情。
