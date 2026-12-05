---
title: Google Tasks
area: connections
summary: 将未完成的Google Tasks任务同步到The Machine，也能在这里查看待办。在任一处完成，另一处也会同步完成。
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b02c4e22d47cc0d1
---
## 转移任务

连接Google Tasks，即可导入列表中的未完成任务。任务标题和截止日期也会一并导入。每项任务会根据内容归入工作或个人，就像你添加的待办一样。将任务放入**工作 - The Machine**或**个人 - The Machine**，它就会归入对应类别，任务卡片上会显示**工作和个人**。最近完成的任务会保留作参考，不会变成待办。

在这两个列表之间移动任务，相应的待办也会移动。Google Tasks不会与工作Fleet共享。

较大的列表可能需要多轮同步。导入完成后，**动态**会显示新增了多少条待办。之后，新任务以及截止日期为今天或近期已逾期的任务，会在需要时同步进来。通过Gmail邮件创建的任务会链接回邮件。如果该对话中已经有来自同一Gmail地址的未完成待办，这项任务就会合并到其中。

## 同步内容

- 在Google Tasks中完成任务，会关闭这里对应的待办。点击**撤销**即可恢复。
- 在Google Tasks中重新打开任务，这里的待办也可能重新打开。未完成任务的标题或截止日期有变更时，这里也会同步更新。
- 在Google Tasks中删除自己的任务会断开关联，但这里的待办仍会保留。

## 在Google Tasks中查看待办

**待你处理**中的待办也会显示在Google Tasks中，并附带截止日期，以及指向待办的链接。链接位于任务备注中：个人待办会放在名为**个人 - The Machine**的列表中，工作待办会放在**工作 - The Machine**中。你可以重命名这些列表。尚不能确定所属类别的待办会先归入工作，确定类别后再移动。

待办消息中的内容仍会保留在这里。将副本移到其他列表也会保留链接，前提是备注中仍有该链接。

- 在这里将待办标记为已完成或不需要，会完成Google Tasks中的任务，包括你自己创建并关闭的任务。点击**撤销**即可在Google Tasks中重新打开任务。Google Tasks中的内容不会被删除。
- 在Google Tasks中删除副本，会将这里对应的待办标记为不需要，你可以点击**撤销**恢复。
- 在Google Tasks中完成任务，也会关闭这里对应的待办，和你自己创建的任务一样。

如果连接了多个任务应用（Google Tasks和Todoist，或两个Google Tasks账号），每个应用都会收到所有待办。在一个应用中完成待办，会关闭这里的待办，也会关闭其他应用中的副本。

如需停止同步，请在**详情**中关闭**添加并关闭任务**。任务仍会导入。重新开启后，只有你之后决定同步的内容才会发送到Google Tasks。

## 连接

在**连接**中点击**+ 添加**，选择Google Tasks，然后点击**使用Google登录**并允许访问任务。只有在添加Google Tasks时，Google才会单独请求此权限。首次登录Google时不会请求此权限。如果选择不允许，其他内容不会受影响：Gmail和Calendar仍会照常保持连接。如果你自行运行The Machine，请先将它与你的账号配对。

## 移除

在**连接**中打开Google Tasks，然后依次点击**详情**和**断开连接**。这只会撤销访问任务的权限，Gmail和Calendar仍会保持连接。已导入的待办会保留在这里，Google Tasks列表也不会改变。
