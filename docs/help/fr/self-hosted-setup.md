---
title: Exécuter The Machine sur votre ordinateur
area: getting-started
summary: Installez l’application open source sur Linux, macOS ou Windows. C’est gratuit, avec votre propre modèle et vos propres données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 967e37b77aedb893
---
Utilisez The Machine gratuitement sur votre ordinateur. Le code est ouvert (AGPL) et vos données restent chez vous. L’installation nécessite un terminal, mais pas la connexion de vos comptes.

## Configuration requise

- OpenClaw 2026.11.10 ou version ultérieure, l’agent open source utilisé par The Machine. Le programme d’installation vous propose de l’installer.
- Python 3.12 ou version ultérieure, et Node.js 24 (24.22.1 ou version ultérieure) ou 26.12.1 ou version ultérieure, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas le compte root.

## Installation

Sous Linux ou macOS (version bêta sur macOS) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Sous Windows (version bêta), l’application fonctionne dans WSL2. Dans PowerShell, exécutez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. La commande configure WSL2 avec Ubuntu et tous les éléments nécessaires, puis exécute `./install.sh`.

Le programme d’installation détecte vos comptes, les connecte un par un et affiche un aperçu de la semaine dernière avant toute activation.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, sélectionnez **Gmail** (ou **Outlook**), puis **Associer cette Machine** pour l’associer à votre compte. Si vous n’avez pas de compte, sélectionnez **Utiliser votre propre app**, juste en dessous.
- Sélectionnez ensuite **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). La messagerie et l’agenda sont connectés ensemble.
- Pour les autres sources, sélectionnez **Connexions**, puis le type de source. Pour utiliser votre propre client Google ou votre propre application Entra : `assistant connect` dans un terminal.
- Vérifiez que tout fonctionne avec `assistant doctor`. La commande indique comment corriger chaque problème.
- La dernière version signée est installée et l’application se met à jour chaque nuit, uniquement avec des versions signées, lorsqu’aucune tâche n’est en cours. Sous Linux et Windows, la mise à jour utilise un minuteur système. Sur Mac, elle s’effectue en arrière-plan. Si votre Mac était en veille toute la nuit, la mise à jour se fait à son réveil. En cas d’échec d’une mise à jour, ou si votre Machine n’a pas été à jour depuis une semaine, une tâche vous en informe. Pour effectuer la mise à jour manuellement, définissez `"auto_update": false` dans config.json, puis exécutez de nouveau `./install.sh`.
- Associez cette Machine à votre compte pour que l’app mobile l’ouvre après votre connexion. La dissociation supprime ce lien.

Consultez le guide complet dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
