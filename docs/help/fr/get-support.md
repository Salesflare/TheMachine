---
title: Contacter le support
area: troubleshooting
summary: Signalez un bug depuis votre tableau de bord, écrivez-nous ou autorisez notre équipe à examiner votre Machine pendant une journée.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: 7b7407ccd97daf31
---
## Nous écrire

Écrivez à support@themachine.computer. Une personne vous répond.

Sur une Machine hébergée, le pied de page du tableau de bord contient « Un problème ? », qui ouvre le formulaire **Signaler un problème** de votre compte.

## Signaler un bug

Ouvrez **Aide**, puis **Signaler un bug**. Un message d’erreur comporte aussi un bouton **Signaler un bug**.

1. Expliquez ce qui s’est passé.
2. Ajoutez une capture d’écran si cela peut aider : **Faire une capture d’écran** du tableau de bord ou **Joindre une image**.
3. Laissez **Joindre un rapport pour le support** activé si vous le pouvez. Le rapport ajoute les versions, les vérifications et les erreurs récentes, sans inclure vos messages, clés ni adresses. Il permet aussi à notre équipe de consulter les journaux et les paramètres de votre Machine pendant 24 heures. Consultez [Accès au support](get-support.md#support-access). Si vous décochez cette option, seuls votre texte et votre capture d’écran sont envoyés.
4. Appuyez sur **Envoyer**. Le formulaire se ferme aussitôt et le rapport pour le support est envoyé automatiquement.

Nous nous en occupons. Une Machine auto-hébergée peut en envoyer un lorsqu’elle est connectée au Network. Sinon, écrivez-nous.

Vous pouvez aussi simplement dire à votre Machine dans le chat qu’il y a un problème. Elle ouvre alors **Signaler un bug** pour vous, avec vos mots et un bref résumé déjà remplis. Rien n’est envoyé avant que vous appuyiez sur **Envoyer**.

Lorsque nous corrigeons un bug que vous avez signalé et que votre Machine applique la correction, nous vous en informons une seule fois : une courte ligne sur votre tableau de bord et un bref e-mail. Une Machine auto-hébergée en est informée lorsqu’elle est connectée au Network.

La ligne vous demande si le problème est vraiment résolu. Appuyez sur **Ça marche** ou sur **Toujours pas correct** pour indiquer ce qui ne va toujours pas, avec une image si cela peut aider. Cela nous est envoyé comme un nouveau signalement, lié au premier. **×** ferme la ligne sans envoyer de réponse.

Si vous êtes hors ligne ou si vous envoyez plusieurs signalements à la suite, le vôtre n’est pas perdu. Votre Machine le conserve et l’envoie automatiquement plus tard. En attendant, il apparaît sous **En attente d’envoi**.

## Accès au support

Notre équipe peut examiner votre Machine, mais seulement si vous l’y autorisez. Lorsque vous signalez un bug avec **Joindre un rapport pour le support** activé, l’accès est accordé quand vous appuyez sur **Envoyer**. Sur votre propre ordinateur, votre Machine doit être [associée à votre compte](friends.md).

- Accès en lecture seule : journaux, paramètres, versions, état de synchronisation de chaque connexion et erreurs récentes, avec les mêmes données masquées que dans le rapport pour le support. Jamais vos messages, clés, mots de passe ni l’identité de vos contacts.
- L’accès est activé uniquement après confirmation de votre compte et désactivé aussitôt sur votre Machine. Il prend fin automatiquement au bout de 24 heures. Tant qu’il est actif, vous le voyez dans **Paramètres**, **Sécurité** : **Désactiver** y met fin immédiatement.
- Chaque consultation est répertoriée dans **Paramètres**, **Activité**, avec sa date et son heure. Consultez [Activité](activity.md).

## Depuis votre propre ordinateur

Exécutez `assistant support-bundle`. Un fichier est créé avec les versions, les vérifications de `assistant doctor`, les journaux récents et vos paramètres, sans clés, jetons, mots de passe ni adresses. Consultez-le, puis envoyez-le à la personne qui vous aide.

Pour signaler un bug dans l’application open source, ouvrez un ticket sur [GitHub](https://github.com/Salesflare/TheMachine/issues) en utilisant uniquement des données fictives.
