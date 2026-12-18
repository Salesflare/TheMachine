---
title: 桌面应用
area: getting-started
summary: 适用于Windows、Mac和Linux的The Machine：在独立窗口中查看仪表盘，屏幕角落里还有一个机器人。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
桌面应用会在独立窗口中打开你的仪表盘。屏幕角落里有一个小机器人，点击它即可添加待办、询问消息，或查看待你处理的内容。这是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14或更新版本的Mac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或不使用应用商店时：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你的仪表盘中也有这些链接。在电脑上打开**设置**>**应用**，可以看到全部三个版本。你正在使用的电脑旁会显示**这台电脑**；Mac上的链接会打开Mac App Store。**充分利用The Machine**待办中有**下载桌面应用**，点击后会下载适用于你电脑的版本，或打开下方的Linux安装步骤。桌面应用登录你的Machine后，这条待办就会消失。手机上或桌面应用内不会显示这些内容。

## Windows

打开安装程序。它只为你安装，无需管理员权限，并由Salesflare签名。如果电脑之前没有使用过WebView2，准备好它还需要几秒钟，之后应用就会立即启动。应用会自动更新（见下方“更新”）。

## Mac

在macOS 14或更新版本的Apple芯片或Intel芯片Mac上，从Mac App Store安装。应用商店会自动更新应用。

zip文件中是适用于macOS 13或更新版本的同一款应用。解压后，将The Machine移到“应用程序”文件夹，再从那里打开。macOS会询问一次是否要打开来自互联网的应用，选择“打开”即可。应用已经过签名和公证，并会自动更新。

## Linux

- 适用于所有发行版：运行`chmod +x`，将AppImage设为可执行文件，然后启动。如果提示缺少FUSE，请安装`fuse3`。
- Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。其中已包含WebKitGTK和gtk-layer-shell。
- Arch和Omarchy：将PKGBUILD放入一个空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行验证，然后安装。在Hyprland上（Omarchy默认使用Hyprland），机器人会显示在其他窗口上方，且不会单独占用一个窗口。

AppImage和.deb均经过签名。如果AppImage放在你的文件夹中（例如~/Applications），它会自动更新。.deb和Arch软件包则由apt和pacman管理：有新版本时，机器人菜单会显示“更新已就绪…”，设置中会显示适用于.deb或PKGBUILD的“下载”。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 更新

在Windows、非应用商店版Mac以及AppImage上，应用每隔几小时就会检查并下载新版本。只有在不会造成中断时才会安装更新：退出应用时、应用刚启动后，或其所有窗口都关闭半小时后。只要还有应用窗口打开，就不会安装更新。

如需立即安装更新，请使用时钟旁的应用图标，或打开应用的设置。更新后，设置中会显示提示。

## 验证下载文件

每个文件都附有GitHub构建来源证明，表明它由The Machine自己的工作流根据The Machine代码构建。使用[GitHub CLI](https://cli.github.com)运行：`gh attestation verify <file> -R Salesflare/TheMachine`。

Linux版AppImage和.deb旁边还有一个签名文件（文件名相同，后缀为`.sig`），由用于验证应用更新的密钥签名。如何使用minisign验证，请参阅[桌面应用的README](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)。

## 登录

首次打开时，应用窗口会显示登录页面。对于托管的Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，之后返回应用。自托管的Machine需要使用其专属地址，该地址可通过Tailscale网络中的电脑访问。在运行Machine本身的电脑上（Linux或macOS），应用无需Tailscale即可自动登录。

Machine页面可以通过专属链接将应用切换到前台：`computer.themachine.desktop://open`。此链接只能打开应用，或打开其中的某条待办。

在Todoist、Microsoft To Do或Google Tasks的任务中，如果在浏览器中点击**在The Machine中打开**或**聊天**，而你正在这台电脑上使用桌面应用，页面会询问**要在桌面应用中打开此待办吗？**点击**打开**即可在桌面应用中查看，浏览器页面仍可继续使用。

TickTick副本正文中的**在The Machine中打开**链接也有相同作用。

如果想改用Chrome或Edge将仪表盘作为应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于前台时，机器人会隐藏；其他窗口位于前台时，或你最小化、关闭应用窗口时，机器人会重新出现。使用多个显示器时，机器人会显示在应用窗口所在的显示器上，直到你将它拖到别处为止（在Hyprland、Sway和KDE上，它会显示在主显示器上）。如需开启或关闭机器人，请打开“设置”（Ctrl+comma；Mac上为Command-comma），然后选择“显示机器人”。

如果你的Machine正在重启，或连续三次都没有响应，机器人框中会显示提示。Machine一旦响应，提示就会消失。

## 录制会议

在Linux上，应用可以录制通话，无需机器人加入：麦克风声音和电脑播放的声音会录在同一条音轨中。

日历中有Zoom、Meet或Teams会议正在进行时，机器人会询问是否录制（如果机器人未开启，则会显示通知）。在你点击“录制”之前，应用绝不会开始录制。已有Zoom、Meet或Teams会议笔记的会议不会显示录制选项；在机器人菜单中选择“录制会议”则可录制任何通话。

录制期间，机器人会显示红点和计时。点击机器人即可暂停或停止录制。通话结束时录制会自动停止，最长录制时间为2小时。请告知参会者你正在录制。

你的Machine会以30秒为一段接收音频，只保留文字，并像处理通过[手表](wear-os.md)录制的内容一样生成笔记和待办。断网时，音频片段会暂存在你的电脑上，只有你能读取；恢复网络后再发送。录音只会发送到录制时登录的Machine。

应用的通知设置遵循仪表盘中**设置**>**通知**的**桌面端**列。请参阅[通知](notifications.md)。
