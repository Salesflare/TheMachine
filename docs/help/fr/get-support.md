---
title: Contacter le support
area: troubleshooting
summary: Signalez un bug depuis votre tableau de bord, écrivez-nous ou autorisez notre équipe à examiner votre Machine pendant une journée.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
order: 9
translated: a044791932ae3291
---
## Nous écrire

Écrivez à support@themachine.computer. Une personne vous répond.

## Signaler un bug

Ouvrez **Aide**, puis **Signaler un bug**. Un message d’erreur propose aussi un bouton **Signaler un bug**.

1. Décrivez le problème.
2. Ajoutez une capture d’écran si cela peut aider : **Faire une capture d’écran** du tableau de bord, ou **Joindre une image**.
3. Laissez **Joindre un rapport pour le support** activé si possible. Le rapport inclut les versions, les vérifications et les erreurs récentes, mais pas vos messages, clés ni adresses. Il permet à notre équipe de consulter les journaux et les paramètres de votre Machine pendant 24 heures. Consultez [Accès du support](get-support.md#support-access). Si la case n’est pas cochée, seuls votre texte et votre capture d’écran sont envoyés.
4. Appuyez sur **Envoyer**. Le formulaire se ferme aussitôt et le rapport de support est envoyé automatiquement ensuite.

Nous nous occupons de la suite. Une Machine auto-hébergée peut envoyer un rapport lorsqu’elle est sur Network. Sinon, écrivez-nous.

Vous pouvez aussi simplement dire à votre Machine dans le chat que quelque chose ne va pas. Elle ouvre **Signaler un bug** pour vous et préremplit le formulaire avec vos mots et un bref résumé. Rien n’est envoyé avant que vous appuyiez sur **Envoyer**.

Une fois le bug que vous avez signalé corrigé et le correctif appliqué par votre Machine, nous vous prévenons une seule fois : une courte phrase sur votre tableau de bord et un bref e-mail. Une Machine auto-hébergée en est informée lorsqu’elle est sur Network. Dans ce cas, l’e-mail est envoyé dès la sortie de la version qui contient le correctif. Il vous indique comment la mettre à jour tout de suite et si votre Machine se mettra à jour automatiquement cette nuit. La notification sur le tableau de bord apparaît une fois le correctif appliqué.

La notification vous demande si tout fonctionne maintenant. Appuyez sur **Ça marche**, ou sur **Toujours pas correct** pour indiquer ce qui ne va toujours pas, avec une image si cela peut aider. Votre réponse nous est envoyée comme un nouveau signalement, lié au premier. Appuyez sur **×** pour fermer la notification sans répondre.

Votre Machine est hors ligne ou vous envoyez plusieurs signalements à la suite ? Votre signalement n’est pas perdu. Votre Machine le conserve et l’envoie automatiquement plus tard. D’ici là, il apparaît sous **En attente d’envoi**.

## Accès du support

Notre équipe peut examiner votre Machine, mais seulement si vous l’y autorisez. Lorsque vous signalez un bug avec **Joindre un rapport pour le support** activé, l’accès est activé quand vous appuyez sur **Envoyer**. Sur votre ordinateur, votre Machine doit être [associée à votre compte](friends.md).

- Lecture seule : journaux, paramètres, versions, synchronisation de chaque connexion et erreurs récentes, expurgés comme dans le rapport de support. Jamais vos messages, clés, mots de passe ni l’identité de vos contacts.
- L’accès est activé uniquement après confirmation de votre compte, et désactivé aussitôt sur votre Machine. Il prend fin automatiquement après 24 heures. Tant qu’il est actif, son état apparaît dans **Paramètres**, sous **Sécurité**. Appuyez sur **Désactiver** pour y mettre fin immédiatement.
- Chaque consultation apparaît dans **Paramètres**, sous **Activité**, avec son heure. Consultez [Activité](activity.md).

## Depuis votre ordinateur

Exécutez `assistant support-bundle`. Un fichier est enregistré avec les versions, les vérifications de `assistant doctor`, les journaux récents et vos paramètres, sans clés, jetons, mots de passe ni adresses. Parcourez-le, puis envoyez-le à la personne qui vous aide.

Pour signaler un bug dans l’application open source, ouvrez un ticket sur [GitHub](https://github.com/Salesflare/TheMachine/issues), avec uniquement des données fictives.
