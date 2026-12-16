---
title: Exécuter The Machine sur votre propre ordinateur
area: getting-started
summary: Installez l’application open source sur Linux, macOS ou Windows. C’est gratuit, avec votre propre modèle et vos propres données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
Exécutez The Machine gratuitement sur votre ordinateur. Le logiciel est open source (AGPL) et vos données restent chez vous. L’installation nécessite un terminal. La connexion de vos comptes, non.

## Prérequis

- OpenClaw 2026.11.10 ou version ultérieure, l’agent open source sur lequel repose The Machine. Le programme d’installation vous propose de l’installer.
- Python 3.12 ou version ultérieure, et Node.js 24 (24.22.1 ou version ultérieure) ou 26.12.1 ou version ultérieure, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas le compte root.

## Installation

Sous Linux ou macOS (la version macOS est en bêta) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Sous Windows (bêta), l’application s’exécute dans WSL2. Dans PowerShell, exécutez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. La commande configure WSL2 avec Ubuntu et tous les éléments nécessaires à l’application, puis exécute `./install.sh`.

Vous êtes déjà connecté à Claude Code et disposez d’un abonnement Claude payant ? Le programme d’installation vous demande si votre Machine peut l’utiliser, pour vous éviter de vous connecter à nouveau à un modèle.

Le programme d’installation détecte vos comptes, les connecte un par un et affiche un aperçu de la semaine dernière avant toute activation.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, appuyez sur **Gmail** (ou **Outlook**), puis sur **Associer cette Machine** pour l’associer à votre compte. Vous n’avez pas de compte ? **Utiliser votre propre app** se trouve juste en dessous.
- Appuyez ensuite sur **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). La messagerie et l’agenda sont connectés ensemble.
- Si vous avez ignoré l’aperçu, votre Machine commence sa première analyse dès que votre IA a réussi un court test et qu’elle a reçu son premier e-mail. **Tâches** affiche sa progression, puis ce qu’elle a lu.
- Pour les autres sources : **Connexions**, puis le type de source. Pour utiliser votre propre client Google ou votre propre application Entra : exécutez `assistant connect` dans un terminal.
- Sur l’ordinateur où votre Machine s’exécute, `assistant open` ouvre votre tableau de bord sans Tailscale. Après une première installation, le tableau de bord s’ouvre automatiquement à la fin. Cette session de navigateur reste ouverte pendant 30 jours après votre dernière utilisation. `assistant open --sign-out` vous déconnecte. Cette fonction n’a pas encore été testée sur Mac ni sous Windows.
- Vérifiez que tout fonctionne avec `assistant doctor`. La commande affiche une solution pour chaque problème.
- Le programme installe la dernière version signée et se met à jour chaque nuit, uniquement avec des versions signées et lorsqu’aucune tâche n’est en cours. Sous Linux et Windows, la mise à jour s’effectue avec un minuteur système ; sur Mac, avec une tâche en arrière-plan. Si un Mac est resté en veille toute la nuit, la mise à jour s’effectue à son réveil. En cas d’échec d’une mise à jour, ou si votre Machine n’a pas été à jour depuis une semaine, une tâche vous en informe. Pour effectuer les mises à jour manuellement, définissez `"auto_update": false` dans config.json, puis exécutez de nouveau `./install.sh`.
- Associez votre Machine à votre compte : l’application mobile l’ouvre après votre connexion. Le programme d’installation vous le propose à la fin. Pour le faire plus tard, exécutez `assistant pair`. Pour annuler, exécutez `assistant unpair`.

Consultez le guide complet dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
