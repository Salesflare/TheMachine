---
title: Contacter le support
area: troubleshooting
summary: Signalez un bug depuis votre tableau de bord, écrivez-nous ou autorisez notre équipe à examiner votre Machine pendant une journée.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 06b58e830789e37b
---
## Nous écrire

Écrivez à support@themachine.computer. Une personne vous répond.

## Signaler un bug

Ouvrez **Aide**, puis **Signaler un bug**. Un message d’erreur comporte aussi un bouton **Signaler un bug**.

1. Décrivez le problème.
2. Ajoutez une capture d’écran si cela peut aider : **Faire une capture d’écran** du tableau de bord, ou **Joindre une image**.
3. Laissez **Joindre un rapport pour le support** activé si vous le pouvez. Le rapport inclut les versions, les vérifications et les erreurs récentes, mais pas les messages, les clés ni les adresses. Il permet aussi à notre équipe de consulter les journaux et les paramètres de votre Machine pendant 24 heures. Consultez [Accès au support](get-support.md#support-access). Si l’option n’est pas cochée, seuls votre texte et votre capture d’écran sont envoyés.
4. Appuyez sur **Envoyer**. Le formulaire se ferme aussitôt et le rapport pour le support est envoyé automatiquement.

Nous prenons ensuite le relais. Une Machine auto-hébergée peut envoyer un rapport lorsqu’elle est sur le Network. Sinon, le formulaire vous l’indique et **Rédiger un e-mail** ouvre un e-mail pour nous contenant votre texte.

Vous pouvez aussi simplement dire à votre Machine dans le chat que quelque chose ne va pas. Elle ouvre alors **Signaler un bug** pour vous, avec vos mots et un bref résumé déjà renseignés. Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**.

Lorsque nous corrigeons un bug que vous avez signalé et que votre Machine applique le correctif, nous vous en informons une seule fois : une courte notification sur votre tableau de bord et un bref e-mail. Une Machine auto-hébergée en prend connaissance lorsqu’elle est sur le Network. Dans ce cas, l’e-mail arrive dès la sortie de la version contenant le correctif. Il indique comment faire la mise à jour immédiatement et si votre Machine se mettra à jour automatiquement cette nuit. La notification du tableau de bord apparaît une fois le correctif appliqué.

La notification vous demande si tout fonctionne maintenant. Appuyez sur **Ça marche**, ou sur **Toujours pas correct** pour nous dire ce qui ne va toujours pas. Vous pouvez joindre une image si cela peut aider. Votre réponse nous est envoyée sous la forme d’un nouveau signalement, associé au premier. **×** ferme la notification sans réponse.

Vous êtes hors ligne ou vous avez envoyé plusieurs signalements à la suite ? Votre signalement n’est pas perdu. Votre Machine le conserve et l’envoie automatiquement plus tard. En attendant, il apparaît sous **En attente d’envoi**.

## Accès au support

Notre équipe peut examiner votre Machine, mais seulement si vous l’y autorisez. Lorsque vous signalez un bug avec **Joindre un rapport pour le support** activé, l’accès est activé dès que vous appuyez sur **Envoyer**. Sur votre propre ordinateur, votre Machine doit être [associée à votre compte](friends.md).

- Accès en lecture seule : journaux, paramètres, versions, synchronisation de chaque connexion et erreurs récentes, expurgés comme dans le rapport pour le support. Jamais vos messages, clés, mots de passe ni l’identité de vos contacts.
- L’accès est activé uniquement après confirmation de votre compte et désactivé immédiatement sur votre Machine. Il prend fin automatiquement après 24 heures. Tant qu’il est actif, il apparaît dans **Paramètres**, sous **Sécurité** : appuyez sur **Désactiver** pour y mettre fin immédiatement.
- Chaque consultation est répertoriée dans **Paramètres**, sous **Activité**, avec sa date et son heure. Consultez [Activité](activity.md).

## Depuis votre propre ordinateur

Exécutez `assistant support-bundle`. Un fichier est créé avec les versions, les vérifications de `assistant doctor`, les journaux récents et vos paramètres, sans clés, jetons, mots de passe ni adresses. Consultez-le, puis envoyez-le à la personne qui vous aide.

Pour signaler un bug dans l’application open source, ouvrez un ticket sur [GitHub](https://github.com/Salesflare/TheMachine/issues), avec uniquement des données fictives.
