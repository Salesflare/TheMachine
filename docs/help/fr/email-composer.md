---
title: Rédiger un nouvel e-mail
area: cards
summary: Cliquez sur une adresse e-mail pour lui écrire depuis votre propre boîte de réception, dans la même fenêtre que le brouillon d’une tâche.
covers: email-composer
code: machine/app/mail.py, dashboard/todos-compose.js, dashboard/todos-kept.js, dashboard/todos-kept-box.js
order: 12
translated: 8d30ff6a85d59b87
---
## Ouvrir

Cliquez sur une adresse e-mail, sur la page d’une personne dans Graph ou dans un lien d’une tâche ou d’un chat. **Nouvel e-mail** s’ouvre avec cette adresse, un objet et un message vides. Sur téléphone, la fenêtre occupe tout l’écran.

Le champ **De** sélectionne d’abord la boîte de réception associée à cette personne : votre boîte professionnelle pour un contact professionnel, votre boîte personnelle pour la famille et les amis. Cliquez dessus pour choisir une autre de vos boîtes de réception ou un alias confirmé.

Dans un Fleet Travail, une ligne au-dessus du message peut indiquer qu’[un collègue vient de communiquer avec cette personne](team-graph.md#before-you-write-to-someone).

## Envoyer

Rédigez l’objet et le message, avec du texte en gras, des listes et des liens si vous le souhaitez. Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer maintenant**. Vous pouvez aussi appuyer sur **Envoyer plus tard** et choisir l’heure d’envoi : consultez [Envoyer plus tard](send-later.md).

L’e-mail est ensuite envoyé comme n’importe quel brouillon que vous approuvez : il apparaît comme envoyé dans sa propre tâche, sur la page de la personne et dans votre boîte de réception. Tant qu’il affiche **En attente d’envoi**, [annulez-le depuis sa tâche](card-chat.md). S’il ne peut pas être envoyé, la tâche le conserve, prêt à être envoyé depuis celle-ci.

## Si vous ne l’envoyez pas

Fermez la fenêtre avec Échap, × ou Retour pour conserver votre texte, l’objet, l’expéditeur et le destinataire. L’e-mail ne sera jamais envoyé automatiquement.

- Un nouvel e-mail reste au-dessus de vos tâches sous **E-mail non envoyé à**, avec les options **Continuer** et **Supprimer**.
- Un brouillon modifié affiche **Modifié, non envoyé** dans sa tâche, sur tous les canaux. Rouvrez-le pour retrouver votre texte. Un suivi que vous modifiez dans **Vérifier** fonctionne de la même façon.
- Après le rechargement de la page, ou si votre téléphone a fermé l’application, la fenêtre dans laquelle vous écriviez s’ouvre à nouveau.

**Supprimer** dans la fenêtre efface votre texte, et **Annuler** le restaure. Un message envoyé, programmé ou supprimé ne peut pas être restauré.

Si le brouillon a été modifié entre-temps, vous voyez le nouveau brouillon et **L’utiliser** affiche votre texte. Aucun des deux ne remplace l’autre avant l’envoi. C’est pareil si deux onglets contiennent des textes différents.

**Nouvelle tâche**, **Demander des modifications**, une réponse à votre Machine et une vérification pour une autre personne conservent aussi votre texte. **Annuler** l’efface.

Votre texte reste uniquement dans ce navigateur, chiffré, pendant 30 jours. Il est supprimé lorsque vous vous déconnectez ou qu’une autre personne se connecte. Il n’est pas visible sur vos autres appareils. Sans https, il est conservé tant que la page est ouverte.

## Votre propre application de messagerie

**Ouvrir dans votre messagerie** ouvre plutôt votre propre application de messagerie, avec le texte que vous avez rédigé jusque-là. Vous pouvez aussi cliquer sur l’adresse en maintenant Ctrl ou Cmd.

Seules les boîtes de réception pour lesquelles **Envoyer les e-mails après votre approbation** est activé peuvent envoyer des messages. Si aucune ne l’a activé, cliquer sur une adresse ouvre votre application de messagerie, comme avant.
