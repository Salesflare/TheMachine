---
title: Escolha sua IA no seu próprio computador
area: getting-started
summary: Seu plano do ChatGPT, seu plano do Claude ou uma chave de API, em uma Machine executada por você.
covers: self-hosted
code: machine/engine/own_ai.py, machine/app/own_ai.py, dashboard/settings-own-ai.js
order: 3
translated: 4e92441e62c97326
---
Em um computador seu, sem OpenClaw, é em **Configurações** > **Modelo** que você escolhe a IA. Enquanto não houver uma escolhida, o painel mostra **Escolha sua IA**.

- **Continuar com o ChatGPT**: seu plano do ChatGPT. Ative também **Também para o trabalho que ela faz por conta própria**: sem isso, nada é verificado nem preparado para você.
- **Usar Claude**: seu plano do Claude, pelo Claude Code no computador da sua Machine. Instale-o nesse computador e faça login antes.
- **Chave de API**: da Anthropic, OpenAI, Google Gemini, Mistral ou OpenRouter. Escolha o provedor, cole a chave e pressione **Usar esta chave**. Você paga ao provedor pelo que sua Machine usa. A chave fica nesse computador e não é exibida novamente.

Sua Machine testa cada nova opção primeiro com uma pergunta rápida. Se não houver resposta, ela explica o motivo e mantém a IA que já estava selecionada.

No terminal, `assistant ai` faz a mesma coisa.
