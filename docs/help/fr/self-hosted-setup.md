---
title: Lancer The Machine sur votre ordinateur
area: getting-started
summary: Installez l’app open source sur Linux, macOS ou Windows. C’est gratuit, avec votre propre modèle et vos propres données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
Lancez The Machine gratuitement sur votre ordinateur. Le projet est open source (AGPL) et vos données restent chez vous. L’installation nécessite un terminal, mais pas la connexion de vos comptes.

## Configuration requise

- OpenClaw 2026.11.10 ou version ultérieure, l’agent open source utilisé par The Machine. Le programme d’installation vous propose de l’installer.
- Python 3.12 ou version ultérieure, et Node.js 24 (24.22.1 ou version ultérieure) ou 26.12.1 ou version ultérieure, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas root.

## Installation

Sous Linux ou macOS (version bêta sur macOS) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Sous Windows (version bêta), l’application s’exécute dans WSL2. Dans PowerShell, exécutez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Cette commande configure WSL2 avec Ubuntu et tout ce dont l’application a besoin, puis exécute `./install.sh`.

Le programme d’installation détecte vos comptes, les connecte un par un et affiche un aperçu de la semaine dernière avant d’activer quoi que ce soit.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, appuyez sur **Gmail** (ou **Outlook**), puis sur **Associer cette Machine** pour l’associer à votre compte. Si vous n’avez pas de compte, **Utiliser votre propre app** se trouve juste en dessous.
- Appuyez ensuite sur **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). La messagerie et l’agenda sont connectés ensemble.
- Pour les autres sources, ouvrez **Connexions**, puis sélectionnez le type de source. Pour utiliser votre propre client Google ou votre propre app Entra, exécutez `assistant connect` dans un terminal.
- Vérifiez que tout fonctionne avec `assistant doctor`. Cette commande indique comment résoudre chaque problème.
- La dernière version signée est installée, et les mises à jour sont également fournies sous forme de versions signées.
- Associez-la à votre compte et l’app mobile l’ouvrira après votre connexion. Dissocier votre compte supprime ce lien.

Consultez le guide complet dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
