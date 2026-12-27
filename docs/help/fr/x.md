---
title: X
area: connections
summary: Vos mentions, réponses et messages privés sur X, lus dans le navigateur de votre Machine. Les messages ne sont envoyés qu’après votre approbation.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: bdd4089feebbc102
---
## Ce que la connexion lit

Vos mentions, réponses et messages privés sur X, dans le navigateur de votre Machine, connecté à votre compte. Elle ne marque rien comme lu et ne peut pas lire les messages chiffrés de X Chat.

Un message provenant des [Notifications Android](android.md) peut avancer la prochaine vérification pendant vos heures d’éveil. S’il correspond à une conversation dans la [Boîte de réception](inbox.md), un aperçu s’affiche jusqu’à l’arrivée du message complet.

## Ce que la connexion peut envoyer

Un message privé lorsque vous appuyez sur **Envoyer** dans la [Boîte de réception](inbox.md), ou une réponse ou un message privé que vous approuvez pour une tâche. Votre Machine utilise le compte associé à la conversation et attend si elle est encore en train de changer de compte pour une autre requête X.

X transfère les comptes vers une nouvelle application Web. Si votre compte est concerné, les réponses ne peuvent pas encore être envoyées par votre Machine. Une réponse que vous approuvez est donc bloquée avant sa publication, et un message vous l’indique. Les messages privés continuent d’être envoyés.

Cette connexion ne passe pas par l’API officielle de X. La lecture et l’envoi occasionnel d’une réponse que vous avez approuvée risquent très peu de poser problème. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Les réactions s’affichent sur le message privé auquel elles sont associées. Utilisez X pour réagir à un message privé. Cette connexion ne peut pas envoyer de réactions.

## Connecter la connexion

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup, puis accédez à **Autres sources**.
2. Ouvrez X, saisissez votre identifiant sans le @, connectez-vous à X dans le navigateur de votre Machine lorsque vous y êtes invité, puis appuyez sur **Connecter**.

Sur votre propre ordinateur :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez X.
2. Choisissez **Travail** avec le nom de votre entreprise, ou **Perso**, saisissez votre identifiant sans le @, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à X**, puis connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois connecté.

Vous pouvez aussi exécuter `assistant connect x` dans un terminal.

Si X déconnecte votre Machine, consultez l’article [Votre Machine a été déconnectée d’un site](signed-out.md).

## Retirer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez X, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de X sur votre page de configuration.

## Déconnecter la session sur X

Dans X, ouvrez **Paramètres**, puis Sécurité et accès au compte, Applications et sessions, Sessions, et déconnectez la session du navigateur de votre Machine.
