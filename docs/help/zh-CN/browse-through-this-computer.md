---
title: 通过桌面应用浏览
area: troubleshooting
summary: 让托管的Machine通过运行桌面应用的电脑访问互联网，这样网站看到的就是你自己的网络。
code: desktop/src/exit.rs, desktop/src/settings.rs
keywords: desktop app, exit node, home internet, office, ip address, linkedin, sign in, proxy
order: 5
translated: d70f93274f6f34f2
---
有些网站（例如LinkedIn）会拒绝从云端浏览器登录。登录[桌面应用](desktop-app.md)后，托管的Machine就能通过运行该应用的电脑访问互联网。这样，网站看到的就是你家里或办公室的网络，而不是数据中心。

## 开启此功能

此功能即将面向托管的Machine推出，目前还不能使用。你的Machine支持此功能后，默认会启用。在桌面应用的“设置”中，找到开关**让我的Machine通过这台电脑浏览**。关闭后，你的Machine会立即恢复直接访问互联网。

你的Machine通过这台电脑浏览时，机器人的方框以及菜单栏或任务栏中的应用图标会显示**你的Machine正在通过这台电脑浏览**。

## 哪些流量会经过这台电脑

只有你的Machine访问网站时的浏览器流量会经过这台电脑：目标是公共互联网地址上的80和443端口。应用不会连接这台电脑本身、你的家庭或办公室网络，也不会连接其他专用地址，并且不会在你的电脑上开放任何端口。流量限制为下载4 MB/s、上传1 MB/s，每天2 GB。

## 电脑关机时

你的Machine浏览器会直接从Machine访问互联网；应用再次运行后，流量就会重新经过这台电脑。
