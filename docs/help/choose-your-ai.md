---
title: Choose your AI on your own computer
area: getting-started
summary: Your ChatGPT plan, your Claude plan or an API key, on a Machine you run yourself.
covers: self-hosted
code: machine/engine/own_ai.py, machine/app/own_ai.py, dashboard/settings-own-ai.js
order: 3
---
On a computer of your own, without OpenClaw, **Settings**, **Model** is where you choose the AI. Until there is one, the dashboard says **Choose your AI**.

- **Continue with ChatGPT**: your ChatGPT plan. Turn on **Also for work it does by itself** too: without it, nothing gets checked or prepared for you.
- **Use Claude**: your Claude plan, through Claude Code on your Machine's computer. Install it there and sign in first.
- **API key**: from Anthropic, OpenAI, Google Gemini, Mistral or OpenRouter. Pick the provider, paste the key and press **Use this key**. You pay the provider for what your Machine uses. The key stays on that computer and is never shown again.

Your Machine tries a new choice with a short question first. No answer? Then it says why and keeps the AI it had.

In a terminal, `assistant ai` does the same.
