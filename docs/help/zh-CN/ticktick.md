---
title: TickTick
area: connections
summary: 导入TickTick待办，让它们与你的待办保持同步。
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: ddb0528a8896bef9
---
## 连接TickTick

在**连接**中选择**+ 添加**，然后选择**TickTick**。如果有**使用TickTick登录**，请选择它。也可以打开TickTick的**设置**，依次选择**账号**和**API令牌**。复制令牌并粘贴到The Machine。要连接其他账号，请选择**再添加一个**。如果The Machine识别出某个账号已连接，就不会再次接受该账号的登录。

如果TickTick为你的登录设置了有效期，连接会在登录过期前一周提醒你重新连接。请使用同一个TickTick账号重新连接。如果The Machine无法确认这是同一个账号，就会保留旧的登录，并要求你改为添加另一个账号。

如果The Machine接管了你自建的TickTick连接，它仍然只会读取待办。开启**添加并关闭任务**，或重新连接，才能将更改同步回去。

断开TickTick连接时，The Machine会删除已保存的登录，并请求TickTick撤销它。你粘贴的API令牌在TickTick中仍然有效，直到你在那里更换它。

## 导入哪些内容

The Machine会读取你自己项目和收件箱中的未完成任务，包括没有日期的任务。共享项目、分配给其他人的任务和笔记不会导入。The Machine创建的副本不会作为新待办重新导入。

截止日期是今天或过去两周内的任务会变成待办。首次检查后新发现的任务也会变成待办。

在TickTick中勾选完成任务后，通常会在一两分钟内关闭关联的待办，重复任务也一样。更改或跳过重复任务的日期，但不勾选完成，只会更改日期。

## 同步回TickTick的内容

开启**添加并关闭任务**后，你的其他待办会在**Work - The Machine**或**Personal - The Machine**中生成副本。副本会包含标题、日期，以及可用时的返回链接。The Machine不会删除TickTick中的任何内容。

已完成、不需要和重新打开等更改会在TickTick支持的情况下同步。你在TickTick中重命名任务或更改日期后，更改也会同步回待办。推迟副本会更改截止日期，但不会更改开始日期、时区或全天设置。同步回来时，副本会恢复之前的截止日期，除非你在TickTick中更改过它。

你在TickTick中删除自己的任务后，这里的待办仍会保留，但关联会解除。如果The Machine能确认副本已删除，删除副本可能会将待办标记为不需要。如果无法判断任务是被删除还是移出了视图，The Machine会保留待办不变。

任务移到另一个私人项目后，只要The Machine检测到移动，就会保留关联。归档项目会暂停关联，取消归档后关联会恢复。如果项目变为共享项目，The Machine会停止跟踪其中的任务。

## TickTick不允许The Machine执行的操作

The Machine可以调整项目中副本的顺序，但TickTick不允许它将副本放入分区。完整检查大约每五分钟运行一次。如果检查无法确认任务发生了什么，The Machine会保留待办不变。

对于重复任务，The Machine会等到你无法再撤销“已完成”后，才在TickTick中完成该次任务。它不会结束整个重复任务系列。TickTick不允许The Machine撤销已完成的某次任务。如果已完成的任务可能属于多个系列，除非之前的截止日期能确定所属系列，否则The Machine会保留待办不变。

The Machine: Tasks浏览器扩展不会在TickTick中添加按钮。
