---
title: Mistral
area: connections
summary: MistralのAPIキーを使って、MachineでMistralのモデルを実行できます。Le Chat ProにはAPIクレジットが含まれます。
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## 用途

MistralはヨーロッパのAIプロバイダーです。MistralのAPIキーを設定すると、MachineでMistralのモデルを使って読み込みや下書きの作成ができます。AIモデルのトレーニングは行いません。リクエストはお客様のアカウントとMistralの利用規約に基づき、直接Mistralに送信されます。代わりにIncluded AIを選ぶと、Microsoft Azure OpenAIで実行されます。リクエストはEU外で処理されることもあります。

## APIキーを作成する

Mistralには他のアプリ向けのログイン機能がないため、APIキーを使います。[Mistralのコンソール](https://console.mistral.ai/)を開き、API keysからキーを作成してください。Le Chat Proには毎月のAPIクレジットが含まれます。クレジットを使い切ると、以降はMistralから利用分が請求されます。

## 接続する

ホスティング版 Machineでは、セットアップページを開き、「Your AI」に移動して**Other AI services**を開きます。プロバイダーにMistralを選び、キーを貼り付けて**Save key**を押します。まずMistralでキーを確認し、Machineからごく小さなリクエストを1件送って試します。キーが正しくない場合はその場で表示され、保存されません。

Mistral Largeがメインモデルになります。Mistral Smallも利用でき、チャット用やフォールバック用の低価格な選択肢です。

自分のコンピューターで使う場合は、[モデルガイド](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md)をご覧ください。

## 使用状況

**設定**の**モデル**には「MistralのAPIキーを使用」と表示されます。APIキーには使用上限がないため、バックグラウンド処理が停止することはありません。[モデル](model.md)をご覧ください。

## 削除する

セットアップページの「Your AI」で、**Keys**にあるMistralの横の**削除**を押します。キーはMachineから削除されます。Mistralがメインモデルとして使われていた場合は、接続済みの別のモデルに切り替わります。APIキー自体を無効にするには、Mistralのコンソールで削除してください。
