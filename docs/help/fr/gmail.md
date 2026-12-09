---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 49def3a68bd6bd92
---
## Ce que Gmail lit

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux, reçus et envoyés. Les nouveaux e-mails arrivent sur votre Machine en environ une minute. Les e-mails que vous envoyez comptent aussi, pour que votre Machine apprenne votre façon d’écrire et les promesses que vous faites.

Les e-mails des catégories Promotions, newsletters, Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, pour plusieurs e-mails à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun e-mail n’est ignoré sans avoir été vu.

Une réaction avec un emoji dans Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part entière. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Ce qu’il peut envoyer

Un e-mail associé à une tâche, et uniquement après votre approbation. **Faire** prépare un brouillon ; **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier, et rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Si vous utilisez votre propre app sur votre propre ordinateur, la connexion est en lecture seule jusqu’à ce que vous ajoutiez vous-même l’autorisation d’envoi.

Dans la fenêtre de vérification, **De** est un petit sélecteur qui s’affiche si Gmail permet à cette boîte de messagerie d’envoyer des e-mails sous l’un de vos alias (celui marqué **Les miens** dans les Paramètres, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu sous cet alias est envoyée depuis cet alias ; un nouvel e-mail est envoyé depuis l’adresse de votre boîte de messagerie. Juste avant l’envoi, Gmail est interrogé à nouveau : si l’adresse n’est pas confirmée, rien n’est envoyé.

Une réponse est ajoutée au fil de discussion de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes de messagerie que celle qui a reçu l’e-mail, la tâche vous le signale avant l’envoi. La réponse est tout de même ajoutée à leur fil de discussion.

Après l’envoi d’une réponse, le fil de discussion quitte votre boîte de réception et passe sous le libellé « En attente » pendant quelques jours (3, sauf indication contraire dans la tâche), puis revient, ou plus tôt si quelqu’un répond. Il ne reste jamais absent au-delà de la date limite de la tâche : il revient le jour ouvré précédent. Si la tâche est due aujourd’hui, le fil reste dans votre boîte de réception. La fenêtre de vérification vous le signale avant l’envoi. C’est votre boîte de réception : une réponse qui se contente de promettre de faire le travail laisse la tâche ouverte.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Sous **E-mail et Agenda**, appuyez sur **Connecter Google** et connectez-vous. L’écran de Google indique Salesflare, l’entreprise qui crée The Machine.
3. Gmail et Google Calendar sont connectés ensemble.

Si vous vous êtes inscrit avec Google et avez autorisé Gmail et Agenda sur cet écran, les deux services se connectent automatiquement. Un e-mail est envoyé uniquement lorsque vous appuyez sur Envoyer.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois la connexion terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Calendar sont connectés ensemble.

Si l’ordinateur n’est pas associé, ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Calendar associé à la même adresse est également connecté.

Un administrateur Google Workspace devra peut-être d’abord autoriser l’app dans la console d’administration.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda sont alors déconnectés pour cette adresse, et votre Machine oublie la connexion. Vos autres Machines conservent la leur. Dans le tableau de bord, **Déconnecter ↗** sous Connexions vous mène à cette page. **Reconnecter** vous permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis Gmail, **Détails**, et enfin **Déconnecter**. Gmail cesse alors de lire vos e-mails. Les e-mails déjà importés restent là. Si aucun autre service n’utilise cette connexion Google, votre Machine l’oublie. Vos autres Machines conservent la leur.

## Supprimer l’app de votre compte Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions à des applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou hébergé) ou votre propre app.
