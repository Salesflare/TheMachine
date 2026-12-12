---
title: X
area: connections
summary: Vos mentions, réponses et messages privés sur X, consultés dans le navigateur de votre Machine. Rien n’est envoyé sans votre accord.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: fb0c25064edfc2fe
---
## Contenu consulté

Vos mentions, réponses et messages privés sur X, dans le navigateur de votre Machine, connecté à votre compte. Elle ne marque rien comme lu et ne peut pas lire les messages chiffrés de X Chat.

## Contenu envoyé

Un message privé lorsque vous appuyez sur **Envoyer** dans [Boîte de réception](inbox.md), ou une réponse ou un message privé que vous approuvez sur une tâche. Votre Machine utilise le compte associé à la conversation et attend la fin d’un changement de compte en cours avant d’envoyer une autre requête à X.

X migre les comptes vers une nouvelle application web. Si votre compte y a accès, les réponses ne peuvent pas encore être envoyées par votre Machine. Une réponse que vous approuvez est donc bloquée avant sa publication, et un message vous l’indique. Les messages privés sont toujours envoyés.

Cette connexion ne passe pas par l’API officielle de X. La lecture et l’envoi occasionnel d’une réponse que vous avez approuvée ne devraient pas poser de problème. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Utilisez X pour réagir à un message privé. Cette connexion ne peut pas envoyer de réactions.

## Connecter X

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis accédez à **Autres sources**.
2. Ouvrez X, saisissez votre identifiant sans le @, puis connectez-vous à X dans le navigateur de votre Machine lorsque vous y êtes invité. Appuyez ensuite sur **Connecter**.

Sur votre propre ordinateur :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez X.
2. Choisissez **Travail** avec son entreprise, ou **Perso**, saisissez votre identifiant sans le @, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à X** et connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois que vous êtes connecté.

Vous pouvez aussi exécuter `assistant connect x` dans un terminal.

Si X déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, choisissez X, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà récupérées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de X sur votre page de configuration.

## Déconnecter votre session sur X

Sur X, ouvrez Paramètres, Sécurité et accès au compte, Applications et sessions, puis Sessions. Déconnectez la session du navigateur de votre Machine.
