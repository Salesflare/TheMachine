---
title: 桌面应用
area: getting-started
summary: 适用于Windows、Mac和Linux的The Machine：在独立窗口中查看控制面板，也能在屏幕角落使用机器人。
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
桌面应用会在独立窗口中打开你的控制面板。屏幕角落里还有一个小机器人，点击它即可添加待办、询问消息相关问题，或查看待你处理的事项。目前这是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 13或更新版本的Mac：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你的控制面板中也有这些下载链接。在电脑上，打开**设置**>**应用**，可以看到全部三个应用，你正在使用的电脑会标为**这台电脑**。**充分利用The Machine**待办中有一项**下载桌面应用**，点击后会下载适用于你电脑的版本，或打开下方的Linux安装步骤。你在应用中登录你的Machine后，这项待办就会消失。手机上或桌面应用内都不会显示这些内容。

## Windows

打开安装程序即可。应用只会为你安装，无需管理员权限，并由Salesflare签名。如果电脑上还没有任何应用使用过WebView2，安装程序会多花几秒钟完成准备，之后应用就会立即启动。应用会自动更新，新版本就绪时会在设置中提示你。

## Mac

解压zip文件，将The Machine移到“应用程序”文件夹，然后在那里打开。macOS首次会询问你是否要打开从互联网下载的应用，请选择“打开”。应用已经签名并经过公证，也会自动更新。

## Linux

- 适用于所有发行版：使用`chmod +x`将AppImage设为可执行文件，然后启动它。如果提示缺少FUSE，请安装`fuse3`。
- Ubuntu 22.04、Debian 12或更新版本：`sudo apt install ./the-machine-desktop-amd64.deb`。其中包含WebKitGTK和gtk-layer-shell。
- Arch和Omarchy：将PKGBUILD放入空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，使用文件中的校验和进行验证，然后安装。在Omarchy使用的Hyprland上，机器人会保持在其他窗口上方，不会拥有自己的窗口。

AppImage放在你的文件夹中（例如~/Applications）时会自动更新，新版本就绪时会在设置中提示你。.deb和Arch软件包由apt和pacman管理：有新版本时，设置中会提示你，并提供适用于.deb或PKGBUILD的**下载**选项。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 验证下载

每个文件都带有GitHub构建来源证明，显示它由The Machine自己的工作流根据The Machine代码构建。使用[GitHub CLI](https://cli.github.com)：`gh attestation verify <file> -R Salesflare/TheMachine`。

## 登录

首次启动时，应用窗口会打开登录页面。如果使用托管的Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写它自己的地址，该地址需从你的Tailscale网络中的电脑访问。

你的Machine中的页面可以通过专用链接将应用切换到前台：`computer.themachine.desktop://open`。该链接只会打开应用，不会传递任何内容。

如果想将控制面板作为Chrome或Edge中的应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口处于前台时，机器人会隐藏；切换到其他窗口，或最小化、关闭应用窗口后，它会重新出现。如果有多个显示器，机器人会显示在应用窗口所在的屏幕上，直到你将它拖到其他位置（Hyprland、Sway和KDE中会显示在主屏幕上）。要关闭或开启机器人，请打开**设置**（Ctrl+comma；Mac上为Command-comma），然后选择**显示机器人**。

应用通知会遵循控制面板中“设置”>“通知”的**桌面端**列设置。请参阅[通知](notifications.md)。
