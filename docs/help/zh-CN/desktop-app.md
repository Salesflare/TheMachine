---
title: 桌面应用
area: getting-started
summary: 在Windows、Mac和Linux上使用The Machine：在独立窗口中查看仪表板，还能在屏幕角落看到机器人。
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
桌面应用会在独立窗口中打开仪表板。屏幕角落还会出现一个小机器人：点击它即可添加待办、询问消息相关问题，或查看待你处理的内容。目前这是原型版。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac，macOS 14或更新版本：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或无法使用应用商店时：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

仪表板中也有这些下载链接。在电脑上，打开“**设置**”>“**应用**”，即可看到全部三个版本；当前使用的电脑会标注为“**这台电脑**”。Mac版本会打开Mac App Store。“**充分利用The Machine**”待办中有“**下载桌面应用**”，点击后会下载适用于当前电脑的版本，或打开下方的Linux安装步骤。登录你的Machine后，这项待办就会消失。手机上和桌面应用内都不会显示这些内容。

## Windows

打开安装程序即可安装。它只会为你安装，无需管理员权限，并由Salesflare签名。如果电脑之前没有使用过WebView2，安装程序会多花几秒准备好它，之后应用会立即启动。应用会自动更新（见下方“更新”）。

## Mac

macOS 14或更新版本的Apple芯片或Intel Mac可从Mac App Store下载。商店会自动保持应用为最新版本。

zip文件中是适用于macOS 13或更新版本的同一款应用。解压后，将The Machine移到“应用程序”文件夹，再从那里打开。macOS会询问一次是否打开来自互联网的应用，选择“**打开**”即可。应用已签名并经过公证，也会自动更新。

## Linux

- 适用于所有发行版：使用`chmod +x`将AppImage设为可执行文件，然后启动。如果提示缺少FUSE，请安装`fuse3`。
- Ubuntu 22.04、Debian 12或更新版本：`sudo apt install ./the-machine-desktop-amd64.deb`。其中包含WebKitGTK和gtk-layer-shell。
- Arch和Omarchy：将PKGBUILD放在一个空文件夹中，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行验证，然后安装。在Omarchy使用的Hyprland上，机器人会显示在其他窗口上方，不会有自己的窗口。

AppImage放在你的文件夹中时（例如~/Applications），会自动更新。.deb和Arch软件包由apt和pacman管理：“设置”会提示有新版本，并提供对应的.deb或PKGBUILD“**下载**”链接。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 更新

在Windows、Mac上非商店版本以及AppImage中，应用每隔几小时就会检查并下载新版本。只有在不会打断操作时才会安装更新：退出应用时、启动后立即安装，或应用的所有窗口都已关闭半小时后。只要有应用窗口处于打开状态，就不会安装更新。

如要立即安装更新，请点击时钟旁的应用图标，或打开应用的“**设置**”。更新完成后，“设置”中会显示提示。

## 验证下载

每个文件都附有GitHub构建来源证明，表明它由The Machine自己的工作流根据The Machine的代码构建。使用[GitHub CLI](https://cli.github.com)：`gh attestation verify <file> -R Salesflare/TheMachine`。

## 登录

首次打开时，应用窗口会显示登录页面。如果使用托管的Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写它自己的地址，该地址需可从你的Tailscale网络中的电脑访问。

你的Machine页面可以通过专用链接`computer.themachine.desktop://open`将应用切换到前台。这个链接只能打开应用，或在应用中打开你的某个待办。

在Todoist、Microsoft To Do或Google Tasks的某项任务中点击“**在The Machine中打开**”或“**聊天**”时，如果浏览器所在的电脑上正在使用桌面应用，页面会询问“**要在桌面应用中打开此待办吗？**”。点击“**打开**”即可在桌面应用中打开。浏览器页面仍可继续使用。

如果想改用Chrome或Edge将仪表板作为应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于最前方时，机器人会隐藏；切换到其他窗口、最小化或关闭应用窗口时，机器人会重新出现。连接多台显示器时，机器人会显示在应用窗口所在的屏幕上，直到你将它拖到其他位置（在Hyprland、Sway和KDE上，机器人会显示在主屏幕上）。如要开启或关闭机器人，请打开“设置”（Ctrl+逗号；Mac上按Command-逗号），然后选择“**显示机器人**”。

机器人框会提示你的Machine正在重启，或连续三次未能响应。你的Machine一旦响应，提示就会消失。

应用通知遵循仪表板“**设置**”>“**通知**”中的“**桌面端**”列。请参阅[通知](notifications.md)。
