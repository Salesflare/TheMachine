---
title: Transférer une tâche à Claude Code ou Codex
area: cards
summary: Transférez une tâche de programmation à Claude Code ou Codex. Le résultat revient dans la tâche.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 5f67204b01ea6dce
---
## Transférer une tâche

1. Dans la tâche, ouvrez **…**, puis **Transférer…**, et choisissez **Codex** ou **Claude Code**. Seuls les outils que vous avez configurés s’affichent.
2. Vérifiez le résumé et ce à quoi l’outil aura accès, ajoutez une note si vous le souhaitez, puis appuyez sur **Transférer**. **Voir le travail complet** affiche toutes les instructions.

La tâche indique qu’elle est en cours, puis affiche le résultat avec **Ce qu’il a fait** et **Voir les modifications**. **Demander des modifications** lui indique ce qu’il faut changer. **Transférer…** dans **…** permet de recommencer. **Masquer** masque le résultat. Une tâche bloquée que vous transférez affiche **En cours…** au lieu de **Bloqué** pendant l’exécution du travail.

Le travail n’envoie jamais rien à votre place. Si une étape de publication ou de déploiement vous est laissée, appuyez sur **Faire** dans la tâche pour l’exécuter. Une réponse rédigée reste un brouillon que vous envoyez vous-même.

## Dans l’app Codex

- **Ouvrir dans Codex** ouvre le fil de discussion du travail dans l’app Codex, une fois le travail terminé.
- **Demander des modifications** continue dans la même conversation Codex, et la tâche suit cette conversation.
- Le travail s’arrête après 30 minutes sans progression, ou après 6 heures au total. Un redémarrage ne l’arrête pas.

## Configurer

Dans **Paramètres**, **Modèle**, sous **Codex et Claude Code** :

- **Codex** : l’endroit où il s’exécute. Sur votre Machine ou votre ordinateur, rien d’autre n’est nécessaire ici. **Modifier** ouvre votre page de configuration.
- **Codex cloud** : son ID d’environnement, fourni par Codex, et éventuellement une **Branche** à utiliser comme point de départ.
- **Claude Code** : le lien d’une session Claude Code.

Claude renvoie son résultat via le connecteur The Machine. Ajoutez-le une seule fois sur claude.ai, dans Settings, Connectors, Add custom connector, avec l’adresse affichée sous la session.

## Où Codex s’exécute

Sur une Machine hébergée, choisissez l’option sur votre page de configuration, sous **Ajouter à tout moment**, **Codex** :

- **Sur votre Machine** (l’option par défaut) : appuyez sur **Connecter Codex** et saisissez le code affiché sur le site d’OpenAI. Codex utilise la même formule ChatGPT que votre modèle, et les tâches s’exécutent sur votre Machine. Aucun terminal n’est nécessaire. Si vous êtes connecté au même compte ChatGPT, votre Machine peut aussi voir les réinitialisations de votre limite d’utilisation et en tenir compte.
- **Autres méthodes**, **Sur mon ordinateur** : la tâche s’exécute sur votre ordinateur, où vous devez être connecté à Codex. La transmission est chiffrée et ne concerne que cet ordinateur. Installez The Machine sur cet ordinateur, associez-le sur votre page Compte, exécutez `codex login` et laissez The Machine en marche. Le résultat revient dans la tâche. Quand l’ordinateur est éteint, les tâches attendent.
- **Autres méthodes**, **Codex cloud** : la tâche s’exécute dans le cloud d’OpenAI. Appuyez sur **Connecter Codex**. Codex utilise la même formule ChatGPT que votre modèle, et OpenAI vous demande un autre code, pour Codex. Saisissez ensuite l’environnement Codex cloud dans Paramètres.

Vous pouvez aussi vous connecter depuis votre tableau de bord : **Connexions**, **Code**, **Codex**, **Obtenir un code**. Une Machine auto-hébergée effectue cette même connexion elle-même.

Sur une Machine hébergée, **Codex et Claude Code** s’affiche dans Paramètres une fois GitHub ou Codex connecté. Pour les développeurs : le [guide des agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
