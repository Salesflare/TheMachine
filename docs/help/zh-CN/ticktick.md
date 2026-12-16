---
title: TickTick
area: connections
summary: 导入TickTick任务，并让它们与待办保持同步。
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 5be66ce5c5184b25
---
## 连接TickTick

在**连接**中选择**+ 添加**，然后选择**TickTick**。如果有**使用TickTick登录**选项，请选择它。或者打开TickTick的**设置**，依次选择**账号**和**API令牌**。复制令牌并粘贴到The Machine中。要添加其他账号，请选择**再添加一个**。如果The Machine识别出某个账号已连接，就不会再次接受该账号的登录。

如果TickTick为你的登录设置了有效期，连接会在登录过期前一周提醒你重新连接。请使用同一个TickTick账号重新连接。如果The Machine无法确认这是同一个账号，就会保留旧的登录，并让你改为添加另一个账号。

如果The Machine接管了你自行搭建的TickTick连接，它仍然只会读取任务。开启**添加并关闭任务**，或重新连接，才能将更改同步回TickTick。

断开TickTick连接时，The Machine会删除已保存的登录，并请求TickTick撤销该登录。你粘贴的API令牌在你于TickTick中更换之前仍然有效。

## 导入的内容

The Machine会读取你自己的项目和收件箱中的未完成任务，包括没有日期的任务。共享项目、分配给其他人的任务和笔记不会导入。The Machine创建的副本不会作为新待办再次导入。

截止日期为今天或过去两周内的任务会变成待办。首次检查后新发现的任务也会变成待办。

在TickTick中完成任务后，通常会在一两分钟内关闭关联的待办，重复任务也一样。如果只是更改或跳过重复任务的日期，没有将其标记为已完成，那么只会更改日期。

## 同步回TickTick

开启**添加并关闭任务**后，你的其他待办会在**工作 - The Machine**或**个人 - The Machine**中生成副本。副本会包含标题、日期，以及在有链接时附上返回原任务的链接。The Machine不会删除TickTick中的任何内容。

在TickTick支持的情况下，已完成、不需要和重新打开的状态都会同步。你在TickTick中重命名任务或更改日期后，待办也会相应更新。将副本延后会更改截止日期，但开始日期、时区和全天设置保持不变。副本同步回来时，会恢复之前的截止日期，除非你在TickTick中更改过。

在TickTick中删除自己的任务后，这里的待办仍会保留，但关联会解除。如果The Machine能确认副本已删除，删除副本可能会将待办标记为不需要。如果无法确定任务是被删除了还是移出了当前视图，The Machine不会更改待办。

任务移到其他私人项目后，如果The Machine能检测到这次移动，关联会保留。归档项目会暂停其中的关联，取消归档后会恢复。项目变为共享项目后，The Machine会停止跟踪其中的任务。

## TickTick不允许The Machine执行的操作

The Machine可以在项目中排列副本，但TickTick不允许它将副本放入分区。完整检查大约每五分钟运行一次。如果检查无法确认任务发生了什么，The Machine不会更改待办。

对于重复任务，The Machine会等到你无法再撤销已完成状态后，才在TickTick中完成该次任务。它不会结束整个重复系列。TickTick不允许The Machine撤销已完成的某次任务。如果已完成的某次任务可能属于多个系列，除非之前的截止日期能确定所属系列，否则The Machine不会更改待办。

The Machine的Tasks浏览器扩展不会在TickTick中添加按钮。
