---
title: TickTick
area: connections
summary: 导入TickTick任务，让它们与你的待办保持同步。
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: b35692075fbbf8bc
---
## 连接TickTick

在**连接**中选择**+ 添加**，然后选择**TickTick**。如果有**使用TickTick登录**选项，请选择它。也可以打开TickTick的**设置**，依次选择**账号**和**API令牌**。复制令牌并粘贴到The Machine中。要添加其他账号，请选择**再添加一个**。如果The Machine发现这个账号已连接，就不会再次登录。

如果TickTick设置了登录有效期，连接会在登录失效前一周提示你重新连接。请使用同一个TickTick账号重新连接。如果The Machine无法确认这是同一个账号，就会保留旧的登录信息，并提示你改为添加另一个账号。

如果The Machine接管了你自行搭建的TickTick连接，它仍然只会读取任务。开启**添加并关闭任务**，或重新连接，才能将更改同步回TickTick。

断开TickTick连接时，The Machine会删除已保存的登录信息，并请求TickTick撤销该登录。你粘贴的API令牌在TickTick中仍然有效，直到你在那里更换令牌。

## 导入内容

The Machine会读取你自己项目和收件箱中的未完成任务，包括没有日期的任务。共享项目、分配给其他人的任务和笔记不会导入。The Machine生成的副本不会再次作为新待办导入。

截止日期是今天或在过去两周内的任务会成为待办。首次检查后新发现的任务也会成为待办。TickTick不会告诉The Machine任务的创建时间，因此无法判断连接前哪些没有日期的任务是新建的。

## 同步回TickTick

开启**添加并关闭任务**后，你的其他待办会在**工作 - The Machine**或**个人 - The Machine**中生成副本。副本会包含标题、日期，以及可用时的原任务链接。The Machine绝不会删除TickTick中的内容。

在TickTick支持的情况下，已完成、不需要和重新打开等更改都会同步。你在TickTick中重命名任务或更改日期后，更改也会同步回待办。推迟副本只会更改截止日期，不会更改开始日期、时区或全天设置。推迟结束后，副本会恢复之前的截止日期，除非你在TickTick中改过日期。

在TickTick中删除你自己的任务后，这里的待办会保留，但两者之间的关联会断开。如果The Machine能确认副本已删除，删除副本可能会将待办标记为不需要。如果无法判断任务是已删除还是移出了可见范围，The Machine会保留待办不变。

The Machine发现任务移到了另一个私人项目后，会保留关联。归档项目会暂停其中任务的关联，取消归档后则会恢复。项目变为共享项目后，The Machine会停止跟踪其中的任务。

## TickTick不支持的操作

The Machine可以调整项目中副本的顺序，但TickTick不支持将副本放入分区。系统大约每五分钟检查一次。如果检查只返回部分历史记录，The Machine不会猜测哪些任务已完成或删除。

对于重复任务，The Machine会等到你无法再撤销“已完成”操作后，才在TickTick中完成本次任务。它不会结束整个重复任务序列。TickTick不支持The Machine撤销已完成的任务，也不一定能将该任务与下一次重复任务对应起来。

The Machine: Tasks浏览器扩展程序不会在TickTick中添加按钮。
