---
title: 桌面应用
area: getting-started
summary: Windows、Mac和Linux上的The Machine：独立窗口中的仪表板，以及屏幕角落里的机器人。
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
桌面应用会在独立窗口中打开你的仪表板。屏幕角落里还有一个小机器人：点击它可以添加待办、询问消息相关问题，或查看待你处理的内容。目前这是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac，macOS 14或更新版本：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或不使用应用商店时：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你的仪表板中也有这些下载链接。在电脑上，打开**设置**中的**应用**即可查看全部三个下载项；你的电脑对应的项目会标为**这台电脑**。Mac对应的项目会打开Mac App Store。**充分利用The Machine**待办中有**下载桌面应用**，点击后会下载适用于你电脑的版本，或打开下方的Linux安装步骤。应用登录你的Machine后，这个待办就会消失。手机上或桌面应用中不会显示这些内容。

## Windows

打开安装程序即可。它只为你安装，无需管理员权限，并由Salesflare签名。如果电脑上从未使用过WebView2，准备WebView2会多花几秒，之后应用就会立即启动。应用会自动更新；有新版本可用时，设置中会显示提示。

## Mac

在macOS 14或更新版本上，可通过Mac App Store安装，支持Apple芯片和Intel处理器。应用商店会自动为你更新。

macOS 13或更新版本也可以使用zip安装包，里面是同一个应用。解压后，将The Machine移到“应用程序”文件夹，再从那里打开。macOS首次询问是否打开来自互联网的应用时，选择“打开”。应用已签名并经过公证，也会自动更新。

## Linux

- 适用于任何发行版：运行`chmod +x`，将AppImage设为可执行文件，然后启动。如果提示缺少FUSE，请安装`fuse3`。
- 适用于Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。其中包含WebKitGTK和gtk-layer-shell。
- 适用于Arch和Omarchy：将PKGBUILD放入空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行验证，然后安装。在Omarchy使用的Hyprland上，机器人会显示在其他窗口上方，且不会有自己的窗口。

如果AppImage放在你的文件夹中，例如~/Applications，它会自动更新；有新版本可用时，设置中会显示提示。.deb和Arch软件包由apt和pacman管理：有更新版本时，设置中会显示提示，并提供适用于.deb或PKGBUILD的**下载**选项。解压到文件夹中的AppImage不会自动更新；请直接使用AppImage文件。

## 验证下载

每个文件都有GitHub构建来源证明，可确认文件由The Machine自己的工作流从其代码构建而来。使用[GitHub CLI](https://cli.github.com)：`gh attestation verify <file> -R Salesflare/TheMachine`。

## 登录

首次打开时，应用窗口会显示登录页面。如果使用托管的Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，之后返回应用。自托管Machine需要填写它自己的地址，该地址需可从你的Tailscale网络中的电脑访问。

你的Machine页面可以通过专属链接`computer.themachine.desktop://open`将应用调到前台。这个链接只会打开应用，或在应用中打开你的某个待办。

在使用桌面应用的电脑上，如果Todoist、Microsoft To Do或Google Tasks中的任务点击**在The Machine中打开**或**聊天**后在浏览器中打开，页面会询问**要在桌面应用中打开此待办吗？**。点击**打开**即可在桌面应用中打开。浏览器页面也仍可使用。

如果想改用Chrome或Edge将仪表板作为应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于前台时，机器人会隐藏；切换到其他窗口、最小化窗口或关闭窗口时，机器人会重新出现。如果有多个显示器，机器人会显示在应用窗口所在的显示器上，直到你将它拖到其他位置为止（在Hyprland、Sway和KDE上，它会显示在主显示器上）。要开启或关闭机器人：打开设置（Ctrl+逗号，Mac上为Command-逗号），选择“显示机器人”。

应用通知遵循仪表板中**设置**>**通知**里的**桌面端**列。请参阅[通知](notifications.md)。
