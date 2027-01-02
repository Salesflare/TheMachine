---
title: 桌面应用
area: getting-started
summary: 在Windows、Mac和Linux上使用The Machine：在独立窗口中查看你的仪表板，还能让一个机器人待在屏幕角落。
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
桌面应用会在独立窗口中打开你的仪表板。屏幕角落里还有一个小机器人：点击它即可添加待办、询问消息相关问题，或查看待你处理的内容。这还是一个原型。

## 下载

每个链接始终提供最新版本：

- Windows 10或11，64位：[the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- macOS 14或更新版本的Mac：[Mac App Store](https://apps.apple.com/app/id6829875215)。macOS 13或不使用应用商店：[the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux，64位：[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage)、适用于Ubuntu和Debian的[.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb)，或适用于Arch和Omarchy的[PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD)

你的仪表板中也有这些下载链接。在电脑上，依次点击**设置**、**应用**，即可看到全部三个版本；当前电脑对应的版本会标记为**这台电脑**。Mac版本会打开Mac App Store。**充分利用The Machine**待办中有**下载桌面端应用**，可下载适用于你电脑的版本，或打开下方的Linux安装步骤。登录你的Machine后，这项待办就会消失。手机上和桌面应用中都不会显示这些内容。

## Windows

打开安装程序即可。它只会为你安装，无需管理员权限，并由Salesflare签名。如果电脑之前没有使用过WebView2，准备环境会多花几秒钟，完成后应用会立即启动。应用会自动更新（见下方“更新”）。

## Mac

在macOS 14或更新版本的Apple芯片或Intel Mac上，可从Mac App Store下载。应用商店会自动更新应用。

zip文件适用于macOS 13或更新版本，里面是同一个应用。解压后，将The Machine移到“应用程序”文件夹，再从那里打开。macOS会询问一次是否打开来自互联网的应用，选择**打开**即可。应用经过签名和公证，并会自动更新。

## Linux

- 适用于任何发行版：运行`chmod +x`，将AppImage设为可执行文件，然后启动它。如果提示缺少FUSE，请安装`fuse3`。
- 适用于Ubuntu 22.04、Debian 12或更新版本：运行`sudo apt install ./the-machine-desktop-amd64.deb`。它会一并安装WebKitGTK和gtk-layer-shell。
- 适用于Arch和Omarchy：将PKGBUILD放进一个空文件夹，然后在该文件夹中运行`makepkg -si`。它会下载对应版本，根据文件中的校验和进行检查，然后安装。在Omarchy使用的Hyprland上，机器人会显示在其他窗口上方，且不会占用自己的窗口。

AppImage和.deb都经过签名。如果AppImage放在你的文件夹中，例如~/Applications，它会自动更新。.deb和Arch软件包则由apt和pacman管理：有新版本时，机器人的菜单会显示“更新已就绪…”，设置中会提供适用于.deb或PKGBUILD的**下载**选项。解压到文件夹中的AppImage不会自动更新，请直接使用AppImage文件。

## 更新

在Windows、非应用商店版本的Mac，以及AppImage版本上，应用每隔几小时就会检查并下载新版本。只有在不会打断任何操作时才会安装更新：退出应用时、应用刚启动后，或所有窗口都关闭半小时后。只要有应用窗口打开，或应用正在录制会议，就不会安装更新；此时会等到录制结束后再更新。

若要立即安装更新，请使用时钟旁的应用图标，或打开应用的设置。更新完成后，设置中会显示提示。

## 检查下载文件

每个文件都附有GitHub构建来源信息，可证明它是由The Machine自己的工作流根据The Machine的代码构建的。使用[GitHub CLI](https://cli.github.com)运行：`gh attestation verify <file> -R Salesflare/TheMachine`。

Linux的AppImage和.deb旁边也有签名文件（文件名相同，后缀为`.sig`），签名所用的密钥也用于验证应用更新。如何使用minisign验证，请参阅[桌面应用README](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases)。

## 登录

首次打开时，应用窗口会显示登录页面。如果是托管的Machine或The Machine Network上的Machine，应用会在浏览器中打开你的账号页面，然后返回应用。自托管的Machine需要填写自己的地址，该地址需来自Tailscale网络中的电脑。如果你的Machine本身运行在这台电脑上（Linux或macOS），应用无需使用Tailscale即可自动登录。

你的Machine中的页面可以通过专属链接`computer.themachine.desktop://open`调出应用。此链接只能打开应用、某项待办，或你正在设置的登录流程。

在Todoist、Microsoft To Do或Google Tasks中，如果待办上的**Open in The Machine**或**聊天**链接是在浏览器中打开的，并且这台电脑上正在使用桌面应用，页面会询问**要在桌面端应用中打开此待办吗？**点击**打开**即可在桌面应用中查看。浏览器页面仍可继续使用。

TickTick副本正文中的**Open in The Machine**链接也有相同效果。

如果想改用Chrome或Edge将仪表板作为应用使用，请参阅[安装应用](phone-app.md)。

## 机器人

应用窗口位于最前方时，机器人会隐藏；切换到其他窗口，或最小化、关闭应用窗口时，机器人会重新出现。使用多个显示器时，机器人会显示在应用窗口所在的屏幕上，直到你将它拖到别处（在Hyprland、Sway和KDE上则显示在主屏幕上）。要开启或关闭机器人，请依次点击设置（Ctrl+逗号，Mac上按Command+逗号）和**显示机器人**。

如果你的Machine正在重启，或连续三次都没有响应，机器人框中会显示提示。Machine一旦响应，提示就会消失。

你交代的工作准备好后，机器人可以举手提醒你，而不发送通知。这项功能目前正在试用，详见[通知](notifications.md#the-robot-raises-its-hand)。

## 截图创建待办

在应用菜单中选择**截屏到The Machine**：Windows上点击时钟旁的应用图标，Mac上点击菜单栏中的应用图标。所有系统上也可以在机器人的菜单中找到此选项（右键点击机器人）。选择一个区域或窗口后，会打开包含截图的**新建待办**。按Esc键取消，不会截取屏幕。只有你手动添加后，待办才会创建。

也可以在任何程序中按Ctrl+Shift+9（Mac上按Command-Shift-9）。可以在设置中关闭这些快捷键。Linux的Wayland上默认关闭这些快捷键：在设置中开启后，桌面环境会先询问你。如果其他程序使用了相同的快捷键，这些快捷键仍由该程序使用。

Mac上，macOS会询问一次是否允许The Machine录制屏幕。如果选择不允许，可前往“系统设置”>“隐私与安全性”>“屏幕与系统音频录制”中授权。使用Mac App Store版应用时，可以选择窗口或屏幕，macOS不会询问。Windows也不会询问。Linux上，桌面环境可能会先询问；有些桌面环境不支持截图，这种情况下，菜单中不会显示此选项。

## 录制会议

应用可以在没有机器人加入通话的情况下录音：将麦克风声音和电脑播放的声音录在同一条音轨中。Linux上始终支持录音；Windows（64位）和Mac上则需要你的Machine已开启此功能。

要录制任何通话，请右键点击机器人（或打开机器人框并点击三个点），然后选择**录制会议**。Windows上也可以点击时钟旁的应用图标，再选择**录制会议**；Mac上则点击菜单栏中的应用图标。

日历中的Zoom、Meet或Teams会议开始时，机器人会询问是否录制（如果机器人未显示，则会发送通知）。只有你选择**录制**后才会开始录制。如果会议记录已经由Zoom、Meet或Teams提供，就不会显示录制选项。由其他人主持的Zoom会议则会显示，因为Zoom只会提供你自己主持的会议记录。

录制时，机器人会显示红点和录制时长。点击它即可暂停或停止录制。通话结束后，录制会自动停止，最长录制时间为2小时。请告知会议中的其他人你正在录制。

你的Machine会以30秒为一段接收音频，只保留文字，并像处理[手表](wear-os.md)录音一样生成记录和待办。断网时，音频片段会保存在你的电脑上，只有你能读取，联网后再发送。录音只会发送到你录制时登录的Machine。

应用通知遵循仪表板中**设置**>**通知**里的**桌面端**栏设置。请参阅[通知](notifications.md)。
