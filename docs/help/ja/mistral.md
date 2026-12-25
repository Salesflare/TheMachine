---
title: Mistral
area: connections
summary: MistralのAPIキーを使って、MachineでMistralのモデルを実行できます。Le Chat ProにはAPIクレジットが含まれています。
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## 用途

MistralはヨーロッパのAIプロバイダーです。MistralのAPIキーを使うと、MachineはMistralのモデルで読み取りや下書きの作成を行います。AIモデルのトレーニングは行いません。リクエストはお客様のアカウントとMistralの利用規約に基づき、Mistralに直接送信されます。Included AIを選ぶと、Microsoft Azure OpenAIで実行されます。リクエストがEU域外で処理される場合もあります。

## キーを作成する

Mistralには他のアプリ向けのログイン機能がないため、APIキーを使います。[Mistralコンソール](https://console.mistral.ai/)を開き、APIキーのページでキーを作成してください。Le Chat Proには毎月のAPIクレジットが含まれています。クレジットを使い切ると、Mistralから利用量に応じて請求されます。

## 接続する

ホスティング版 Machineでは、セットアップページを開き、「AI」に移動して**その他のAIサービス**を開きます。プロバイダーにMistralを選び、キーを貼り付けて**キーを保存**を押します。まずMistralでキーが確認され、Machineがごく小さなリクエストを1件送信してテストします。キーが正しくない場合はその場で表示され、保存されません。

メインモデルはMistral Largeになります。チャット用やフォールバック用に、より安価なMistral Smallも使えます。

自分のコンピューターで使う場合は、[モデルガイド](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)をご覧ください。

## 使用状況

**設定**の**モデル**には「MistralのAPIキーを使用」と表示されます。APIキーには使用制限がないため、バックグラウンド処理がキーの使用制限で一時停止することはありません。[モデル](model.md)をご覧ください。

## 削除する

セットアップページの「AI」で、**キー**にあるMistralの横の**削除**を押します。キーはMachineから削除されます。Mistralがメインモデルとして使われていた場合は、接続済みの別のモデルに切り替わります。キー自体を無効にするには、Mistralコンソールで削除してください。削除するまではキーを引き続き使用でき、期限が切れるまではMachineの古い暗号化バックアップにもキーが残る場合があります。
