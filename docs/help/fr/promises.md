---
title: Promesses
area: cards
summary: Ce que vous avez dit que vous feriez et ce que les autres vous ont promis. Tout est suivi automatiquement.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 71fbee94b04d6244
---
Suivez ce que vous avez promis et ce que les autres vous ont promis. Votre Machine repère automatiquement les promesses dans vos messages.

## Où les trouver

Sous **Promesses**, sur la page Tâches :

- Ce que vous avez dit que vous feriez, et pour qui : **Votre promesse**.
- Ce que les autres ont dit qu’ils feraient : **Vous a été promis**.

Chaque promesse a un menu **⋯** :

- **Faire** pour les vôtres : elle devient une tâche immédiatement, et votre Machine la prépare. **Relancer** pour les leurs : votre Machine rédige un court message de relance à l’endroit où la promesse a été faite, tandis que vous restez dans la liste. Une courte note indique que le message est en préparation, avec **Ouvrir la tâche**, et la promesse affiche « une tâche maintenant ». Rien n’est envoyé avant que vous l’envoyiez. Si la promesse est déjà une tâche, cette option ouvre la tâche.
- **Marquer comme fait** : la promesse a été tenue.
- **N’aura pas lieu** : cela n’arrivera pas, votre Machine arrête donc de suivre la promesse, sans créer de tâche.

Une promesse ouverte devient aussi automatiquement une tâche autour de sa date (la vôtre la veille au matin, pour vous laisser une journée pour agir ; la leur le lendemain matin, si elle est toujours ouverte), et apparaît à la date correspondante dans l’[Agenda](calendar.md). Si elle est devenue une tâche, elle y renvoie, et **Marquer comme fait** ou **N’aura pas lieu** clôt aussi cette tâche. Quand votre Machine voit qu’elle est accomplie, les deux éléments sont clôturés et une note l’indique.

Une réponse qui promet seulement de faire le travail, comme « Je vous enverrai les fichiers d’ici mardi », ne termine pas la tâche. La tâche reste ouverte avec cette date, et la promesse y renvoie. L’écran de vérification avant envoi le précise. Si vous modifiez d’abord le texte, l’ancienne promesse et sa date disparaissent : la tâche reste ouverte jusqu’à ce que votre Machine voie que le travail est fait, et toute promesse incluse dans votre message envoyé y est associée.

Vous avez promis quelque chose en retour, comme un mois gratuit après l’envoi de leurs commentaires ? Cela ne crée qu’une tâche : elle attend qu’ils aient fait leur part et indique que la vôtre vient ensuite. Une fois leur part reçue, c’est à vous de jouer.

La promesse a déjà été tenue, par exemple avec une réponse que vous avez envoyée ou une réunion qui a permis de régler la question ? Elle est clôturée automatiquement, sans créer de tâche.

Quand quelqu’un répond au sujet d’une promesse qu’il a faite, elle reste ouverte jusqu’à ce que la réponse indique qu’elle a été tenue. Un « Bien sûr » ou une réponse qui ne porte que sur une partie ne suffit pas. Si une relance était en attente d’envoi, elle est annulée et la tâche reste ouverte avec la mention « Cette personne a répondu ». Une réponse automatique d’absence ne change rien.

La personne donne une nouvelle date, plus tard, par exemple « plutôt la semaine prochaine » ? La même promesse est déplacée, ainsi que sa tâche, sans en créer une deuxième. Sa page affiche la nouvelle date et le message le plus récent.

Une promesse sans date reçoit un jour de **relance** : trois jours après que vous l’avez faite, une semaine après que l’autre personne l’a faite. Si elle est toujours ouverte à ce moment-là, elle devient une tâche.

Les promesses venant de Slack affichent le nom de la personne.

Une promesse reçue par e-mail d’une personne à qui vous n’avez jamais écrit est aussi suivie, avec la mention **expéditeur non vérifié** : vous n’avez que sa parole. Sa tâche commence par « Non vérifié : vous ne lui avez jamais écrit. »

## Remboursements

Quand un magasin, une compagnie aérienne, un propriétaire ou un assureur vous promet un remboursement, par exemple pour une commande annulée ou une réclamation acceptée, votre Machine conserve le montant, l’identité du payeur et la date à laquelle le paiement doit arriver. Le remboursement apparaît sous **Vous a été promis**. Cela ne se produit que si le message indique clairement les trois éléments.

Si l’argent arrive d’abord, par exemple avec un e-mail indiquant que le remboursement a été traité, une notification d’un service de paiement ou une notification de votre application bancaire sur votre téléphone, la promesse est clôturée automatiquement, sans créer de tâche.

L’argent n’est pas arrivé à cette date ? Une tâche discrète apparaît : « Relancer pour le remboursement de 42 € auprès de … », avec un court e-mail à envoyer qui mentionne le numéro de commande ou de dossier. Rien n’est envoyé avant que vous l’envoyiez. Si l’argent arrive finalement, la tâche est clôturée automatiquement. **Annuler** la réactive pendant une journée.

Le [récap hebdo](weekly-recap.md) compte les promesses tenues et celles qui sont encore ouvertes. Sur votre propre ordinateur, `assistant promises` les affiche dans un terminal.
