---
title: Promesses
area: cards
summary: Ce que vous avez dit que vous feriez et ce que les autres vous ont promis. Suivi automatiquement.
covers: promises
code: dashboard.html, assistant.py, machine/todos/refunds.py
order: 6
translated: 3985ea228eb4bb4d
---
Suivez ce que vous avez promis et ce que les autres vous ont promis. Votre Machine repère automatiquement les promesses dans vos messages.

## Où les trouver

Dans **Promesses**, sur la page Tâches :

- Ce que vous avez dit que vous feriez, et pour qui : **Votre promesse**.
- Ce que les autres ont dit qu’ils feraient : **Vous a été promis**.

Chaque promesse a un menu **⋯** :

- **Faire** pour les vôtres : elle devient immédiatement une tâche, que votre Machine prépare. **Relancer** pour les leurs : votre Machine rédige un court message de relance là où la promesse a été faite, sans vous faire quitter la liste. Une courte note indique que le message est en préparation, avec **Ouvrir la tâche**, et la promesse affiche « tâche créée ». Rien n’est envoyé avant que vous ne l’envoyiez. Si la promesse est déjà une tâche, celle-ci s’ouvre.
- **Marquer comme fait** : la promesse a été tenue.
- **N’aura pas lieu** : la promesse ne sera pas tenue. Votre Machine cesse alors de la suivre, sans créer de tâche.

Une promesse ouverte devient aussi automatiquement une tâche à l’approche de sa date (la veille au matin pour les vôtres, pour vous laisser une journée pour agir ; le lendemain matin pour celles des autres, si elles sont toujours ouvertes), et apparaît à la date correspondante dans l’[Agenda](calendar.md). Si elle est déjà devenue une tâche, un lien mène à celle-ci. **Marquer comme fait** ou **N’aura pas lieu** clôt aussi cette tâche. Quand votre Machine la voit terminée, les deux sont clôturées, avec une note qui vous l’indique.

Une réponse qui promet seulement d’effectuer le travail, comme « Je vous enverrai les fichiers d’ici mardi », ne termine pas la tâche. Celle-ci reste ouverte à cette date, et la promesse y est liée. L’écran de vérification avant l’envoi vous l’indique. Si vous modifiez d’abord le message, l’ancienne promesse et sa date sont supprimées au moment de l’envoi. Votre Machine vérifie ensuite le texte envoyé et rétablit les promesses et dates qu’il contient encore.

Vous avez promis quelque chose en échange, comme un mois gratuit après l’envoi de leurs commentaires ? Il n’y a qu’une tâche : elle attend que l’autre partie agisse et indique que votre action suivra. Dès que l’autre partie a agi, c’est à vous de jouer.

La promesse a déjà été tenue, par exemple dans une réponse que vous avez envoyée ou lors d’une réunion ? Elle est clôturée automatiquement, sans créer de tâche.

Quand une personne répond à une promesse qu’elle a faite, celle-ci reste ouverte jusqu’à ce que sa réponse montre qu’elle a été tenue. Un « Bien sûr » ou une réponse qui n’en réalise qu’une partie ne suffit pas. Si une relance était en attente d’envoi, elle est annulée et la tâche reste ouverte avec la mention « Elle a répondu ». Une réponse automatique d’absence ne change rien.

La personne donne une nouvelle date ultérieure, comme « plutôt la semaine prochaine » ? La même promesse est déplacée, ainsi que sa tâche, sans en créer une deuxième. Sa page affiche la nouvelle date et le message le plus récent.

Une promesse sans date reçoit un jour de **relance** : trois jours après que vous l’avez faite, ou une semaine après que l’autre personne l’a faite. Si elle est toujours ouverte à cette date, elle devient une tâche.

Les promesses venant de Slack affichent le nom de la personne.

Une promesse reçue par e-mail d’une personne à qui vous n’avez jamais écrit est également suivie, avec la mention **expéditeur non vérifié** : elle repose uniquement sur sa parole. Sa tâche commence par « Non vérifié : vous ne lui avez jamais écrit auparavant. »

## Remboursements

Quand un magasin, une compagnie aérienne, un propriétaire ou un assureur vous promet un remboursement, par exemple pour une commande annulée ou une réclamation acceptée, votre Machine conserve le montant, le nom du payeur et la date à laquelle le remboursement doit arriver. La promesse apparaît dans **Vous a été promis**. Elle n’est suivie que si le message précise ces trois éléments.

Si le remboursement arrive d’abord, par exemple avec un e-mail indiquant que le « remboursement a été traité », une notification d’un service de paiement ou une notification de votre application bancaire sur votre téléphone, la promesse est clôturée automatiquement, sans créer de tâche.

Toujours pas reçu à cette date ? Une tâche discrète apparaît : « Relancer le remboursement de 42 € auprès de… », avec un court e-mail qui mentionne le numéro de commande ou de dossier. Rien n’est envoyé avant que vous ne l’envoyiez. Si le remboursement concerne une réservation pour l’un de vos [voyages](calendar.md#your-next-trip-above-your-to-dos), le message peut mentionner le voyage. Si l’argent arrive finalement, la tâche se clôture automatiquement. Vous pouvez la rétablir pendant une journée avec **Annuler**.

Le [Récap hebdo](weekly-recap.md) compte les promesses tenues et encore ouvertes. Sur votre propre ordinateur, `assistant promises` les affiche dans un terminal.
