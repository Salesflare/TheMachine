---
title: Lancer The Machine sur votre propre ordinateur
area: getting-started
summary: Installez l’app open source sur Linux, macOS ou Windows. Gratuit, avec votre propre modèle et vos propres données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
Lancez The Machine gratuitement sur votre propre ordinateur. Le code est ouvert (AGPL) et vos données restent chez vous. L’installation nécessite un terminal. La connexion de vos comptes, non.

## Prérequis

- OpenClaw 2026.11.10 ou version ultérieure, l’agent open source utilisé par The Machine. Le programme d’installation vous propose de l’installer.
- Python 3.12 ou version ultérieure et Node.js 24 (24.22.1 ou version ultérieure) ou 26.12.1 ou version ultérieure, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas root.

## Installation

Sous Linux ou macOS (macOS est en version bêta) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Sous Windows (version bêta), l’application s’exécute dans WSL2. Dans PowerShell, exécutez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Cette commande configure WSL2 avec Ubuntu et tout ce dont l’application a besoin, puis exécute `./install.sh`.

Vous êtes déjà connecté à Claude Code et disposez d’un abonnement Claude payant ? Le programme d’installation vous demande si votre Machine peut l’utiliser, pour vous éviter de vous connecter à nouveau à un modèle.

Le programme d’installation détecte vos comptes, les connecte un par un et affiche un aperçu de la semaine dernière avant toute activation.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, appuyez sur **Gmail** (ou **Outlook**), puis sur **Associer cette Machine** pour l’associer à votre compte. Vous n’avez pas de compte ? **Utiliser votre propre app** se trouve juste en dessous.
- Appuyez ensuite sur **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). La messagerie et l’agenda se connectent ensemble.
- Pour les autres sources : **Connexions**, puis le type de source. Pour utiliser votre propre client Google ou votre propre application Entra : `assistant connect` dans un terminal.
- Sur l’ordinateur où votre Machine s’exécute, `assistant open` ouvre votre tableau de bord sans Tailscale. Cette session de navigateur reste active pendant 30 jours après votre dernière utilisation. `assistant open --sign-out` vous déconnecte. Cette commande n’a pas encore été testée sur Mac ni sur Windows.
- Vérifiez tout avec `assistant doctor`. La commande affiche une solution pour chaque problème.
- Le programme installe la dernière version signée et se met à jour chaque nuit, uniquement avec des versions signées, quand aucun processus ne tourne. Sous Linux et Windows, la mise à jour est gérée par un minuteur système. Sur Mac, elle est gérée par une tâche en arrière-plan. Si votre Mac était en veille toute la nuit, la mise à jour se fait à son réveil. Si une mise à jour échoue ou si votre Machine n’a pas été à jour depuis une semaine, une tâche vous le signale. Pour effectuer les mises à jour manuellement, définissez `"auto_update": false` dans config.json, puis exécutez à nouveau `./install.sh`.
- Associez votre Machine à votre compte pour que l’app mobile l’ouvre après votre connexion. Le programme d’installation vous le propose à la fin. Pour le faire plus tard, exécutez `assistant pair`. Pour annuler, exécutez `assistant unpair`.

Le guide complet se trouve dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
