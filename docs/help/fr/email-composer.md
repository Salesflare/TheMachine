---
title: Écrire un nouvel e-mail
area: cards
summary: Cliquez sur une adresse e-mail pour lui écrire depuis votre propre boîte mail, dans la même fenêtre que le brouillon d’une tâche.
covers: email-composer
code: machine/app/mail.py, dashboard/todos-compose.js, dashboard/todos-kept.js, dashboard/todos-kept-box.js
order: 12
translated: ad18284c1d85ef16
---
## Ouvrir la fenêtre

Cliquez sur une adresse e-mail, sur la page d’une personne dans Graph ou dans un lien d’une tâche ou d’un chat. La fenêtre **Nouvel e-mail** s’ouvre avec cette adresse, un objet et un message vides. Sur un téléphone, elle occupe tout l’écran.

Le champ **De** est d’abord associé à la boîte mail de cette personne : votre boîte professionnelle pour un contact professionnel, votre boîte personnelle pour vos proches. Cliquez dessus pour choisir une autre de vos boîtes mail ou un alias confirmé.

## Envoyer l’e-mail

Rédigez l’objet et le message, et ajoutez du texte en gras, des listes et des liens si vous le souhaitez. Rien n’est envoyé tant que vous n’avez pas cliqué sur **Envoyer maintenant**. Vous pouvez aussi cliquer sur **Envoyer plus tard** et choisir l’heure d’envoi : consultez [Envoyer plus tard](send-later.md).

L’e-mail est ensuite envoyé comme n’importe quel brouillon que vous approuvez : il apparaît comme envoyé dans sa propre tâche, sur la page de la personne et dans votre boîte mail. Tant qu’il affiche **En attente d’envoi**, [annulez-le depuis sa tâche](card-chat.md). S’il ne peut pas être envoyé, la tâche le conserve pour que vous puissiez l’envoyer depuis celle-ci.

## Si vous n’envoyez pas l’e-mail

Fermez la fenêtre avec Échap, × ou Retour : le texte saisi est conservé, avec l’objet, l’expéditeur et le destinataire. Il n’est jamais envoyé automatiquement.

- Un nouvel e-mail reste au-dessus de vos tâches sous l’intitulé **E-mail non envoyé à**, avec les options **Continuer** et **Supprimer**.
- Un brouillon modifié affiche **Modifié, non envoyé** dans sa tâche, sur tous les canaux. Rouvrez-le pour retrouver votre texte. Une réponse de suivi que vous modifiez dans **Vérifier** fonctionne de la même façon.
- Après un rechargement, ou si votre téléphone a fermé l’application, la fenêtre dans laquelle vous écriviez s’ouvre à nouveau.

Dans la fenêtre, **Supprimer** efface le texte saisi et **Annuler** le restaure. Un message envoyé, programmé ou supprimé ne peut pas être récupéré.

Si le brouillon a été modifié entre-temps, le nouveau brouillon s’affiche et **L’utiliser** vous montre le texte que vous avez saisi. Aucun des deux ne remplace l’autre tant que vous n’avez pas envoyé le message. C’est pareil si deux onglets contiennent des textes différents.

**Nouvelle tâche**, **Demander des modifications**, une réponse à votre Machine et une vérification pour quelqu’un d’autre conservent aussi le texte saisi. **Annuler** l’efface.

Le texte saisi reste uniquement dans ce navigateur, chiffré, pendant 30 jours. Il est supprimé lorsque vous vous déconnectez ou qu’une autre personne se connecte. Les autres appareils n’y ont pas accès. Sans https, il est conservé tant que la page reste ouverte.

## Votre propre application de messagerie

**Ouvrir dans votre messagerie** ouvre plutôt votre propre application de messagerie, avec le texte saisi jusque-là. Vous pouvez aussi cliquer sur l’adresse en maintenant Ctrl ou Cmd.

Seules les boîtes mail pour lesquelles l’option **Envoyer les e-mails après votre approbation** est activée peuvent envoyer des e-mails. Si vous n’en avez aucune, cliquer sur une adresse ouvre votre application de messagerie, comme avant.
