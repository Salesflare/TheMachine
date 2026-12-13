---
title: Mistral
area: connections
summary: MistralのAPIキーを使って、MachineでMistralのモデルを利用できます。Le Chat ProにはAPIクレジットが含まれています。
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## 用途

MistralはヨーロッパのAIプロバイダーです。MistralのAPIキーを使うと、MachineでMistralのモデルを使って読み取りや下書きができます。The Machine独自のAIはありません。リクエストはお使いのアカウントとMistralの利用規約に基づいて、Mistralに直接送信されます。

## APIキーを作成する

Mistralには他のアプリ用のログイン機能がないため、APIキーを使います。[Mistralのコンソール](https://console.mistral.ai/)を開き、APIキーを選んで新しいキーを作成してください。Le Chat Proには毎月のAPIクレジットが含まれています。クレジットを使い切ると、Mistralから利用分が請求されます。

## 接続する

ホスティング版Machineでは、セットアップページを開き、「AI設定」に移動して**その他のAIサービス**を開きます。プロバイダーにMistralを選び、キーを貼り付けて**キーを保存**を押します。まずMistralでキーが確認され、Machineから小さなリクエストが1件送信されます。キーが間違っている場合はその場で表示され、保存されません。

メインモデルにはMistral Largeが設定されます。チャット用やフォールバック用に、より安価なMistral Smallも利用できます。

自分のコンピューターで使う場合は、[モデルガイド](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)をご覧ください。

## 使用量

**設定**の**モデル**には「MistralのAPIキーを使用しています」と表示されます。APIキーには使用制限がないため、バックグラウンドの作業が使用制限で一時停止することはありません。[モデル](model.md)をご覧ください。

## 接続を解除する

セットアップページの「AI設定」で、**キー**にあるMistralの横の**削除**を押します。キーはMachineから削除されます。Mistralがメインモデルだった場合は、接続済みの別のモデルに切り替わります。APIキー自体を無効にするには、Mistralのコンソールで削除してください。
