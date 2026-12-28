---
title: Activité
area: settings
summary: Une seule liste de tout ce que The Machine a fait pour vous, du plus récent au plus ancien : messages, documents, réponses de Fleet, apprentissages, connexions et plus encore.
covers: settings:activity
code: machine/runs/activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 9047874a3edebf75
---
## Ce qu’elle affiche

Ouvrez **Paramètres**, puis **Activité**. Chaque ligne correspond à une action de The Machine, classée par jour, de la plus récente à la plus ancienne :

- ce qu’elle a fait et comment cela s’est terminé : envoyé, refusé, échoué ou annulé ; pour un message [programmé pour plus tard](send-later.md), la date de programmation, de modification ou d’annulation est aussi indiquée
- quand cela s’est passé, le compte ou l’application utilisé et [ce qui l’a autorisée](activity.md#what-allowed-it)
- un lien vers la tâche correspondante, le cas échéant
- pour une IA que vous avez connectée, comme ChatGPT ou Claude : son nom suivi de **(IA connectée)**, pour la distinguer de The Machine

La liste comprend les messages et les réponses, les modifications de documents et d’agenda, les actions sur le Web, les correctifs qu’elle a fusionnés, les agents de programmation, les questions et réponses de Fleet, les apprentissages envoyés à l’équipe The Machine, les compétences, les imports dans le Graph, les informations que vous avez demandé à votre chat d’oublier (avec **Annuler**), les connexions ajoutées ou supprimées, ainsi que chaque consultation par notre équipe dans [Accès du support](get-support.md#support-access), y compris celles qui ont été refusées.

## Ce qui l’a autorisée

Pour chaque message, modification de document ou d’agenda, action sur le Web et correctif fusionné, la liste indique ce qui l’a autorisé au moment où cela s’est passé :

- **Approuvé dans la tâche** ou **Approuvé dans Telegram** : vous avez appuyé sur **Envoyer**, **Confirmer** ou **Fusionner**
- **Approuvé à la voix** : vous avez répondu oui dans Parler
- Pour une [IA connectée](ai-connections.md#send-when-i-say-so), Activité indique l’IA qui a demandé l’envoi et cite les mots qu’elle a signalés. Vous pouvez annuler l’envoi ici tant qu’il n’a pas commencé. Les mots signalés ne figurent pas dans l’exportation des connaissances.
- **Approuvé avec Siri** : vous avez confirmé la demande de Siri dans l’app iPhone
- **« Faire » touché** : vous avez appuyé sur **Faire** dans la tâche
- **Demandé dans le chat** : vous l’avez demandé par écrit ; le début de votre message est cité. La citation n’est affichée que tant que ces mots figurent encore dans votre message.
- **Relance qu’elle a envoyée d’elle-même**, **Petit correctif, fusionné automatiquement**, **Nouveau document privé, créé d’elle-même** ou **Préparé à l’avance, d’elle-même** : cela vient d’un de vos paramètres ou d’une règle de The Machine
- **Aucune approbation enregistrée** : aucune approbation n’a été enregistrée. L’action apparaît aussi dans nos [rapports d’erreur](error-reports.md), pour que nous puissions trouver ce qui a échappé au suivi.

Les actions sur le Web comprennent aussi les exécutions d’une tâche qui a cliqué ou saisi du texte sur une page, avec l’autorisation correspondante. Les actions qui se poursuivent après une mise en attente conservent l’autorisation accordée avant celle-ci.

Les anciennes lignes, antérieures à l’enregistrement de ces informations, conservent leur ancienne formulation, comme **Après votre accord**.

## Filtrer la liste

Choisissez un type dans la liste en haut, comme **Messages** ou **Fleet**. **Refusé ou bloqué** n’affiche que les actions qui n’ont pas abouti, avec leur motif. **Afficher plus** charge des lignes plus anciennes.

## Autres endroits

Le chat d’une tâche raconte aussi ce qui s’est passé ; Activité y renvoie. Dans Fleet, **Activité** affiche les mêmes lignes pour vos Fleets et vos apprentissages, avec **Retirer** pour un apprentissage. Dans **Paramètres**, **Sécurité**, l’option **Voir chaque consultation dans Activité** ouvre la liste des consultations par notre équipe.

Activité indique seulement ce qui s’est passé. Elle ne change jamais ce que The Machine peut faire.
