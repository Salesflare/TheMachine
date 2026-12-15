---
title: Promesses
area: cards
summary: Ce que vous avez promis de faire et ce que les autres vous ont promis. Le suivi se fait automatiquement.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 48a2a0715e5edde3
---
Suivez ce que vous avez promis et ce que les autres vous ont promis. Votre Machine détecte automatiquement les promesses dans vos messages.

## Où les trouver

Sur la page Tâches, sous **Promesses** :

- Ce que vous avez dit que vous feriez, et pour qui : **Votre promesse**.
- Ce que les autres ont dit qu’ils feraient : **Vous a été promis**.

Chaque promesse a un menu **⋯** :

- **Faire** pour les vôtres : elles deviennent tout de suite des tâches, que votre Machine prépare. **Relancer** pour les leurs : votre Machine rédige un court message de relance là où la promesse a été faite, sans vous faire quitter la liste. Une courte note indique qu’il va bientôt partir, avec **Ouvrir la tâche**, et la promesse affiche « une tâche maintenant ». Rien n’est envoyé tant que vous ne l’envoyez pas. Si la promesse est déjà une tâche, celle-ci s’ouvre.
- **Marquer comme fait** : la promesse a été tenue.
- **N’aura pas lieu** : la promesse ne sera pas tenue, alors votre Machine cesse de la suivre et ne crée pas de tâche.

Une promesse ouverte devient aussi automatiquement une tâche à l’approche de sa date : la vôtre, le matin de la veille, pour vous laisser une journée pour la réaliser ; celle de l’autre personne, le matin du lendemain, si elle est toujours ouverte. Elle s’affiche aussi à la date prévue dans [Agenda](calendar.md). Si elle est déjà devenue une tâche, la promesse renvoie vers celle-ci, et **Marquer comme fait** ou **N’aura pas lieu** clôt aussi la tâche. Quand votre Machine voit que la promesse a été tenue, les deux sont clôturées et une ligne l’indique.

Une réponse qui ne fait que promettre de réaliser la tâche, comme « Je vous enverrai les fichiers d’ici mardi », ne termine pas la tâche. Celle-ci reste ouverte avec cette date et la promesse y renvoie. La vérification avant envoi vous le signale. Si vous modifiez le message avant de l’envoyer, l’ancienne promesse et sa date sont supprimées au moment de l’envoi. Votre Machine vérifie alors le texte envoyé et rétablit toute promesse et toute date qui y figurent encore.

Vous avez promis quelque chose en échange, comme un mois gratuit dès que l’autre personne envoie ses commentaires ? Cela ne crée qu’une tâche : elle attend que l’autre personne fasse sa part et précise que la vôtre vient ensuite. Une fois sa part réalisée, c’est à vous de jouer.

La promesse a déjà été tenue, par exemple dans une réponse que vous avez envoyée ou lors d’une réunion ? Elle est clôturée automatiquement, sans créer de tâche.

Quand une personne répond à une promesse qu’elle a faite, celle-ci reste ouverte jusqu’à ce que la réponse montre qu’elle a été tenue. Un simple « D’accord » ou une réponse qui n’en réalise qu’une partie ne suffit pas. Si une relance était sur le point de partir, elle est annulée et la tâche reste ouverte avec la mention « La personne a répondu à nouveau ». Une réponse d’absence ne change rien.

Une nouvelle date est donnée plus tard, comme « plutôt la semaine prochaine » ? La date de la même promesse est modifiée, ainsi que celle de sa tâche, sans en créer une deuxième. Sa page affiche la nouvelle date et le message le plus récent.

Une promesse sans date reçoit un jour de **relance** : trois jours après que vous l’avez faite, ou une semaine après que l’autre personne l’a faite. Si elle est toujours ouverte à cette date, elle devient une tâche.

Les promesses venant de Slack affichent le nom de la personne.

Une promesse reçue par e-mail d’une personne à qui vous n’avez jamais écrit est également suivie, avec la mention **expéditeur non vérifié** : seule sa parole l’atteste. Sa tâche commence par « Non vérifié : vous ne lui avez encore jamais écrit. »

## Remboursements

Quand un magasin, une compagnie aérienne, un propriétaire ou un assureur vous promet un remboursement, par exemple pour une commande annulée ou une demande d’indemnisation acceptée, votre Machine conserve le montant, l’identité du payeur et la date à laquelle le remboursement doit arriver. La promesse apparaît sous **Vous a été promis**. Votre Machine ne le fait que si le message précise ces trois éléments.

Si l’argent arrive avant la date prévue, par exemple si vous recevez un e-mail indiquant que le remboursement a été traité, une notification du service de paiement ou une notification de votre application bancaire sur votre téléphone, la promesse est clôturée automatiquement, sans créer de tâche.

L’argent n’est pas arrivé à la date prévue ? Une tâche discrète apparaît : « Relancer pour le remboursement de 42 € auprès de … », avec un court e-mail qui mentionne le numéro de commande ou de dossier. Rien n’est envoyé tant que vous ne l’envoyez pas. Si l’argent arrive finalement, la tâche est clôturée automatiquement. **Annuler** la fait réapparaître pendant une journée.

Le [Récap hebdo](weekly-recap.md) compte les promesses tenues et celles qui sont encore ouvertes. Sur votre ordinateur, `assistant promises` les répertorie dans un terminal.
