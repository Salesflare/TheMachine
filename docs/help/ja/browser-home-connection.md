---
title: ブラウザーの通信に自宅の接続を使う
area: troubleshooting
summary: Tailscaleを使って、ホスティング版Machineのブラウザーを自宅のインターネット経由で接続し、サイトにログインできるようにします。
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
LinkedInやX、Cloudflareのチェックがあるサイトなどでは、クラウド上のブラウザーからのログインが拒否されることがあります。設定ページからTailscaleを使うと、ホスティング版Machineのブラウザーを自宅のインターネット経由で接続できます。無料で、所要時間は約10分です。ほとんどの手順は自動で進みます。

## 設定する

1. 設定ページでMachineのブラウザーの下にある**Tailscale**を選び、**Tailscaleでログイン**を押します。ログインするか、無料アカウントを作成します。
2. 自宅で常時起動しているコンピューターにTailscaleをインストールし、同じアカウントでログインします。スマートフォンは使わないでください。スリープするためです。
3. そのコンピューターを出口ノードにします。設定ページにOSごとのメニューが表示されます。Linuxでは`sudo tailscale set --advertise-exit-node`を実行します。
4. **Tailscaleで開く**を押し、次の設定を許可します。「Machine設定」、「ルート設定を編集」、「出口ノードとして使用」、「保存」。同じメニューで「キーの有効期限を無効にする」を選びます。

設定ページでは各ステップが自動で完了扱いになります。出口ノードが1つの場合、ブラウザーはすぐにそのノードを使い始めます。複数ある場合は、1つ選んで**この出口ノードを使用**を押します。

## 確認する

**試す**を押します。ページに、ウェブサイトから見えるブラウザーの接続場所（市区町村とインターネットプロバイダー）が表示されます。

## 自宅のコンピューターがオフのとき

ブラウザーはMachineから直接接続し、コンピューターが再びオンになると自宅経由の接続に戻ります。Tailscaleからログアウトした場合は、**再度ログイン**を押します。キーの有効期限が無効になっていない場合、Tailscaleは6か月後にデバイスからログアウトします。設定ページに日付が表示されます。

## 使用を停止する

**使用を停止**を押すと、再び直接接続します。**Tailscaleからもログアウト**を選ぶと、MachineのブラウザーもTailscaleからログアウトします。その後、Tailscaleの管理コンソールでは「期限切れ」と表示されます。そこから削除できます。
