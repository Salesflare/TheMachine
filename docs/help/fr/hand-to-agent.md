---
title: Transférer à Claude Code ou Codex
area: cards
summary: Transférez une tâche de programmation à Claude Code ou Codex. Le résultat revient dans la tâche.
covers: hand-to-agent
code: agent_jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: bc2ecc7591ba9489
---
## Transférer une tâche

1. Dans la tâche, ouvrez **…**, puis **Transférer…**, et choisissez **Codex** ou **Claude Code**. Seuls les outils que vous avez configurés s’affichent.
2. Vérifiez le récapitulatif et les éléments auxquels l’outil aura accès, ajoutez une note si vous le souhaitez, puis cliquez sur **Transférer**. **Voir le travail complet** affiche le brief entier.

La tâche indique qu’elle est en cours, puis affiche le résultat avec **Ce qu’il a fait** et **Voir les modifications**. **Demander des modifications** lui indique les changements à apporter. **Transférer…** dans **…** permet de recommencer. **Masquer** masque le résultat. Une tâche bloquée que vous transférez affiche **En cours…** au lieu de **Bloqué** pendant l’exécution du travail.

Un travail n’envoie jamais rien à votre place. Lorsqu’il s’arrête à une étape de publication ou de déploiement qui nécessite votre intervention, cliquez sur **Faire** dans la tâche pour l’exécuter. Une réponse qu’il a rédigée reste un brouillon que vous envoyez vous-même.

## Dans l’application Codex

- **Ouvrir dans Codex** ouvre le fil de discussion du travail dans l’application Codex, une fois le travail terminé.
- **Demander des modifications** poursuit la même conversation Codex, et la tâche la suit.
- Si l’agent reformule un brouillon, il peut aussi mettre à jour une description qui ne correspond plus. Vous lisez et envoyez toujours le brouillon vous-même.
- Un travail s’arrête après 30 minutes sans progression, ou après 6 heures au total. Un redémarrage ne l’arrête pas.

## Configuration

Dans **Paramètres**, **Modèle**, sous **Codex et Claude Code** :

- **Codex** : choisissez où il s’exécute. Sur votre Machine ou votre ordinateur, aucune autre configuration n’est nécessaire ici. **Modifier** ouvre votre page de configuration.
- **Codex cloud** : indiquez son ID d’environnement, disponible dans Codex, et, si vous le souhaitez, une **Branche** de départ.
- **Claude Code** : indiquez le lien d’une session Claude Code.

Claude renvoie son résultat par le connecteur The Machine. Ajoutez-le une fois dans claude.ai, sous Paramètres, Connecteurs, Ajouter un connecteur personnalisé, à l’aide de l’adresse affichée sous la session.

## Où Codex s’exécute

Sur une Machine hébergée, choisissez l’option sur votre page de configuration, sous **Ajouter d’autres options à tout moment**, **Codex** :

- **Sur votre Machine** (par défaut) : cliquez sur **Connecter Codex** et saisissez le code affiché par OpenAI. Cette option utilise le même forfait ChatGPT que votre modèle, et les travaux s’exécutent sur votre Machine. Aucun terminal n’est nécessaire. Si vous êtes connecté au même compte ChatGPT, votre Machine peut aussi consulter et utiliser les réinitialisations de votre limite d’utilisation.
- **Autres options**, **Sur mon ordinateur** : le travail s’exécute sur votre ordinateur, où Codex est connecté. Le transfert est chiffré et réservé à cet ordinateur. Installez The Machine sur cet ordinateur, associez-le depuis la page de votre compte, exécutez `codex login` et laissez The Machine en cours d’exécution. Le résultat revient dans la tâche. Quand l’ordinateur est éteint, les travaux sont mis en attente.
- **Autres options**, **Codex cloud** : le travail s’exécute dans le cloud d’OpenAI. Cliquez sur **Connecter Codex**. Cette option utilise le même forfait ChatGPT que votre modèle, et OpenAI vous demande un autre code, pour Codex. Saisissez ensuite l’environnement Codex cloud dans les paramètres.

Vous pouvez aussi vous connecter depuis votre tableau de bord : **Connexions**, **Code**, **Codex**, puis **Copier le code et ouvrir OpenAI**. Une Machine auto-hébergée effectue elle-même cette connexion.

Sur une Machine hébergée, **Codex et Claude Code** apparaît dans les paramètres dès que GitHub ou Codex est connecté. Pour les développeurs : le [guide des agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
