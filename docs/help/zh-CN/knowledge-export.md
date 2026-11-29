---
title: 给另一个AI的知识
area: settings
summary: 把你的Machine学到的内容导出为普通文件，交给任何AI读取。
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9d357fb0d01b20af
---
你的Machine学到的一切都属于你。你可以把这些内容交给ChatGPT或Claude等其他AI，也可以自己留存。

## 导出

1. 在**设置**>**常规**>**导出**中，点击**给另一个AI的知识**旁边的**导出**。
2. **消息内容**默认关闭：只导出每项内容的来源和时间。开启后会一并导出消息内容。
3. 只有在需要导出仅你可见的项目、私密对话和谨慎Fleet时，才开启**私密且谨慎**。
4. 你也可以设置**密码短语**（至少10个字符）来加密文件。
5. 点击**下载**。文件只能下载一次。

托管版Machine和你自己电脑上的Machine，操作方式相同。

## 导出内容

- 人员、组织和项目：每项内容各有一个Markdown页面，并说明它们之间的关系。
- 事实和偏好：你的Machine对你和其他人的了解。
- 过往事实：已失效或被替代的内容，以及替代它的内容。你删除的事实不会导出。
- 规则、写作风格和签名：草稿遵循的内容。
- 技能：你的操作指南，以及启用或停用状态。
- 背景信息：团队简介、摘要、承诺和待办事项。
- 发生过的事：已完成的待办、你的Machine提出的建议、你的修改和决定、已发送的内容，以及后续结果。只有开启后才会包含消息内容。
- 来源：每项内容的来源，按ID和日期记录。

联系人和待办事项也会以电子表格（CSV）形式导出。顶部的README会告诉AI如何读取所有内容。你可以把zip文件上传给AI，作为知识文件或项目使用。

## 不会导出的内容

密码、密钥和登录信息不会导出。队友的数据、设置和照片也不会导出。如需迁移整个Machine，请参阅[迁移到另一台电脑](moving.md)。

开发者可查看[文件格式](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md)。
