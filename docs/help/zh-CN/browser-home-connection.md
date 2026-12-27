---
title: 浏览器通过家庭网络连接
area: troubleshooting
summary: 通过Tailscale让托管的Machine浏览器使用家庭网络访问网站，这样网站就会接受它的登录。
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
有些网站，比如LinkedIn、X，以及需要通过Cloudflare验证的网站，会拒绝来自云端浏览器的登录。你可以在设置页面通过Tailscale，让托管的Machine浏览器改用家庭网络访问这些网站。这个方法免费，大约需要10分钟，大部分步骤会自动完成。

## 设置

1. 在设置页面的Machine浏览器选项下，选择**Tailscale**，然后点击**登录Tailscale**。登录账号，或在Tailscale注册一个免费账号。
2. 在家里一台常开电脑上安装Tailscale，并使用同一个账号登录。不要用手机，手机会休眠。
3. 将这台电脑设为出口节点。设置页面会显示对应系统的菜单。在Linux上运行`sudo tailscale set --advertise-exit-node`。
4. 点击**在Tailscale中打开**并允许访问：Machine设置、编辑路由设置、用作出口节点、保存。在同一个菜单中，选择关闭密钥过期。

设置页面会自动勾选每个已完成的步骤。如果只有一个出口节点，浏览器会立即开始使用它。如果有多个出口节点，选择一个，然后点击**使用此出口节点**。

## 测试

点击**测试**。页面会显示网站看到的浏览器位置，包括所在城市和互联网服务提供商。

## 家里的电脑关机时

这时，浏览器会直接通过你的Machine访问网站；等电脑重新开机后，就会再次通过家庭网络访问。Tailscale已退出登录？点击**重新登录**。如果没有关闭密钥过期，Tailscale会在6个月后让设备退出登录。设置页面会显示日期。

## 停止使用

点击**停止使用**，让浏览器恢复直接访问。点击**同时让它退出Tailscale**，也会让你的Machine浏览器退出Tailscale。之后，它会在Tailscale管理控制台中显示为“已过期”，你可以在那里将它移除。
