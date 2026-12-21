---
title: Contacter le support
area: troubleshooting
summary: Signalez un bug depuis votre tableau de bord, écrivez-nous ou laissez notre équipe accéder à votre Machine pendant une journée.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 8cb27bcdaf480788
---
## Nous écrire

Écrivez à support@themachine.computer. Une personne vous répond.

## Signaler un bug

Ouvrez **Aide**, puis **Signaler un bug**. Un message d’erreur propose aussi le bouton **Signaler un bug**.

1. Décrivez le problème.
2. Ajoutez une capture d’écran si ça peut aider : **Faire une capture d’écran** du tableau de bord ou **Joindre une image**.
3. Laissez **Joindre un rapport pour le support** activé si possible. Le rapport inclut les versions, les vérifications et les erreurs récentes, mais pas vos messages, clés ni adresses. Il permet aussi à notre équipe de consulter les journaux et les paramètres de votre Machine pendant 24 heures. Consultez [Accès au support](get-support.md#support-access). Si l’option n’est pas cochée, seuls votre texte et votre capture d’écran sont envoyés.
4. Appuyez sur **Envoyer**. Le formulaire se ferme aussitôt et le rapport pour le support est envoyé automatiquement.

Nous prenons le relais. Une Machine auto-hébergée peut envoyer un rapport lorsqu’elle est connectée à Network. Sinon, écrivez-nous.

Vous pouvez aussi simplement dire à votre Machine dans le chat que quelque chose ne va pas. Elle ouvre **Signaler un bug** pour vous, avec vos mots et un bref résumé déjà renseignés. Rien n’est envoyé avant que vous appuyiez sur **Envoyer**.

Quand nous corrigeons un bug que vous avez signalé et que votre Machine applique le correctif, nous vous prévenons une seule fois : un bref message sur votre tableau de bord et un court e-mail. Une Machine auto-hébergée en est informée lorsqu’elle est connectée à Network. Dans ce cas, l’e-mail arrive dès la publication de la version qui contient le correctif. Il vous indique comment mettre à jour tout de suite et si votre Machine se mettra à jour automatiquement cette nuit. Le message sur le tableau de bord apparaît une fois le correctif appliqué.

Le message vous demande si le problème est bien résolu. Appuyez sur **Ça marche**, ou sur **Toujours pas correct** pour préciser ce qui ne va toujours pas. Vous pouvez joindre une image si ça aide. Votre réponse nous est envoyée sous forme d’un nouveau rapport, lié au premier. **×** ferme le message sans réponse.

Vous êtes hors ligne ou avez envoyé plusieurs rapports d’affilée ? Votre rapport n’est pas perdu. Votre Machine le conserve et l’envoie automatiquement plus tard. En attendant, il apparaît sous **En attente d’envoi**.

## Accès au support

Notre équipe peut consulter votre Machine, mais seulement si vous l’y autorisez. Quand vous signalez un bug avec **Joindre un rapport pour le support** activé, l’accès est activé lorsque vous appuyez sur **Envoyer**. Sur votre ordinateur, votre Machine doit être [associée à votre compte](friends.md).

- Lecture seule : journaux, paramètres, versions, état de synchronisation de chaque connexion et erreurs récentes, expurgés comme dans le rapport pour le support. Jamais vos messages, clés, mots de passe ni l’identité de vos contacts.
- L’accès s’active uniquement après confirmation de votre compte et se désactive aussitôt sur votre Machine. Il prend fin automatiquement après 24 heures. Tant qu’il est activé, vous pouvez le voir dans **Paramètres**, **Sécurité**. **Désactiver** y met fin immédiatement.
- Chaque consultation est répertoriée dans **Paramètres**, **Activité**, avec son heure. Consultez [Activité](activity.md).

## Depuis votre ordinateur

Exécutez `assistant support-bundle`. Un fichier est créé avec les versions, les vérifications de `assistant doctor`, les journaux récents et vos paramètres, sans clés, jetons, mots de passe ni adresses. Parcourez-le, puis envoyez-le à la personne qui vous aide.

Pour signaler un bug dans l’application open source, ouvrez un ticket sur [GitHub](https://github.com/Salesflare/TheMachine/issues), en utilisant uniquement des données fictives.
