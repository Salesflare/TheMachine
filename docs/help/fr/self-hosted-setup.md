---
title: Lancer The Machine sur votre ordinateur
area: getting-started
summary: Installez l’app open source sur Linux, macOS ou Windows. C’est gratuit, et vous utilisez votre propre modèle et vos propres données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
Lancez The Machine gratuitement sur votre ordinateur. Elle est open source (AGPL), et vos données restent chez vous. L’installation nécessite un terminal, mais pas la connexion de vos comptes.

## Ce qu’il vous faut

- OpenClaw 2026.11.10 ou une version plus récente, l’agent open source sur lequel repose The Machine. L’installateur propose de l’installer.
- Python 3.12 ou une version plus récente, et Node.js 24 (24.22.1 ou une version plus récente) ou 26.12.1 ou une version plus récente, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas root.

## Installation

Sous Linux ou macOS (macOS est en bêta) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Sous Windows (bêta), l’app s’exécute dans WSL2. Dans PowerShell, exécutez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Cette commande configure WSL2 avec Ubuntu et tous les éléments nécessaires à l’app, puis exécute `./install.sh`.

Vous êtes déjà connecté à Claude Code sur cet ordinateur avec un forfait Claude payant ? L’installateur vous demande si votre Machine peut utiliser cette connexion, pour vous éviter de vous connecter à un modèle une deuxième fois.

L’installateur repère vos comptes, les connecte un à un et affiche un aperçu de la semaine dernière avant d’activer quoi que ce soit.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, appuyez sur **Gmail** (ou **Outlook**), puis sur **Associer cette Machine** pour l’associer à votre compte. Si vous n’avez pas de compte, **Utiliser votre propre app** se trouve juste en dessous.
- Appuyez ensuite sur **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). La messagerie et l’agenda sont connectés ensemble.
- Pour les autres sources : **Connexions**, puis le type de source. Pour utiliser votre propre client Google ou votre propre app Entra : `assistant connect` dans un terminal.
- Sur l’ordinateur où votre Machine s’exécute, `assistant open` ouvre votre tableau de bord sans Tailscale. Après une première installation, le tableau de bord s’ouvre automatiquement à la fin. Le navigateur reste connecté pendant 30 jours après votre dernière utilisation. `assistant open --sign-out` vous déconnecte. Cette fonction n’a pas encore été testée sur Mac ni sur Windows.
- Vérifiez que tout fonctionne avec `assistant doctor`. La commande affiche une solution pour chaque problème.
- L’installateur installe la dernière version signée. The Machine se met ensuite à jour chaque nuit, uniquement avec des versions signées et lorsqu’aucun processus n’est en cours. Sous Linux et Windows, c’est un minuteur système qui s’en charge. Sur Mac, c’est une tâche en arrière-plan. Si le Mac était en veille toute la nuit, la mise à jour se fait à son réveil. Si une mise à jour échoue ou si votre Machine n’a pas été à jour depuis une semaine, une tâche vous en informe. Pour effectuer la mise à jour manuellement, définissez `"auto_update": false` dans config.json et exécutez de nouveau `./install.sh`.
- Associez votre Machine à votre compte. L’app mobile l’ouvre après votre connexion. L’installateur vous le propose à la fin ; pour le faire plus tard, exécutez `assistant pair`. Pour annuler, exécutez `assistant unpair`.

Le guide complet se trouve dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
