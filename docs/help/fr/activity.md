---
title: Activité
area: settings
summary: Une liste de tout ce que The Machine a fait pour vous, du plus récent au plus ancien : messages, documents, réponses de Fleet, apprentissages, connexions et plus encore.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 5800e9964ab89419
---
## Ce qu’elle affiche

Ouvrez **Paramètres**, puis **Activité**. Chaque ligne indique une action de The Machine, de la plus récente à la plus ancienne, jour par jour :

- ce qu’elle a fait et le résultat : envoyé, refusé, échoué ou annulé ; pour un message [envoyé plus tard](send-later.md), indique aussi quand l’envoi a été programmé, modifié ou annulé
- quand, le compte ou l’application utilisé, et [ce qui l’a autorisée](activity.md#what-allowed-it)
- un lien vers la tâche correspondante, le cas échéant
- pour une IA que vous avez connectée, comme ChatGPT ou Claude : son nom suivi de **(IA connectée)**, pour la distinguer de The Machine

La liste comprend les messages et les réponses, les modifications de documents et d’agenda, les actions sur le Web, les correctifs qu’elle a fusionnés, les agents de programmation, les questions et réponses de Fleet, les apprentissages transmis à l’équipe The Machine, les compétences, les imports dans Graph, les faits que vous avez demandé à votre chat d’oublier (avec **Annuler**), les connexions ajoutées ou supprimées et chaque consultation effectuée par notre équipe dans [Accès au support](get-support.md#support-access), y compris celles qui ont été refusées.

## Ce qui l’a autorisée

Pour chaque message, modification de document ou d’agenda, action sur le Web et correctif fusionné, l’activité indique ce qui a permis l’action au moment où elle a eu lieu :

- **Approuvé dans la tâche** ou **Approuvé dans Telegram** : vous avez touché **Envoyer**, **Confirmer** ou **Fusionner**
- **Approuvé à la voix** : vous avez répondu oui dans Talk
- Pour une [IA connectée](ai-connections.md#send-when-i-say-so), l’activité indique le nom de l’IA qui a demandé l’envoi et cite les mots qu’elle a signalés. Vous pouvez annuler l’envoi ici avant qu’il ne commence. Les mots signalés ne figurent pas dans l’exportation de vos connaissances.
- **Approuvé avec Siri** : vous avez répondu oui à la confirmation de Siri dans l’app iPhone
- **« Faire » touché** : vous avez touché **Faire** sur la tâche
- **Demandé dans le chat** : vous l’avez demandé par écrit, et le début de votre message apparaît entre guillemets. La citation s’affiche uniquement tant que ces mots figurent encore dans votre propre message.
- **Relance qu’elle a envoyée d’elle-même**, **Petit correctif, fusionné automatiquement**, **Nouveau document privé, créé d’elle-même** ou **Préparé à l’avance, d’elle-même** : une de vos préférences ou une règle propre à The Machine
- **Aucune approbation enregistrée** : aucune approbation n’a été enregistrée. L’action apparaît aussi dans nos [rapports d’erreur](error-reports.md), pour que nous puissions trouver l’étape qui l’a manquée.

Les actions sur le Web répertorient aussi l’exécution d’une tâche qui a cliqué ou saisi du texte sur une page, ainsi que ce qui l’a autorisée. Une tâche qui se poursuit après une mise en attente conserve l’autorisation accordée avant la mise en attente.

Les anciennes lignes, datant d’avant l’enregistrement de ces informations, gardent leurs anciens libellés, comme **Après votre accord**.

## Filtrer la liste

Choisissez un type dans la liste en haut, comme **Messages** ou **Fleet**. **Refusé ou bloqué** affiche uniquement les actions qui n’ont pas eu lieu, et leur raison. **Afficher plus** charge les lignes plus anciennes.

## Autres emplacements

Le chat d’une tâche raconte toujours ce qui s’est passé ; l’activité y renvoie. Dans Fleet, **Activité** affiche les mêmes lignes pour vos Fleet et vos apprentissages, avec **Retirer** pour un apprentissage. Dans **Paramètres**, **Sécurité**, **Voir chaque consultation dans Activité** affiche les consultations effectuées par notre équipe.

L’activité indique uniquement ce qui s’est passé. Elle ne change jamais ce que The Machine peut faire.
