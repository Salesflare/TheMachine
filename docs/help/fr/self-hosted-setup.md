---
title: Lancer The Machine sur votre ordinateur
area: getting-started
summary: Installez l’app open source sur Linux, macOS ou Windows. C’est gratuit, avec votre propre modèle et vos propres données.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
Lancez The Machine gratuitement sur votre ordinateur. Le code est ouvert (AGPL) et vos données restent chez vous. L’installation se fait dans un terminal. Pas besoin de terminal pour connecter vos comptes.

## Configuration requise

- Une IA : votre forfait ChatGPT ou Claude, ou une clé API.
- Python 3.12 ou version ultérieure, et Node.js 24 (24.16 ou version ultérieure) ou 26.1 ou version ultérieure, mais pas la version 25.
- Tailscale, pour accéder à votre tableau de bord depuis votre téléphone.
- Un compte utilisateur standard, pas root.

## Installation

Sous Linux ou macOS (macOS est en version bêta) :

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

Sous Windows (version bêta), l’app fonctionne dans WSL2. Dans PowerShell, lancez `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Cette commande configure WSL2 avec Ubuntu et tous les éléments nécessaires à l’app, puis lance `./install.sh`.

Vous êtes déjà connecté à Claude Code sur cet ordinateur avec un forfait Claude payant ? L’installateur vous demande si votre Machine peut l’utiliser. Vous n’avez donc pas besoin de vous reconnecter à un modèle. Sinon, choisissez votre IA dans le tableau de bord : consultez [Choisir votre IA](choose-your-ai.md).

Vous utilisez déjà OpenClaw sur cet ordinateur ? Votre Machine fonctionne alors avec OpenClaw et reprend son modèle et vos informations de connexion.

L’installateur détecte vos comptes, les connecte un par un et affiche un aperçu de la semaine passée avant d’activer quoi que ce soit.

## Après l’installation

- Connectez votre messagerie : en haut de **Tâches**, sélectionnez **Gmail** (ou **Outlook**), puis **Associer cette Machine** pour l’associer à votre compte. Si vous n’avez pas de compte, sélectionnez **Utiliser votre propre app**, juste en dessous.
- Sélectionnez ensuite **Se connecter avec Google** (ou **Se connecter avec Microsoft** pour Outlook). La messagerie et l’agenda sont connectés ensemble.
- Si vous avez ignoré l’aperçu, votre Machine commence sa première analyse dès que votre IA réussit un court test et que le premier e-mail est arrivé. **Tâches** affiche sa progression, puis le contenu qu’elle a lu.
- Pour les autres sources : sélectionnez **Connexions**, puis le type de source. Pour utiliser votre propre client Google ou votre propre app Entra : `assistant connect` dans un terminal.
- Sur l’ordinateur où tourne votre Machine, `assistant open` ouvre votre tableau de bord sans Tailscale. Après une première installation, le tableau de bord s’ouvre à la fin de l’installation. Ce navigateur reste connecté pendant 30 jours après votre dernière utilisation. `assistant open --sign-out` vous déconnecte. Cette méthode n’a pas encore été testée sur Mac ni sur Windows.
- Vérifiez que tout fonctionne avec `assistant doctor`. La commande affiche une solution pour chaque problème.
- L’installation récupère la version signée la plus récente et se met à jour chaque nuit avec des versions signées uniquement, quand rien ne tourne. Sous Linux et Windows, les mises à jour utilisent un minuteur système ; sur Mac, une tâche en arrière-plan. Si un Mac est resté en veille toute la nuit, il se met à jour à son réveil. En cas d’échec d’une mise à jour, ou si votre Machine n’a pas été à jour depuis une semaine, une tâche vous en informe. Pour effectuer les mises à jour manuellement, définissez `"auto_update": false` dans config.json, puis relancez `./install.sh`.
- Associez-la à votre compte : l’app mobile l’ouvre après votre connexion. L’installateur vous propose de le faire à la fin ; pour le faire plus tard, lancez `assistant pair`. Pour annuler, lancez `assistant unpair`.

Le guide complet se trouve dans le dépôt : [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
