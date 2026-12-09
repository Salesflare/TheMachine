---
title: 桌面应用
area: getting-started
summary: 在Windows、Mac和Linux上使用The Machine：在独立窗口中查看你的仪表盘，还能在屏幕角落看到一个小机器人。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
桌面应用会在独立窗口中打开你的仪表盘。屏幕角落里还有一个小机器人，点击它就能添加待办、询问消息相关的问题，或查看待你处理的事项。这还是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac，macOS 14或更新版本：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或不使用应用商店时：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你的仪表盘上也有这些链接。在电脑上，打开“设置”>“应用”，就能看到这三个版本；你正在使用的电脑旁会显示“这台电脑”。Mac上的链接会打开Mac App Store。“充分利用The Machine”待办中有“下载桌面应用”，点击后会下载适用于你电脑的版本，或打开下方的Linux安装步骤。登录你的Machine后，这项待办就会消失。手机和桌面应用内都不会显示这些内容。

## Windows

打开安装程序即可。它只为你安装，不需要管理员权限，并由Salesflare签名。如果电脑之前没有使用过WebView2，首次安装时会多花几秒准备，完成后应用会立即启动。应用会自动更新（见下方“更新”）。

## Mac

macOS 14或更新版本的Apple芯片或Intel芯片Mac，可以从Mac App Store下载。应用商店会自动保持应用为最新版本。

zip文件中是适用于macOS 13或更新版本的同一款应用。解压后，将The Machine移到“应用程序”文件夹，再从那里打开。macOS会询问一次是否打开来自互联网的应用，选择“打开”即可。应用已签名并经过公证，也会自动更新。

## Linux

- 适用于任何发行版：运行`chmod +x`，让AppImage变为可执行文件，然后启动它。如果提示缺少FUSE，请安装`fuse3`。
- Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。它会一并安装WebKitGTK和gtk-layer-shell。
- Arch和Omarchy：将PKGBUILD放进一个空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行检查，然后安装。在Hyprland上（Omarchy默认使用Hyprland），机器人会显示在其他窗口上方，不会有自己的窗口。

AppImage放在你自己的文件夹中（例如~/Applications）时会自动更新。.deb和Arch软件包由apt和pacman管理：“设置”会提示有新版本，并提供适用于.deb或PKGBUILD的“下载”。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 更新

在Windows、未通过应用商店安装的Mac，以及使用AppImage时，应用每隔几小时就会检查并下载新版本。只有在不会打断使用时才会安装：退出应用时、应用刚启动后，或所有应用窗口都已关闭半小时后。只要有一个应用窗口打开，就不会安装更新。

要立即安装更新，请点击时钟旁的应用图标，或打开应用的“设置”。更新完成后，“设置”会显示提示。

## 检查下载文件

每个文件都包含GitHub构建来源证明，可确认文件是通过The Machine自己的工作流从The Machine代码构建的。使用[GitHub CLI](https://cli.github.com)：`gh attestation verify <file> -R Salesflare/TheMachine`。

## 登录

首次启动时，应用窗口会显示登录页面。对于托管在The Machine Network上的Machine，或由The Machine托管的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写它自己的地址，你可以在Tailscale网络中的电脑上找到这个地址。

你的Machine上的页面可以通过专属链接`computer.themachine.desktop://open`将应用切换到前台。这个链接只会打开应用，或打开其中一个待办。

在你使用桌面应用的电脑上，如果浏览器中打开了Todoist、Microsoft To Do或Google Tasks里的任务，并点击了“在The Machine中打开”或“聊天”，页面会询问“要在桌面应用中打开此待办吗？”点击“打开”即可在桌面应用中打开。浏览器中的页面仍可继续使用。

如果想改用Chrome或Edge将仪表盘安装为应用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口显示在最前面时，机器人会隐藏；切换到其他窗口，或最小化、关闭应用窗口后，机器人就会重新出现。连接多个显示器时，机器人会显示在应用窗口所在的屏幕上，直到你把它拖到其他屏幕上为止（Hyprland、Sway和KDE会显示在主屏幕上）。要开启或关闭机器人，请打开“设置”（Ctrl+逗号，Mac上按Command-逗号），然后选择“显示机器人”。

如果你的Machine正在重启，或连续三次没有响应，机器人的提示框会显示相关信息。你的Machine一旦响应，提示就会消失。

## 录制会议

在Linux上，应用可以在没有机器人加入通话的情况下录音：将麦克风声音和电脑播放的声音录在同一音轨中。

日历中的Zoom、Meet或Teams会议开始后，机器人会询问是否录制（如果机器人已关闭，则会通过通知询问）。只有你选择“录制”后，应用才会开始录音。如果会议记录已由Zoom、Meet或Teams生成，就不会提供录制选项；在机器人菜单中选择“录制会议”则可录制任何通话。

录制期间，机器人会显示红点和计时。点击它即可暂停或停止录制。通话结束时，或录制满2小时后，应用会自动停止录制。请告知会议中的其他人你正在录音。

你的Machine会以30秒为一段接收音频，只保留文字，并像处理来自[手表](wear-os.md)的录音一样生成记录和待办。断网时，这些片段会暂存在你的电脑上，只有你能读取，联网后再发送。录音只会发送到你录制时登录的那台Machine。

应用的通知设置与仪表盘“设置”>“通知”中的“桌面端”列保持一致。请参阅[通知](notifications.md)。
