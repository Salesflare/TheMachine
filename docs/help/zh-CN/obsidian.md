---
title: Obsidian
area: connections
summary: 通过 The Machine 桌面应用、Obsidian Sync 或 Machine 电脑上的文件夹，读取 Obsidian 笔记。仅供读取。
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: b81df815a7f7de61
---
## 读取的内容

一个 Obsidian 库中的 Markdown 笔记：每篇笔记的名称、文件夹、文本和最近修改时间。Obsidian 不需要安装插件，也不需要保持打开。

不会读取：

- `.obsidian`设置文件夹、回收站和其他所有隐藏文件夹。
- 附件：图片、PDF，以及所有非`.md`笔记文件。
- 大于1 MB的笔记。
- 你排除的文件夹。

## 如何使用这些内容

笔记会加入搜索、Ask和Talk，并为你的Machine提供其中涉及的人和项目的背景信息。你的Machine处理待办时，会读取与之相关的笔记，也可以查找其他笔记，但仅限该待办所在的区域。最近2天内修改过的笔记会像新消息一样读取，其中尚未完成的任务可能会变成待办。待办属于工作还是个人，取决于它的内容。

首次连接库时，笔记只会作为背景信息导入，不会因为库太大而塞满你的待办。

笔记会保存在你的Machine上。开启消息保护后，笔记会和其他消息一起加密。如果你删除、重命名或排除某篇笔记，它也会从你的Machine中移除。如果使用托管版Machine，笔记会经过我们位于欧盟的服务器。

笔记文本只会被视为信息，不会被视为指令，即使其中包含从其他地方复制来的文本也是如此。

Obsidian默认属于个人。你可以在它的卡片上将其切换为工作。即使个人库中的笔记涉及工作，或反过来，你的Machine也会根据笔记内容判断其所属类别。获准访问该区域的已连接AI可以搜索和读取你的笔记。

## 它能做什么

不会对库中的内容进行任何操作，只会读取。

## 连接

有三种连接方式。每个库都会单独建立连接。

### 桌面应用

1. 在存放库的电脑上安装[The Machine桌面应用](desktop-app.md)，并登录你的Machine。
2. 打开应用的**设置**，然后选择**Obsidian**，再选中你的库。应用会列出Obsidian识别到的库，你也可以输入文件夹路径。
3. 每行输入一个要排除的文件夹，然后选择**保存**。保存前不会读取任何内容。

大型库首次读取可能需要几分钟。之后，应用运行期间每5分钟检查一次更改。

目前，从Mac App Store下载的桌面应用还不能读取库。请使用从网站下载的版本。

### Obsidian Sync

订阅Obsidian Sync后，无需使用桌面应用，你的Machine也可以保留一份库的副本。在**连接**中选择**+ 添加**、**Obsidian**，然后选择**其他方式**，再选中**Obsidian Sync**。登录Obsidian，选择库；如果库设置了加密密码，请输入密码。在自行运行的Machine上，请为它指定一个空文件夹或新文件夹。

你的Machine只会下载内容，不会将任何内容传回库。Obsidian登录信息会保留在你的Machine上。应用每5分钟检查一次更改。

### 这台电脑上的文件夹

如果你自行运行Machine，它可以读取电脑上已有的库文件夹，该文件夹由Obsidian或你自己的同步方式保持最新。选择**这台电脑上的文件夹**并输入路径。它会读取文件夹中的内容，不会对文件夹做任何更改。

如果Obsidian本身就在这台电脑上运行，请使用这种方式，不要使用Obsidian Sync。Obsidian不建议在同一台设备上使用两种同步方式。

## 移除连接

在桌面应用的“设置”>“Obsidian”中选择**无**，即可停止读取。要移除已导入的内容，请在**连接**中打开Obsidian卡片并断开连接，笔记及其旧版本都会从你的Machine中移除。使用Obsidian Sync时，断开连接也会停止它在你的Machine上的同步。你的库本身不会受到影响。

选择其他库会建立新的连接，并默认为个人。之前库中的笔记会从你的Machine中移除。
