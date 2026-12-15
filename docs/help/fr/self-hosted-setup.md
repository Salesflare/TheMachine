---
title: Installer The Machine sur votre propre ordinateur
area: getting-started
summary: Installez l’app open source sur Linux, macOS ou Windows. C’est gratuit, et vous gardez votre modèle et vos données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
Utilisez The Machine gratuitement sur votre ordinateur. Le logiciel est open source (AGPL) et vos données restent chez vous. L’installation nécessite un terminal. La connexion de vos comptes, non.

## Prérequis

- OpenClaw 2026.11.10 ou version ultérieure, l’agent open source utilisé par The Machine. L’installateur vous propose de l’installer.
- Python 3.12 ou version ultérieure, et Node.js 24 (24.22.1 ou version ultérieure) ou 26.12.1 ou version ultérieure, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas root.

## Installation

Sous Linux ou macOS (macOS est en version bêta) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Sous Windows (version bêta), l’application s’exécute dans WSL2. Dans PowerShell, exécutez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. La commande configure WSL2 avec Ubuntu et tous les éléments nécessaires à l’application, puis exécute `./install.sh`.

L’installateur détecte vos comptes, les connecte un par un et affiche un aperçu de la semaine dernière avant d’activer quoi que ce soit.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, appuyez sur **Gmail** (ou **Outlook**), puis sur **Associer cette Machine** pour l’associer à votre compte. Si vous n’avez pas de compte, **Utiliser votre propre app** se trouve juste en dessous.
- Appuyez ensuite sur **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). Votre messagerie et votre agenda se connectent ensemble.
- Pour les autres sources, appuyez sur **Connexions**, puis sur le type de source. Pour utiliser votre propre client Google ou votre propre app Entra : `assistant connect` dans un terminal.
- Vérifiez que tout fonctionne avec `assistant doctor`. La commande affiche une solution pour chaque problème.
- L’application installe la version signée la plus récente et se met à jour chaque nuit, uniquement avec des versions signées, quand rien n’est en cours d’exécution. Sous Linux et Windows, les mises à jour sont gérées par un minuteur système. Sur Mac, elles sont gérées par une tâche en arrière-plan. Si votre Mac est resté en veille toute la nuit, la mise à jour s’installe à son réveil. Si une mise à jour échoue ou si votre Machine n’a pas été à jour depuis une semaine, une tâche vous en informe. Pour mettre à jour manuellement, définissez `"auto_update": false` dans config.json, puis relancez `./install.sh`.
- Associez votre Machine à votre compte pour que l’app mobile l’ouvre après votre connexion. L’installateur vous le propose à la fin. Pour le faire plus tard, exécutez `assistant pair`. Dissocier votre Machine supprime ce lien.

Le guide complet se trouve dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
