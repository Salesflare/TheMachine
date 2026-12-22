---
title: 桌面应用
area: getting-started
summary: 在Windows、Mac和Linux上使用The Machine：在独立窗口中打开你的控制面板，还能在屏幕角落显示一个机器人。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
桌面应用会在独立窗口中打开你的控制面板。屏幕角落里还有一个小机器人，点击它即可添加待办、询问消息相关的问题，或查看待你处理的内容。这还是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14或更新版本的Mac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或不使用应用商店时：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你的控制面板中也有这些下载链接。在电脑上打开**设置**，然后点击**应用**，即可看到全部三个版本；当前电脑对应的版本会标为**这台电脑**。Mac版本会打开Mac App Store。**充分利用The Machine**待办中有**下载桌面应用**，点击后会下载适用于你电脑的版本，或者打开下方的Linux安装步骤。登录你的Machine后，这条待办就会消失。手机上或桌面应用中不会显示这些内容。

## Windows

打开安装程序即可。它会仅为你安装，无需管理员权限，并由Salesflare签名。如果电脑之前没有使用过WebView2，首次安装时还需要几秒钟准备环境，完成后应用就会立即启动。应用会自动更新（参见下方的“更新”）。

## Mac

如果使用Apple芯片或Intel芯片的Mac，且运行macOS 14或更新版本，可以从Mac App Store安装。应用商店会自动更新应用。

压缩包中是同一个应用，适用于macOS 13或更新版本。解压后，将The Machine移到Applications文件夹，再从那里打开。macOS会询问一次是否要打开来自互联网的应用，选择**打开**即可。应用经过签名和公证，并会自动更新。

## Linux

- 适用于任何发行版：运行`chmod +x`，赋予AppImage可执行权限并启动。如果提示缺少FUSE，请安装`fuse3`。
- 适用于Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。其中包含WebKitGTK和gtk-layer-shell。
- 适用于Arch和Omarchy：将PKGBUILD放入一个空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行验证，然后安装。在Omarchy使用的Hyprland上，机器人会显示在其他窗口上方，且不会占用自己的窗口。

AppImage和.deb都经过签名。AppImage放在你的文件夹中时（例如~/Applications），会自动更新。.deb和Arch软件包由apt和pacman管理：有新版本时，机器人的菜单会显示**有可用更新…**，而**设置**中会提供适用于.deb或PKGBUILD的**下载**选项。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 更新

在Windows、未通过应用商店安装的Mac版本以及AppImage版本中，应用每隔几小时就会检查并下载新版本。只有在不会造成干扰时才会安装更新：退出应用时、应用刚启动后，或所有应用窗口都已关闭半小时后。只要有应用窗口处于打开状态，就不会安装更新。

如要立即安装更新，请点击时钟旁边的应用图标，或打开应用的**设置**。更新完成后，应用的**设置**中会显示提示。

## 验证下载

每个文件都附有GitHub构建来源证明，表明它是由The Machine自己的工作流使用其代码构建的。使用[GitHub CLI](https://cli.github.com)运行：`gh attestation verify <file> -R Salesflare/TheMachine`。

Linux版AppImage和.deb旁边也有签名文件（文件名相同，后缀为`.sig`），签名使用的是应用更新验证所用的密钥。有关如何使用minisign验证，请参阅[桌面应用的README](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)。

## 登录

首次打开时，应用窗口会显示登录页面。如果使用托管版Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写它自己的地址，该地址必须可从你的Tailscale网络中的电脑访问。如果你的Machine运行在这台电脑上（Linux或macOS），应用会自动登录，无需使用Tailscale。

你的Machine页面可以通过专属链接`computer.themachine.desktop://open`将应用调到前台。这个链接只能打开应用，或在应用中打开你的某条待办。

如果在电脑上使用桌面应用，在浏览器中点击Todoist、Microsoft To Do或Google Tasks任务上的**在The Machine中打开**或**聊天**时，页面会询问**要在桌面应用中打开此待办吗？**点击**打开**即可在桌面应用中打开。浏览器页面仍可继续使用。

TickTick副本正文中的**在The Machine中打开**链接也能以相同方式使用。

如果想改用Chrome或Edge把控制面板作为应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于最前方时，机器人会隐藏；切换到其他窗口、最小化或关闭应用窗口后，机器人会重新出现。如果有多个显示器，机器人会显示在应用窗口所在的屏幕上，直到你把它拖到别处为止（在Hyprland、Sway和KDE上，机器人会显示在主屏幕上）。如要关闭或开启机器人，请打开**设置**（Ctrl+comma，Mac上为Command-comma），然后点击**显示机器人**。

你的Machine正在重启，或连续三次没有响应时，机器人窗口会显示提示。你的Machine一旦响应，提示就会消失。

## 录制会议

应用可以录制通话，无需机器人加入：将麦克风和电脑播放的声音录到同一个音轨中。Linux上都可以录制；Windows（64位）和Mac上则需要你的Machine已启用此功能。

如要录制通话，右键点击机器人（或打开机器人窗口并点击三个点），然后点击**录制会议**。在Windows上，也可以点击时钟旁边的应用图标，再选择**录制会议**；在Mac上，可以点击菜单栏中的应用图标。

日历中有Zoom、Meet或Teams会议正在进行时，机器人会询问是否要录制（如果机器人未启用，则会显示通知）。只有点击**录制**后才会开始录制。已经通过Zoom、Meet或Teams获取会议笔记的会议不会显示录制选项；由其他人主持的Zoom会议则会显示，因为Zoom只会提供你自己主持的会议笔记。

录制期间，机器人会显示一个红点和计时。点击机器人即可暂停或停止录制。通话结束后，录制会自动停止，最长录制时间为2小时。请告知会议中的其他人你正在录制。

你的Machine会以30秒为一段接收音频，只保留文字，并像处理来自[手表](wear-os.md)的录音一样生成笔记和待办。没有网络连接时，音频片段会保存在你的电脑上，只有你能读取；联网后会发送出去。录音只会发送到你开始录制时登录的那台Machine。

应用通知会遵循控制面板中**设置**>**通知**里的**桌面端**列。请参阅[通知](notifications.md)。
