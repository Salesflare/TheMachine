---
title: Google Tasks
area: connections
summary: 将未完成的Google Tasks导入The Machine，也能在这里查看待办。在任一端完成，另一端也会同步完成。
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: ea478cbb708525ce
---
## 导入你的任务

连接Google Tasks，即可导入列表中的未完成任务，包括任务标题和截止日期。最近完成的任务会保留，供你查看背景信息，但不会变成待办。

较大的列表可能需要分几轮导入。导入完成后，**动态**会显示导入了多少待办。之后，新任务以及截止日期为今天或最近已逾期的任务，也会在需要时导入。你从Gmail邮件创建的任务会链接回原邮件。如果同一封邮件对话中，已经有来自同一Gmail地址的未完成待办，这个任务会合并到其中。

## 同步内容

- 在Google Tasks中完成任务后，这里的待办也会关闭。点击**撤销**即可恢复。
- 在Google Tasks中重新打开任务，这里的待办也可能随之重新打开。未完成任务的标题或截止日期有变更时，这里也会同步更新。
- 在Google Tasks中删除自己的任务会断开链接，但这里的待办会保留。

## Google Tasks中的待办

**待你处理**中的待办也会显示在Google Tasks中，并附上截止日期，以及指向待办的链接。链接位于任务备注中：个人待办会放在名为**个人 - The Machine**的列表中，工作待办会放在**工作 - The Machine**中。你可以重命名这些列表。还不确定所属范围的待办会先放到“工作”列表，确定范围后再移到对应列表。

待办消息的内容会保留在这里。将副本移到其他列表时，只要备注中保留了链接，链接就不会断开。

- 在这里将待办标记为已完成或不需要，会完成Google Tasks中的任务，包括你自己创建并手动关闭的任务。点击**撤销**可在Google Tasks中重新打开任务。Google Tasks中不会删除任何内容。
- 在Google Tasks中删除副本，会将这里的待办标记为不需要，你可以点击**撤销**恢复。
- 在Google Tasks中完成任务后，这里的待办也会关闭，和你自己创建的任务一样。

连接多个任务应用时（例如Google Tasks和Todoist，或两个Google Tasks账号），每个应用都会收到所有待办。在一个应用中完成待办后，这里的待办以及其他应用中的副本也会关闭。

如要停止同步，请在**详情**下关闭**可以执行操作**。你的任务仍会导入。重新开启后，只有之后由你决定的待办才会同步到Google Tasks。

## 连接

在**连接**中点击**+ 添加**，选择Google Tasks，然后点击**使用Google登录**并允许访问你的任务。只有在添加Google Tasks时，Google才会单独请求此权限。首次使用Google登录时不会包含此权限。如果你拒绝，其他内容不会改变：Gmail和Calendar仍会保持连接。如果你自行运行The Machine，请先将它与你的账号配对。

## 移除

在**连接**中打开Google Tasks，然后依次点击**详情**和**断开连接**。这只会撤销对任务的访问权限，Gmail和Calendar仍会保持连接。已导入的待办会保留在这里，Google Tasks中的列表也不会改变。
