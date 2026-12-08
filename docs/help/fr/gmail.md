---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e7ded62932a048af
---
## Ce que Gmail lit

Tout votre courrier : les 7 derniers jours au moment de la connexion, puis tous les nouveaux messages reçus et envoyés. Les nouveaux messages arrivent sur votre Machine en environ une minute. Les messages que vous envoyez comptent aussi, ce qui lui permet d’apprendre votre façon d’écrire et les promesses que vous avez faites.

Les e-mails promotionnels, les newsletters et ceux des catégories Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, souvent plusieurs à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun message n’est ignoré sans avoir été vu.

## Ce que Gmail peut envoyer

Un e-mail associé à une tâche, et seulement après votre approbation. **Faire** prépare un brouillon ; **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des messages. Avec votre propre app sur votre propre ordinateur, la connexion reste en lecture seule jusqu’à ce que vous configuriez vous-même l’envoi.

Dans la fenêtre de vérification, **De** est un petit sélecteur lorsque Gmail autorise cette boîte mail à envoyer des messages en utilisant l’un de vos alias (celui marqué **Les miens** dans les Paramètres, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu sur cet alias part de celui-ci ; un nouvel e-mail part de l’adresse de votre boîte mail. Juste avant l’envoi, Gmail est interrogé à nouveau : si l’adresse n’est pas confirmée, rien n’est envoyé.

Une réponse est ajoutée au fil de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes mail que celle qui a reçu l’e-mail, la tâche vous le signale avant l’envoi. La réponse est quand même ajoutée à leur fil.

Après l’envoi d’une réponse, son fil quitte la boîte de réception et porte le libellé En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Il réapparaît ensuite, ou plus tôt si quelqu’un répond. Il ne reste jamais masqué au-delà de l’échéance de la tâche : il réapparaît le jour ouvré précédent. Si l’échéance est aujourd’hui, il reste dans votre boîte de réception. La fenêtre de vérification vous le signale avant l’envoi. C’est votre boîte mail : une réponse qui se contente de promettre de faire le travail laisse la tâche ouverte.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Sous **Mail et agenda**, appuyez sur **Connecter Google**, puis connectez-vous. Sur l’écran de Google, le nom Salesflare apparaît, l’entreprise qui édite The Machine.
3. Gmail et Google Calendar se connectent ensemble.

Vous vous êtes inscrit avec Google et avez autorisé Gmail et Calendar sur cet écran ? Ils se connectent automatiquement. Un e-mail n’est envoyé que lorsque vous appuyez sur Envoyer.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois la connexion terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois qu’il est [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Calendar se connectent ensemble.

Si votre ordinateur n’est pas associé à votre compte, ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Calendar associé à la même adresse est également connecté.

Un administrateur Google Workspace devra peut-être d’abord autoriser l’app dans la console d’administration.

## Supprimer Gmail

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Calendar sont alors déconnectés pour cette adresse, et votre Machine oublie les identifiants de connexion. Vos autres Machines les conservent. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous amène à cette page. **Reconnecter** à cet endroit vous permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, choisissez Gmail, puis **Détails** et **Déconnecter**. Gmail cesse alors de lire vos messages. Les messages déjà récupérés sont conservés. Si aucune autre app n’utilise cette connexion Google, votre Machine l’oublie. Vos autres Machines la conservent.

## Désinstaller l’app dans Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou version hébergée) ou votre propre app.
