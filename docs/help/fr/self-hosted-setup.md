---
title: Utiliser The Machine sur votre propre ordinateur
area: getting-started
summary: Installez l’application open source sur Linux, macOS ou Windows. C’est gratuit, avec votre propre modèle et vos propres données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
Faites tourner The Machine gratuitement sur votre ordinateur. Elle est open source (AGPL), et vos données restent chez vous. L’installation nécessite un terminal. Pas la connexion de vos comptes.

## Prérequis

- OpenClaw 2026.11.10 ou une version ultérieure, l’agent open source utilisé par The Machine. L’installateur vous propose de l’installer.
- Python 3.12 ou version ultérieure, et Node.js 24 (24.22.1 ou version ultérieure) ou 26.12.1 ou version ultérieure, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas le compte root.

## Installation

Sous Linux ou macOS (macOS est en version bêta) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Sous Windows (version bêta), l’application s’exécute dans WSL2. Dans PowerShell, exécutez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Cette commande configure WSL2 avec Ubuntu et tout ce dont l’application a besoin, puis lance `./install.sh`.

Vous êtes déjà connecté à Claude Code dans cet environnement et avez un forfait Claude payant ? L’installateur vous demande si votre Machine peut l’utiliser, pour vous éviter de vous reconnecter à un modèle.

L’installateur détecte vos comptes, les connecte un à un et affiche un aperçu de la semaine dernière avant toute activation.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, appuyez sur **Gmail** (ou **Outlook**), puis sur **Associer cette Machine** pour l’associer à votre compte. Si vous n’avez pas de compte, **Utiliser votre propre app** se trouve juste en dessous.
- Appuyez ensuite sur **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). La messagerie et l’agenda sont connectés ensemble.
- Pour les autres sources : **Connexions**, puis le type de source. Pour utiliser votre propre client Google ou application Entra : exécutez `assistant connect` dans un terminal.
- Vérifiez que tout fonctionne avec `assistant doctor`. La commande affiche une solution pour chaque problème.
- L’installateur installe la dernière version signée et met l’application à jour chaque nuit avec des versions signées uniquement, quand aucune tâche n’est en cours. Sous Linux et Windows, la mise à jour s’effectue avec un minuteur système. Sur Mac, elle s’effectue en arrière-plan. Si votre Mac a été en veille toute la nuit, la mise à jour se fait à son réveil. En cas d’échec d’une mise à jour, ou si votre Machine n’a pas été mise à jour depuis une semaine, une tâche vous en informe. Pour effectuer les mises à jour manuellement, définissez `"auto_update": false` dans config.json, puis exécutez de nouveau `./install.sh`.
- Associez-la à votre compte pour que l’application mobile l’ouvre après votre connexion. L’installateur vous le propose à la fin. Pour le faire plus tard, exécutez `assistant pair`. Pour annuler l’association, exécutez `assistant unpair`.

Le guide complet se trouve dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
