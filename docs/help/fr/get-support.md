---
title: Contacter le support
area: troubleshooting
summary: Signalez un bug depuis votre tableau de bord, écrivez-nous ou laissez notre équipe consulter votre Machine pendant une journée.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 3ecee5046f94d791
---
## Nous écrire

Écrivez à support@themachine.computer. Une personne vous répond.

## Signaler un bug

Ouvrez **Aide**, puis **Signaler un bug**. Un message d’erreur comporte aussi un bouton **Signaler un bug**.

1. Décrivez le problème.
2. Ajoutez une capture d’écran si cela peut aider : **Faire une capture d’écran** du tableau de bord ou **Joindre une image**.
3. Laissez **Joindre un rapport pour le support** activé si possible. Le rapport inclut les versions, les vérifications et les erreurs récentes, sans les messages, les clés ni les adresses. Il permet à notre équipe de consulter les journaux et les paramètres de votre Machine pendant 24 heures. Consultez [Accès au support](get-support.md#support-access). Si vous décochez cette option, seuls votre texte et votre capture d’écran sont envoyés.
4. Appuyez sur **Envoyer**. Le formulaire se ferme immédiatement et le rapport pour le support est envoyé automatiquement ensuite.

Nous prenons le relais. Une Machine auto-hébergée peut envoyer un rapport lorsqu’elle est sur le Network. Sinon, écrivez-nous.

Vous pouvez aussi simplement dire à votre Machine dans le chat que quelque chose ne va pas. Elle ouvre **Signaler un bug** pour vous, avec vos mots et un bref résumé déjà renseignés. Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**.

Une fois le bug que vous avez signalé corrigé et la correction appliquée par votre Machine, nous vous prévenons une seule fois : une courte notification sur votre tableau de bord et un bref e-mail. Une Machine auto-hébergée en est informée lorsqu’elle est sur le Network. L’e-mail arrive dès la publication de la version contenant la correction. Il indique comment mettre à jour votre Machine immédiatement et si elle se mettra à jour automatiquement ce soir. La notification sur le tableau de bord apparaît une fois la correction appliquée.

La notification vous demande si le problème est bien résolu. Appuyez sur **Ça marche**, ou sur **Toujours pas correct** pour décrire ce qui ne va toujours pas. Vous pouvez ajouter une image si cela peut aider. Votre réponse nous est envoyée sous la forme d’un nouveau signalement, lié au premier. **×** ferme la notification sans réponse.

Vous êtes hors ligne ou avez envoyé plusieurs signalements à la suite ? Votre rapport n’est pas perdu. Votre Machine le conserve et l’envoie automatiquement plus tard. En attendant, il apparaît sous **En attente d’envoi**.

## Accès au support

Notre équipe peut consulter votre Machine, mais uniquement si vous l’y autorisez. Si vous signalez un bug avec **Joindre un rapport pour le support** activé, l’accès s’active lorsque vous appuyez sur **Envoyer**. Sur votre propre ordinateur, votre Machine doit être [associée à votre compte](friends.md).

- Accès en lecture seule : journaux, paramètres, versions, état de synchronisation de chaque connexion et erreurs récentes, expurgés comme le rapport pour le support. Jamais vos messages, clés, mots de passe ni l’identité de vos contacts.
- L’accès s’active uniquement après confirmation de votre compte et se désactive immédiatement sur votre Machine. Il prend fin automatiquement après 24 heures. Tant qu’il est actif, vous pouvez le voir dans **Paramètres**, **Sécurité**. Appuyez sur **Désactiver** pour y mettre fin immédiatement.
- Chaque consultation est répertoriée dans **Paramètres**, **Activité**, avec sa date et son heure. Consultez [Activité](activity.md).

## Depuis votre propre ordinateur

Exécutez `assistant support-bundle`. Cette commande enregistre un fichier contenant les versions, les vérifications de `assistant doctor`, les journaux récents et vos paramètres, sans clés, jetons, mots de passe ni adresses. Consultez le fichier, puis envoyez-le à la personne qui vous aide.

Pour signaler un bug dans l’application open source, ouvrez un ticket sur [GitHub](https://github.com/Salesflare/TheMachine/issues) et utilisez uniquement des données fictives.
