---
title: Transférer à Claude Code ou Codex
area: cards
summary: Envoyez une tâche de programmation à Claude Code ou Codex. Le résultat revient dans la tâche.
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 2eca25792460cc5d
---
## Transférer une tâche

1. Dans la tâche, ouvrez **…**, puis **Transférer…**, et choisissez **Codex** ou **Claude Code**. Seuls les outils que vous avez configurés s’affichent.
2. Vérifiez le résumé et ce qui sera transmis, ajoutez une note si vous le souhaitez, puis appuyez sur **Transférer**. **Voir le travail complet** affiche le brief complet.

La tâche affiche son état d’avancement, puis le résultat, avec **Ce qu’il a fait** et **Voir les modifications**. **Demander des modifications** lui indique ce qu’il faut changer. **Transférer…** dans **…** permet de recommencer. **Masquer** masque le résultat. Une tâche bloquée que vous transférez affiche **En cours…** au lieu de **Bloqué** pendant l’exécution du travail.

Un travail n’envoie jamais rien à votre place. Lorsqu’il vous laisse une étape de publication ou de déploiement à effectuer, **Faire** dans la tâche exécute cette étape. Une réponse rédigée reste un brouillon que vous envoyez vous-même.

## Dans l’app Codex

- **Ouvrir dans Codex** ouvre le fil de discussion du travail dans l’app Codex, une fois le travail terminé.
- **Demander des modifications** poursuit le travail dans cette même conversation Codex, et la tâche suit son évolution.
- Si l’agent réécrit un brouillon, il peut aussi mettre à jour une description qui ne correspond plus. Vous devez toujours lire et envoyer le brouillon vous-même.
- Un travail s’arrête après 30 minutes sans avancée, ou au bout de 6 heures au total. Un redémarrage ne l’arrête pas.

## Configuration

Dans **Paramètres**, **Modèle**, sous **Codex et Claude Code** :

- **Codex** : l’endroit où le travail s’exécute. Sur votre Machine ou votre ordinateur, aucune autre configuration n’est nécessaire ici. **Modifier** ouvre votre page de configuration.
- **Codex cloud** : son identifiant d’environnement, fourni par Codex, et éventuellement une **Branche** de départ.
- **Claude Code** : le lien vers une session Claude Code.

Claude renvoie son résultat par le connecteur The Machine. Ajoutez-le une seule fois dans claude.ai, dans Paramètres, Connecteurs, Ajouter un connecteur personnalisé, avec l’adresse affichée sous la session.

## Où Codex s’exécute

Sur une Machine hébergée, choisissez l’option sur votre page de configuration, sous **Ajouter à tout moment**, **Codex** :

- **Sur votre Machine** (par défaut) : appuyez sur **Connecter Codex** et saisissez le code affiché par OpenAI. Cette option utilise le même forfait ChatGPT que votre modèle, et les travaux s’exécutent sur votre Machine. Aucun terminal n’est nécessaire. Si vous êtes connecté au même compte ChatGPT, votre Machine peut aussi connaître la réinitialisation de vos limites d’utilisation et en profiter.
- **Autres méthodes**, **Sur mon ordinateur** : le travail s’exécute sur votre ordinateur, où Codex doit être connecté. La connexion est chiffrée et réservée à cet ordinateur. Installez The Machine sur cet ordinateur, associez-la depuis votre page Compte, exécutez `codex login` et laissez The Machine en marche. Le résultat revient dans la tâche. Si l’ordinateur est éteint, les travaux attendent.
- **Autres méthodes**, **Codex cloud** : le travail s’exécute dans le cloud d’OpenAI. Appuyez sur **Connecter Codex**. Cette option utilise le même forfait ChatGPT que votre modèle, et OpenAI vous demande un autre code, pour Codex. Saisissez ensuite l’environnement Codex cloud dans Paramètres.

Vous pouvez aussi vous connecter depuis votre tableau de bord : **Connexions**, **Code**, **Codex**, puis **Copier le code et ouvrir OpenAI**. Une Machine auto-hébergée effectue elle-même cette connexion.

Sur une Machine hébergée, **Codex et Claude Code** s’affiche dans Paramètres une fois GitHub ou Codex connecté. Pour les développeurs : le [guide des agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
