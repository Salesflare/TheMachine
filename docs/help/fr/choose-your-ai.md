---
title: Choisir votre IA sur votre propre ordinateur
area: getting-started
summary: Votre abonnement ChatGPT, votre abonnement Claude ou une clé API, sur une Machine que vous faites tourner vous-même.
covers: self-hosted
code: machine/engine/own_ai.py, machine/app/own_ai.py, dashboard/settings-own-ai.js
order: 3
translated: 4e92441e62c97326
---
Sur votre ordinateur, sans OpenClaw, choisissez l’IA dans **Paramètres**, puis **Modèle**. Tant qu’aucune IA n’est sélectionnée, le tableau de bord affiche **Choisir votre IA**.

- **Continuer avec ChatGPT** : votre abonnement ChatGPT. Activez aussi **Aussi pour les tâches qu’elle effectue seule** : sinon, rien n’est vérifié ni préparé pour vous.
- **Utiliser Claude** : votre abonnement Claude, via Claude Code sur l’ordinateur de votre Machine. Installez-le sur cet ordinateur et connectez-vous d’abord.
- **Clé API** : obtenue auprès d’Anthropic, OpenAI, Google Gemini, Mistral ou OpenRouter. Choisissez le fournisseur, collez la clé et appuyez sur **Utiliser cette clé**. Vous payez le fournisseur pour l’utilisation de votre Machine. La clé reste sur cet ordinateur et ne s’affiche plus jamais.

Votre Machine teste chaque nouveau choix avec une courte question. Si elle n’obtient pas de réponse, elle vous explique pourquoi et conserve l’IA qu’elle utilisait.

Dans un terminal, `assistant ai` fait la même chose.
