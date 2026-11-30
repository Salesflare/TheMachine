---
title: Activité
area: settings
summary: Une liste unique de tout ce que The Machine a fait pour vous, de la plus récente à la plus ancienne : messages, documents, réponses de Fleet, apprentissages, connexions et plus encore.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: a1d2f4138bada157
---
## Ce qui s’affiche

Ouvrez **Paramètres**, puis **Activité**. Chaque ligne correspond à une action de The Machine, classée par jour, de la plus récente à la plus ancienne :

- ce qu’elle a fait et comment cela s’est terminé : envoyé, refusé, échoué ou annulé ; pour un message qui [part plus tard](send-later.md), la date de programmation, de modification ou d’annulation s’affiche aussi
- quand elle l’a fait, ainsi que le compte ou l’application utilisés et [ce qui l’a permis](activity.md#what-allowed-it)
- un lien vers la tâche correspondante, s’il y en a une
- pour une IA que vous avez connectée, comme ChatGPT ou Claude : son nom suivi de **(IA connectée)**, pour la distinguer de The Machine

La liste comprend les messages et les réponses, les modifications de documents et d’agenda, les actions sur le Web, les correctifs fusionnés, les agents de programmation, les questions et réponses de Fleet, les apprentissages envoyés à l’équipe The Machine, les compétences, les importations dans Graph, les informations que vous avez demandé à votre chat d’oublier (avec **Annuler**), les connexions ajoutées ou supprimées, ainsi que chaque consultation effectuée par notre équipe dans [Accès au support](get-support.md#support-access), y compris celles qui ont été refusées.

## Ce qui l’a permis

Chaque message, modification de document ou d’agenda, action sur le Web et correctif fusionné indique ce qui l’a autorisé, au moment où cela s’est passé :

- **Approuvé dans la tâche** ou **Approuvé dans Telegram** : vous avez touché Envoyer, Confirmer ou Fusionner
- **Approuvé à la voix** : vous avez répondu oui dans Talk
- **Approuvé avec Siri** : vous avez confirmé directement auprès de Siri dans l’app iPhone
- **« Faire » touché** : vous avez touché Faire dans la tâche
- **Demandé dans le chat** : vous l’avez demandé par écrit. Le début de votre message apparaît entre guillemets. La citation reste visible uniquement tant que ces mots figurent dans votre message.
- **Relance qu’elle a envoyée d’elle-même**, **Petit correctif, fusionné automatiquement**, **Nouveau document privé, créé d’elle-même** ou **Préparé à l’avance, d’elle-même** : une de vos préférences ou l’une des règles propres à The Machine
- **Aucune approbation enregistrée** : aucune approbation n’a été enregistrée. L’action est également ajoutée à nos [rapports d’erreur](error-reports.md), pour nous aider à trouver l’étape qui a échappé à l’enregistrement.

Les actions sur le Web comprennent aussi les exécutions d’une tâche qui ont cliqué ou saisi du texte sur une page, ainsi que ce qui les a autorisées. Les actions qui se poursuivent après une mise en attente conservent l’autorisation qu’elles avaient avant la mise en attente.

Les anciennes lignes, qui datent d’avant l’enregistrement de ces informations, conservent leur ancien libellé, comme **Après votre accord**.

## Filtrer la liste

Choisissez un type dans la liste en haut, comme **Messages** ou **Fleet**. **Refusé ou bloqué** affiche uniquement les actions qui n’ont pas abouti, et la raison. **Afficher plus** charge des lignes plus anciennes.

## Autres emplacements

Le chat d’une tâche raconte toujours son propre historique ; Activité y renvoie. Dans Fleet, **Activité** affiche les mêmes lignes pour vos Fleets et vos apprentissages, avec l’option **Retirer** pour un apprentissage. Dans **Sécurité**, sous **Paramètres**, **Voir chaque consultation dans Activité** ouvre la liste des consultations effectuées par notre équipe.

Activité indique uniquement ce qui s’est passé. Elle ne change jamais ce que The Machine est autorisée à faire.
