---
title: Microsoft To Do
area: connections
summary: 将未完成的Microsoft To Do任务导入The Machine，也可以在这里查看待办。无论在哪边完成，两边都会同步完成。
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: a23d1220e4cd0fd7
---
## 导入任务

连接Microsoft To Do，即可导入你自己列表中未完成的任务。无需先导出。任务标题和截止日期也会一并导入。共享列表不会导入。最近完成的任务会保留作参考，但不会变成待办。

较大的列表可能需要分几轮导入。导入完成后，**动态**会显示导入了多少待办。之后，新任务以及截止日期为今天或最近已逾期的任务，会在需要时导入。标记的邮件会链接回Outlook。如果同一对话已经有来自已连接Outlook邮箱的未完成待办，该任务会并入这个待办。

## 同步内容

- 在Microsoft To Do中完成任务后，这里的待办也会关闭。点击**撤销**即可恢复。
- 在Microsoft To Do中重新打开任务后，这里的待办也可能重新打开。未完成任务的标题或截止日期有变更时，这里也会同步更新。
- 在Microsoft To Do中删除自己的任务后，链接会断开，但这里的待办会保留。

## 在Microsoft To Do中查看待办

**待你处理**中的待办也会显示在Microsoft To Do中，并附带截止日期和返回待办的链接：个人待办会放在名为**Personal - The Machine**的列表中，工作待办会放在**Work - The Machine**中。你可以重命名这些列表。暂时无法确定所属类别的待办会先放到Work，确定类别后再移动。

待办中的消息内容会保留在这里。之前名为**The Machine**的列表会改名为**Work - The Machine**，其中的任务也会保留。

待办离开**待你处理**后（例如等待他人处理，或被你设为稍后处理），它在Microsoft To Do中的副本会标记为已完成；待办回到这里后，副本会重新打开。如果其中一个列表是共享列表，就不会在那里创建副本。将副本移到你自己的其他非共享列表中，链接仍会保留。将任务移到共享列表，或共享它所在的列表后，你的Machine就不会再更改它。

- 在这里将待办标记为已完成或不需要，会完成Microsoft To Do中的任务，包括你自己创建并亲自关闭的任务。点击**撤销**后，任务会在Microsoft To Do中重新打开。你自己创建的任务绝不会从Microsoft To Do中删除。Microsoft To Do无法在列表之间移动任务，因此待办类别变更时，会在另一个列表中重新创建副本，并移除旧副本。你添加了备注、提醒或文件的副本会留在原处。
- 在Microsoft To Do中删除副本后，这里的待办会标记为不需要，并显示**撤销**选项。
- 在Microsoft To Do中完成任务后，这里的待办也会关闭，和你自己创建的任务一样。

连接多个任务应用时（例如Microsoft To Do和Todoist，或两个Microsoft To Do账号），每个应用都会收到所有待办。在一个应用中完成待办后，这里的待办会关闭，其他应用中的副本也会关闭。

如需停止同步，请在**详情**中关闭**可以执行操作**。你的任务仍会导入。再次开启后，只有你从那时起作出的选择会同步到Microsoft To Do。

## 连接

在**连接**中点击**+ 添加**，选择Microsoft To Do，然后点击**使用Microsoft登录**并允许访问。你可以使用个人、工作或学校账号。在托管的Machine上，也可以在设置页面的**更多来源**中找到它。如果你自行运行The Machine，请先将它与你的账号配对。

## 移除

在**连接**中打开Microsoft To Do，然后依次点击**详情**和**断开连接**。在托管的Machine上，请在设置页面点击**移除**。已经导入的待办会保留在这里，Microsoft To Do中的列表也会保持不变。
