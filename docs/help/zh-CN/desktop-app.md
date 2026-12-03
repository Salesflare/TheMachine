---
title: 桌面应用
area: getting-started
summary: 在Windows、Mac和Linux上使用The Machine：在独立窗口中查看仪表盘，屏幕一角还有一个机器人。
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
桌面应用会在独立窗口中打开你的仪表盘。屏幕一角有个小机器人，点击它即可添加待办、询问消息相关问题，或查看待你处理的事项。这还是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac，macOS 14或更新版本：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或无法使用应用商店时：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你的仪表盘中也有这些下载链接。在电脑上打开“设置”>“应用”，可以看到这三个版本；当前电脑对应的版本会标记为**这台电脑**。Mac上的链接会打开Mac App Store。**充分利用The Machine**待办中有**下载桌面应用**，点击后会下载适用于你电脑的版本，或打开下方的Linux安装步骤。登录你的Machine后，这条待办就会消失。手机上或桌面应用中不会显示这些内容。

## Windows

打开安装程序即可。它只会为你安装，无需管理员权限，且由Salesflare签名。如果电脑之前没有使用过WebView2，准备就绪需要多花几秒钟；完成后应用会立即启动。应用会自动更新；有新版本可用时，可以在设置中查看。

## Mac

在macOS 14或更新版本的Apple芯片或Intel芯片Mac上，从Mac App Store下载。应用商店会自动更新应用。

macOS 13或更新版本也可以使用zip包，里面是同一个应用。解压后，将The Machine移到“应用程序”文件夹，然后从那里打开。macOS首次询问是否打开来自互联网的应用时，选择“打开”。应用已签名并经过公证，也会自动更新。

## Linux

- 适用于任何发行版：运行`chmod +x`，将AppImage设为可执行文件，然后启动。如果提示缺少FUSE，请安装`fuse3`。
- Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。它会一并安装WebKitGTK和gtk-layer-shell。
- Arch和Omarchy：将PKGBUILD放入空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行验证，然后安装。在Omarchy使用的Hyprland上，机器人会显示在其他窗口上方，且不占用自己的窗口。

如果AppImage放在你的文件夹中（例如~/Applications），它会自动更新；有新版本可用时，可以在设置中查看。.deb和Arch软件包由apt和pacman管理；有新版本时，设置会提示你，并提供适用于.deb或PKGBUILD的“下载”选项。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 验证下载

每个文件都有GitHub的构建来源证明，表明它由The Machine自己的工作流根据The Machine的代码构建。使用[GitHub CLI](https://cli.github.com)：`gh attestation verify <file> -R Salesflare/TheMachine`。

## 登录

首次使用时，应用窗口会打开登录页面。对于托管的Machine或位于The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写它自己的地址，该地址需能从你的Tailscale网络中的电脑访问。

你的Machine页面可以通过专属链接将应用切换到前台：`computer.themachine.desktop://open`。此链接只会打开应用，不会传递任何内容。

如果想改用Chrome或Edge将仪表盘作为应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于前台时，机器人会隐藏；其他窗口位于前台时，或你最小化、关闭应用窗口时，机器人会重新出现。连接多个显示器时，机器人会显示在应用窗口所在的显示器上，直到你将它拖到其他显示器上（在Hyprland、Sway和KDE上，它会显示在主显示器上）。要关闭或开启机器人，请前往“设置”（Ctrl+comma；Mac上为Command-comma），然后选择**显示机器人**。

应用通知会遵循仪表盘“设置”>“通知”中的**桌面端**列。请参阅[通知](notifications.md)。
