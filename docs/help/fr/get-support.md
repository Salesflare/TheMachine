---
title: Contacter le support
area: troubleshooting
summary: Signalez un bug depuis votre tableau de bord, écrivez-nous ou autorisez notre équipe à examiner votre Machine pendant une journée.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: f1bd4eb2de1b8794
---
## Nous écrire

Écrivez à support@themachine.computer. Une personne vous répond.

Sur une Machine hébergée, le pied de page du tableau de bord contient « Un problème ? », qui ouvre le formulaire **Signaler un problème** de votre compte.

## Signaler un bug

Ouvrez **Aide**, puis **Signaler un bug**. Un message d’erreur contient aussi un bouton **Signaler un bug**.

1. Décrivez le problème.
2. Ajoutez une capture d’écran si cela peut aider : **Faire une capture d’écran** du tableau de bord ou **Joindre une image**.
3. Laissez l’option **Joindre un rapport pour le support** activée si possible. Elle ajoute les versions, les vérifications et les erreurs récentes, sans les messages, les clés ni les adresses, et permet à notre équipe de consulter les journaux et les paramètres de votre Machine pendant 24 heures. Consultez [Accès au support](get-support.md#support-access). Si l’option n’est pas cochée, seuls votre texte et votre capture d’écran nous sont envoyés.
4. Appuyez sur **Envoyer**. Le formulaire se ferme aussitôt et le rapport de support est envoyé automatiquement.

Nous nous chargeons de la suite. Une Machine auto-hébergée peut envoyer un rapport lorsqu’elle est connectée au Network. Sinon, écrivez-nous.

Vous pouvez aussi simplement dire à votre Machine dans le chat qu’il y a un problème. Elle ouvre alors **Signaler un bug** pour vous, avec vos mots et un bref résumé déjà renseignés. Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**.

Une fois le bug signalé corrigé et la correction appliquée par votre Machine, nous vous en informons une seule fois : une courte notification sur votre tableau de bord et un bref e-mail. Une Machine auto-hébergée est informée lorsqu’elle est connectée au Network. Dans ce cas, vous recevez l’e-mail dès la sortie de la version qui contient la correction. Il vous indique comment mettre à jour dès maintenant et si votre Machine se mettra à jour toute seule cette nuit. La notification sur le tableau de bord apparaît une fois la correction appliquée.

La notification vous demande si le problème est vraiment résolu. Appuyez sur **Ça marche**, ou sur **Toujours pas correct** pour nous dire ce qui ne va toujours pas, avec une image si cela peut aider. Votre réponse nous est envoyée comme un nouveau rapport, lié au premier. **×** ferme la notification sans réponse.

Votre Machine est hors ligne ou vous avez envoyé plusieurs rapports à la suite ? Votre rapport n’est pas perdu. Votre Machine le conserve et l’envoie automatiquement plus tard. En attendant, il apparaît dans **En attente d’envoi**.

## Accès au support

Notre équipe peut examiner votre Machine pour vous, mais seulement si vous l’autorisez. Lorsque vous signalez un bug avec l’option **Joindre un rapport pour le support** activée, l’accès s’active quand vous appuyez sur **Envoyer**. Sur votre propre ordinateur, votre Machine doit être [associée à votre compte](friends.md).

- Lecture seule : journaux, paramètres, versions, méthode de synchronisation de chaque connexion et erreurs récentes, expurgés comme dans le rapport de support. Jamais vos messages, clés, mots de passe ni l’identité de vos contacts.
- L’accès s’active uniquement après confirmation de votre compte et se désactive aussitôt sur votre Machine. Il prend fin automatiquement au bout de 24 heures. Pendant qu’il est actif, vous le voyez dans **Paramètres**, **Sécurité** : **Désactiver** y met fin immédiatement.
- Chaque consultation est répertoriée dans **Paramètres**, **Activité**, avec son heure. Consultez [Activité](activity.md).

## Depuis votre propre ordinateur

Exécutez `assistant support-bundle`. Un fichier est créé avec les versions, les vérifications de `assistant doctor`, les journaux récents et vos paramètres, sans clés, jetons, mots de passe ni adresses. Vérifiez son contenu, puis envoyez-le à la personne qui vous aide.

Pour signaler un bug dans l’application open source, ouvrez un ticket sur [GitHub](https://github.com/Salesflare/TheMachine/issues), en utilisant uniquement des données fictives.
