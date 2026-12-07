---
title: 桌面应用
area: getting-started
summary: 在Windows、Mac和Linux上使用The Machine：在独立窗口中查看控制面板，还有一个小机器人待在屏幕角落。
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
桌面应用会在独立窗口中打开控制面板。屏幕角落里还有一个小机器人，点击它即可添加待办、询问消息相关问题，或查看待你处理的事项。这还是一个原型。

## 下载

以下链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14或更新版本的Mac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13，或不通过应用商店安装：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

控制面板里也有这些下载链接。在电脑上，依次点击**设置**>**应用**，即可看到这三个版本。你的电脑会标记为**这台电脑**；Mac版会打开Mac App Store。**充分利用The Machine**待办中有**下载桌面应用**，点击后会下载适用于你电脑的版本，或打开下方的Linux安装步骤。登录你的Machine后，这条待办就会消失。手机上或桌面应用中不会显示这些内容。

## Windows

打开安装程序即可。它只为你安装，无需管理员权限，并由Salesflare签名。如果电脑之前没有使用过WebView2，安装程序会多花几秒钟准备好它，之后应用会立即启动。应用会自动更新（见下方“更新”）。

## Mac

如果使用的是搭载Apple芯片或Intel处理器的Mac，且系统为macOS 14或更新版本，可以从Mac App Store下载。应用商店会自动更新应用。

zip文件适用于macOS 13或更新版本。解压后，将The Machine移到“应用程序”文件夹，再从那里打开。macOS会询问一次是否打开来自互联网的应用，选择**打开**即可。应用已签名并经过公证，也会自动更新。

## Linux

- 适用于任何发行版：运行`chmod +x`，将AppImage设为可执行文件后启动。如果提示缺少FUSE，请安装`fuse3`。
- 适用于Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。它会一并安装WebKitGTK和gtk-layer-shell。
- 适用于Arch和Omarchy：将PKGBUILD放进空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和验证文件，然后安装。在Omarchy使用的Hyprland上，机器人会显示在其他窗口上方，且不会占用独立窗口。

AppImage放在自己的文件夹中（例如~/Applications）时会自动更新。.deb和Arch软件包由apt和pacman管理：有新版本时，设置中会显示提示，并提供对应的.deb文件或PKGBUILD下载链接。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 更新

在Windows、未通过应用商店安装的Mac以及AppImage上，应用每隔几小时就会检查并下载新版本。只有在不会打断使用时才会安装：退出应用时、应用刚启动后，或应用的所有窗口都已关闭半小时后。只要有应用窗口打开，就不会安装更新。

如要立即安装，请点击时钟旁的应用图标，或打开应用的设置。更新完成后，应用的设置中会显示提示。

## 验证下载文件

每个文件都附有GitHub构建来源证明，可确认它由The Machine自己的工作流从The Machine代码构建而成。使用[GitHub CLI](https://cli.github.com)：`gh attestation verify <file> -R Salesflare/TheMachine`。

## 登录

首次打开时，应用窗口会显示登录页面。如果使用托管的Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写它的地址，该地址需能从你的Tailscale网络中的电脑访问。

你的Machine页面可以通过专属链接`computer.themachine.desktop://open`将应用调到前台。此链接只能打开应用，或在应用中打开你的某条待办。

在电脑上使用桌面应用时，如果你在浏览器中点击Todoist、Microsoft To Do或Google Tasks中的任务所对应的**在The Machine中打开**或**聊天**，页面会询问**要在桌面应用中打开此待办吗？**点击**打开**即可在桌面应用中打开。浏览器中的页面仍可继续使用。

如果想改用Chrome或Edge将控制面板作为应用打开，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于前台时，机器人会隐藏；切换到其他窗口，或最小化、关闭应用窗口时，机器人会重新出现。使用多个显示器时，机器人会出现在应用窗口所在的显示器上，直到你将它拖到别处为止（Hyprland、Sway和KDE中会显示在主显示器上）。如要关闭或打开机器人，请前往设置（Ctrl+逗号，Mac上为Command+逗号），然后选择**显示机器人**。

应用通知遵循控制面板中**设置**>**通知**里的**桌面端**栏设置。请参阅[通知](notifications.md)。
