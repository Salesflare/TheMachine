---
title: Transférer à Claude Code ou Codex
area: cards
summary: Envoyez une tâche de code à Claude Code ou Codex. Le résultat revient dans la tâche.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 578238fcc780c161
---
## Transférer une tâche

1. Dans la tâche, ouvrez **…**, puis **Transférer…**, et choisissez **Codex** ou **Claude Code**. Seuls les outils que vous avez configurés apparaissent.
2. Vérifiez le résumé et les éléments transmis, ajoutez une note si vous le souhaitez, puis cliquez sur **Transférer**. **Voir le travail complet** affiche le brief complet.

La tâche indique qu’elle est en cours, puis affiche le résultat avec **Ce qu’il a fait** et **Voir les modifications**. **Demander des modifications** lui indique quoi changer. **Transférer…** dans **…** permet de recommencer. **Masquer** masque le résultat. Une tâche bloquée que vous transférez affiche **En cours…** au lieu de **Bloqué** pendant l’exécution du travail.

Un travail n’envoie jamais rien à votre place. S’il vous laisse une étape de publication ou de déploiement, **Faire** dans la tâche exécute cette étape. Une réponse qu’il a rédigée reste un brouillon que vous envoyez vous-même.

## Dans l’application Codex

- **Ouvrir dans Codex** ouvre le fil de discussion du travail dans l’application Codex, une fois le travail terminé.
- **Demander des modifications** poursuit la même conversation dans Codex, et la tâche la suit.
- Si l’agent réécrit un brouillon, il peut aussi mettre à jour une description qui ne correspond plus. Vous relisez et envoyez toujours le brouillon vous-même.
- Un travail s’arrête après 30 minutes sans avancée, ou au bout de 6 heures au total. Un redémarrage ne l’interrompt pas.

## Configuration

Dans **Paramètres**, sous **Modèle**, dans **Codex et Claude Code** :

- **Codex** : emplacement d’exécution. Sur votre Machine ou votre ordinateur, aucune autre configuration n’est nécessaire ici. **Modifier** ouvre votre page de configuration.
- **Codex cloud** : son ID d’environnement, fourni par Codex, et éventuellement une **Branche** à utiliser comme point de départ.
- **Claude Code** : le lien d’une session Claude Code.

Claude renvoie le résultat par le connecteur The Machine. Ajoutez-le une fois sur claude.ai, dans Settings, Connectors, Add custom connector, à l’aide de l’adresse affichée sous la session.

## Où Codex s’exécute

Sur une Machine hébergée, choisissez l’option sur votre page de configuration, sous **Ajouter d’autres éléments à tout moment**, **Codex** :

- **Sur votre Machine** (l’option par défaut) : cliquez sur **Connecter Codex** et saisissez le code affiché sur le site d’OpenAI. Codex utilise le même forfait ChatGPT que votre modèle, et les travaux s’exécutent sur votre Machine. Aucun terminal n’est nécessaire. Si vous êtes connecté au même compte ChatGPT, votre Machine peut aussi voir et utiliser les renouvellements de votre limite d’utilisation.
- **Autres options**, **Sur mon ordinateur** : le travail s’exécute sur votre ordinateur, avec le compte Codex qui y est connecté. Les données sont transférées de manière chiffrée et ne sont accessibles que depuis cet ordinateur. Installez The Machine sur cet ordinateur, associez-le depuis la page de votre compte, exécutez `codex login` et laissez The Machine en marche. Le résultat revient dans la tâche. Quand l’ordinateur est éteint, les travaux sont mis en attente.
- **Autres options**, **Codex cloud** : le travail s’exécute dans le cloud d’OpenAI. Cliquez sur **Connecter Codex**. Codex utilise le même forfait ChatGPT que votre modèle, et OpenAI vous demande un code supplémentaire pour Codex. Saisissez ensuite l’environnement Codex cloud dans les paramètres.

Vous pouvez aussi vous connecter depuis votre tableau de bord : **Connexions**, **Code**, **Codex**, **Obtenir un code**. Une Machine auto-hébergée effectue elle-même cette même connexion.

Sur une Machine hébergée, **Codex et Claude Code** apparaît dans les paramètres une fois GitHub ou Codex connecté. Pour les développeurs : le [guide des agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
