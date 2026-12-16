---
title: 桌面应用
area: getting-started
summary: 在Windows、Mac和Linux上使用The Machine：在独立窗口中查看你的控制面板，屏幕角落还有一个机器人。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
桌面应用会在独立窗口中打开你的控制面板。屏幕角落还有一个小机器人：点击它即可添加待办、询问消息相关的问题，或查看待你处理的事项。这还是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac，macOS 14或更新版本：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或不使用商店时：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你也可以在控制面板中找到这些链接。在电脑上，打开**设置**>**应用**，三个版本都会列出，你当前使用的电脑旁会标有**这台电脑**；Mac对应的链接会打开Mac App Store。**充分利用The Machine**待办中有**下载桌面应用**，点击后会下载适用于你电脑的版本，或打开下方的Linux安装步骤。登录Machine后，这项待办就会消失。手机上或桌面应用内不会显示这些内容。

## Windows

打开安装程序。它只为你安装，无需管理员权限，并由Salesflare签名。如果电脑之前没有使用过WebView2，准备过程会多花几秒钟，完成后应用会立即启动。应用会自动更新（见下方“更新”）。

## Mac

在macOS 14或更新版本上，可通过Mac App Store安装，支持Apple芯片和Intel处理器。商店会自动更新应用。

zip文件适用于macOS 13或更新版本，包含相同的应用。解压后，将The Machine移到“应用程序”文件夹并在那里打开。macOS会询问一次是否打开来自互联网的应用，选择**打开**即可。应用已签名并经过公证，而且会自动更新。

## Linux

- 适用于任何发行版：运行`chmod +x`，让AppImage获得可执行权限，然后启动它。如果提示缺少FUSE，请安装`fuse3`。
- 适用于Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。其中包含WebKitGTK和gtk-layer-shell。
- 适用于Arch和Omarchy：将PKGBUILD放到空文件夹中，然后在该文件夹里运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行检查，然后安装。在Omarchy使用的Hyprland上，机器人会显示在其他窗口上方，不会占用独立窗口。

如果AppImage放在你的文件夹中，例如~/Applications，它会自动更新。.deb和Arch软件包由apt和pacman管理：有新版本时，设置中会显示通知，并提供适用于.deb或PKGBUILD的**下载**选项。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 更新

在Windows、未通过商店安装的Mac，以及使用AppImage时，应用每隔几小时就会检查并下载新版本。只有在不会打断使用时才会安装：退出应用时、应用刚启动后，或应用的所有窗口都关闭半小时后。只要有应用窗口打开，就不会安装更新。

如要立即安装更新，可点击时钟旁的应用图标，或打开应用的设置。更新完成后，设置中会显示提示。

## 检查下载文件

每个文件都有GitHub的构建来源证明，表明它由The Machine自己的工作流从The Machine的代码构建而成。使用[GitHub CLI](https://cli.github.com)：`gh attestation verify <file> -R Salesflare/TheMachine`。

## 登录

首次打开时，应用窗口会显示登录页面。对于托管的Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写它自己的地址，该地址可从Tailscale网络中的电脑访问。在运行Machine本身的电脑上（Linux或macOS），应用会自动登录，无需使用Tailscale。

Machine中的页面可以通过专属链接`computer.themachine.desktop://open`将应用调到前台。此链接只能打开应用，或在应用中打开你的某个待办。

在使用桌面应用的电脑上，如果浏览器中点击Todoist、Microsoft To Do或Google Tasks任务上的**在The Machine中打开**或**聊天**，页面会询问**要在桌面应用中打开此待办吗？**点击**打开**即可在桌面应用中查看。浏览器页面仍可正常使用。

TickTick副本正文中的**在The Machine中打开**链接也可以这样使用。

如果想改用Chrome或Edge将控制面板作为应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于最前方时，机器人会隐藏；切换到其他窗口、最小化或关闭应用窗口后，机器人会重新出现。如果有多个显示器，机器人会出现在应用窗口所在的显示器上，直到你将它拖到别处（Hyprland、Sway和KDE上则会显示在主显示器上）。如要关闭或开启机器人，请打开“设置”（Ctrl+comma；Mac上为Command-comma），然后选择“显示机器人”。

如果Machine正在重启，或连续三次没有响应，机器人框中会显示提示。Machine一旦响应，提示就会消失。

## 录制会议

在Linux上，应用可以录制通话，不需要机器人加入：麦克风和电脑播放的声音会录在同一音轨中。

日历中有Zoom、Meet或Teams会议正在进行时，机器人会询问是否录制（如果没有机器人加入，则会通过通知询问）。只有你点击**录制**后才会开始录制。已由Zoom、Meet或Teams生成会议记录的会议不会显示录制选项；在机器人菜单中选择“录制会议”则可以录制任何通话。

录制时，机器人会显示红点和录制时长。点击它即可暂停或停止。通话结束时，或录制满2小时后，录制会自动停止。请告知会议中的其他人你正在录制。

Machine会以30秒为一段接收音频，只保留文字，并像处理[手表](wear-os.md)录音一样生成会议记录和待办。没有网络连接时，录音片段会暂存在你的电脑上，只有你能读取，之后再发送。录音只会发送到录制时登录的Machine。

应用的通知遵循控制面板中**设置**>**通知**的**桌面端**列。请参阅[通知](notifications.md)。
