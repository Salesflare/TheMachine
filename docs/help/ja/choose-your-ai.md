---
title: 自分のコンピューターで使うAIを選ぶ
area: getting-started
summary: 自分で運用するMachineで、ChatGPTのプラン、Claudeのプラン、またはAPIキーを使えます。
covers: self-hosted
code: machine/engine/own_ai.py, machine/app/own_ai.py, dashboard/settings-own-ai.js
order: 3
translated: 4e92441e62c97326
---
OpenClawを使わず、自分のコンピューターで使う場合は、**設定**の**モデル**でAIを選びます。まだ選んでいない場合、ダッシュボードに**使うAIを選ぶ**と表示されます。

- **ChatGPTで続行**：ChatGPTのプランを使います。**自動で行う作業にも**をオンにしてください。オフのままでは、確認や準備が行われません。
- **Claudeを使う**：Claudeのプランを、自分のMachineのコンピューターでClaude Codeを通じて使います。まず、そのコンピューターにClaude Codeをインストールしてログインしてください。
- **APIキー**：Anthropic、OpenAI、Google Gemini、Mistral、またはOpenRouterのAPIキーを使います。プロバイダーを選び、キーを貼り付けて、**このキーを使う**を押してください。Machineが使った分は、プロバイダーに支払います。キーはそのコンピューターに保存され、再表示されることはありません。

新しい選択肢は、まず短い質問で試します。回答がない場合は、その理由を伝え、これまで使っていたAIを引き続き使います。

ターミナルでは、`assistant ai`でも同じ操作ができます。
