---
title: 已退出网站登录
area: troubleshooting
summary: LinkedIn或X将你的Machine退出了登录。重新登录一次，或保存登录信息，以后一键重新登录。
covers:
code: browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 3b7fe95c562e7017
---
你的Machine会通过自带的浏览器访问LinkedIn和X等网站。有时，网站会将你的Machine退出登录。

## 重新登录

**连接**和待办列表顶部会显示已退出登录的提示。点击**在此登录**，然后在信息中心的小窗口中登录。

勾选**保存以备下次使用**，下次遇到这种情况时就能一键重新登录。密码会加密保存在你的Machine上，AI永远无法看到。如果一个网站有多个账号，点击**另存为**可以为这个账号命名（工作、个人）。如果待办没有说明使用哪个账号，对话框会询问你。

## 密码和验证码

请自行输入密码。两步验证的验证码也需要你输入。

已保存的登录信息位于**连接**>**登录方式**。点击**忘记**可移除某个登录信息。点击**导入**可从密码管理器导入登录信息：在你的Machine浏览器中打开密码管理器自带的导出页面，或导入导出文件。

## 网站拒绝登录或要求完成人机验证

LinkedIn、X以及使用Cloudflare验证的网站通常会拒绝来自云端浏览器的登录。在托管版Machine上，登录页面会显示**通过家中网络登录**。点击后会打开设置页面，你可以让你的Machine浏览器通过Tailscale使用家中网络访问互联网，或通过自己的代理访问互联网。然后重新登录。

如果使用自己的电脑，则无需进行这些操作，因为电脑的浏览器已经连接到家中网络。
