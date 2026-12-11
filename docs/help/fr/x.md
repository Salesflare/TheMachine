---
title: X
area: connections
summary: Vos mentions, réponses et messages privés sur X, consultés dans le navigateur de votre Machine. Elle n’envoie rien sans votre approbation.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: 312c9243079d65e0
---
## Ce que votre Machine lit

Vos mentions, réponses et messages privés sur X, dans le navigateur de votre Machine, avec votre session ouverte. Elle ne marque rien comme lu et ne peut pas lire les conversations chiffrées de X Chat.

## Ce qu’elle peut envoyer

Un message privé lorsque vous appuyez sur **Envoyer** dans [Boîte de réception](inbox.md), ou une réponse ou un message privé que vous approuvez sur une tâche. Votre Machine utilise le compte associé à la conversation et attend si elle est encore en train de changer de compte pour une autre requête X.

X transfère les comptes vers une nouvelle application web. Si votre compte y est déjà, les réponses ne peuvent pas encore être envoyées par votre Machine. Une réponse que vous approuvez est donc bloquée avant sa publication, et votre Machine vous en informe. Les messages privés sont toujours envoyés.

Cela ne passe pas par l’API officielle de X. La lecture et l’envoi occasionnel d’une réponse que vous avez approuvée ne devraient pas poser de problème. En revanche, les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Connecter X

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis allez dans **Plus de sources**.
2. Ouvrez X, saisissez votre identifiant sans le @, puis connectez-vous à X dans le navigateur de votre Machine lorsqu’on vous le demande. Appuyez ensuite sur **Connecter**.

Sur votre propre ordinateur :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez X.
2. Choisissez **Travail** avec le nom de votre entreprise, ou **Perso**, saisissez votre identifiant sans le @, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à X**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois votre session ouverte.

Vous pouvez aussi exécuter `assistant connect x` dans un terminal.

Si X déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez X, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les éléments déjà importés restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de X sur votre page de configuration.

## Déconnecter votre session sur X

Dans X, ouvrez Settings, Security and account access, Apps and sessions, puis Sessions, et déconnectez la session du navigateur de votre Machine.
