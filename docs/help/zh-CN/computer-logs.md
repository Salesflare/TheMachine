---
title: 电脑上的问题
area: troubleshooting
summary: 你的Machine会读取所在电脑自己的日志，告诉你实际存在的问题、原因和修复方法。只有点击“执行”后才会运行修复。
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 527cddec92cef746
---
## 读取哪些内容

在使用systemd的Linux上，你的Machine会读取当前用户会话的日志：你自己的服务，以及你自己运行的程序的崩溃报告。在Omarchy上，它还会检查Hyprland和状态栏。它不会读取整个系统的日志，也不会申请更多权限。

它会读取哪个服务停止了、服务如何结束，以及哪个程序崩溃了。它不会读取日志行的内容，因此不会保留日志文本，也不会让日志文本离开你的电脑。

## 什么情况算问题

包括不断重启的服务、一天内多次失败或持续停机的服务、内存耗尽的服务，以及崩溃的程序。在Omarchy上，还包括Hyprland或状态栏崩溃，以及Hyprland设置中的错误。

单次重启或单次运行失败很常见，不会发出提醒。服务失败几次后又恢复正常，也不会发出提醒。对于没有任何东西要求运行的失败服务，也不会发出提醒，例如未启用且没有其他服务或计时器会启动的服务。

由测试和代理驱动的浏览器（无头模式、Playwright、Puppeteer、CI）不会触发提醒；服务正在停止或重启时退出的程序也不会触发提醒。开发运行同样不会触发提醒，包括编码代理运行的程序、测试，以及从临时文件夹或缓存文件夹运行的程序。如果某个程序反复崩溃，会创建一条待办，说明崩溃的次数和时间。

脚本会以自身名称显示，例如backup.py，而不是python3或node。你的Machine为某个连接运行的服务会以该连接的名称显示，例如Signal。

## 你会看到什么

一条待办会用通俗的语言说明发生了什么、为什么重要，以及你可以怎么做。能说明原因的命令会放在**查看更多**下方，但对于不断重启的服务，它的聊天会替你调查原因。在对应的聊天中提问，The Machine就会进行调查。任何更改都会等你确认后再执行，就像点击**执行**一样。

如果有安全的修复方法，待办中会显示**执行**。对于持续停机的自有服务，执行后会重新启动该服务；在Omarchy上，还会恢复状态栏。点击**执行**只会运行该命令，结果会显示在待办的聊天中。它绝不会触碰The Machine自己的服务或OpenClaw Gateway。

同一个问题每两周最多创建一条待办，而且只要对应的待办还未关闭，就不会创建新的待办。每天最多创建两条新待办。服务停机的待办会在服务重新运行或故障解除后自动关闭。

## 在终端中

`assistant doctor`会列出过去一天内的同类问题。

## 其他电脑

在macOS、Windows和未安装systemd的电脑上，它不会读取任何内容，并会在`assistant doctor`中说明。

对于托管的Machine，服务器由我们负责保持运行：相关问题会发送给The Machine团队，不会作为待办发送给你。

## 关闭此功能

在config.json中设置`"computer_logs": false`，然后重启服务。
