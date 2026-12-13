---
title: X
area: connections
summary: Vos mentions, réponses et messages privés sur X, lus dans le navigateur de votre Machine. Envoi uniquement après votre approbation.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: a92b40a9e9adfc4b
---
## Ce que la connexion lit

Vos mentions, réponses et messages privés sur X, dans le navigateur de votre Machine, avec votre session ouverte. Elle ne marque rien comme lu et ne peut pas lire les messages chiffrés de X Chat.

## Ce qu’elle peut envoyer

Un message privé lorsque vous appuyez sur **Envoyer** dans [Boîte de réception](inbox.md), ou une réponse ou un message privé que vous approuvez pour une tâche. Votre Machine utilise le compte associé à la conversation et attend si elle est encore en train de changer de compte pour une autre requête X.

X migre les comptes vers une nouvelle application web. Si c’est le cas pour votre compte, les réponses ne peuvent pas encore être envoyées par votre Machine. Une réponse que vous approuvez s’arrête donc avant publication et vous en informe. Les messages privés sont toujours envoyés.

Cette connexion ne passe pas par l’API officielle de X. La lecture et l’envoi occasionnel d’une réponse que vous avez approuvée ne devraient pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions apparaissent sur le message privé auquel elles s’appliquent. Utilisez X pour réagir à un message privé. Cette connexion ne peut pas envoyer de réactions.

## Connecter X

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis accédez à **Autres sources**.
2. Ouvrez X, saisissez votre identifiant sans le @, connectez-vous à X dans le navigateur de votre Machine lorsqu’elle vous le demande, puis appuyez sur **Connecter**.

Sur votre ordinateur :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez X.
2. Sélectionnez **Travail** avec l’entreprise correspondante, ou **Perso**, saisissez votre identifiant sans le @, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à X** et connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois la session ouverte.

Vous pouvez aussi exécuter `assistant connect x` dans un terminal.

Si X déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez X, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de X sur votre page de configuration.

## Déconnecter votre session sur X

Dans X, ouvrez Paramètres, Sécurité et accès au compte, Applications et sessions, puis Sessions. Déconnectez la session du navigateur de votre Machine.
