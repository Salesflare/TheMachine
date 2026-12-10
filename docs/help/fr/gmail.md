---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4ed5381c46e23c62
---
## Ce qu’elle lit

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux, reçus comme envoyés. Les nouveaux e-mails arrivent sur votre Machine en une minute environ. Les e-mails que vous envoyez comptent aussi : elle apprend ainsi votre façon d’écrire et les promesses que vous avez faites.

Les e-mails que vous recevez via un alias d’envoi affichent cet alias comme expéditeur. Quand Gmail indique qu’un e-mail envoyé depuis cet alias a été envoyé, il apparaît comme le vôtre.

Les e-mails de promotions, de newsletters, d’actualités et de forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, souvent plusieurs à la fois. Quand l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun e-mail n’est ignoré sans avoir été vu.

Une réaction emoji dans Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Ce qu’elle peut envoyer

Un e-mail lié à une tâche, et uniquement après votre approbation. **Faire** prépare un brouillon ; **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier, et rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Si vous utilisez votre propre app sur votre propre ordinateur, la connexion autorise uniquement la lecture, jusqu’à ce que vous configuriez vous-même l’envoi.

Dans la vérification, **De** affiche un petit sélecteur lorsque Gmail autorise cette boîte aux lettres à envoyer des e-mails sous l’un de vos alias (celui marqué **Les miens** dans les Paramètres, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu sous cet alias est envoyée depuis cet alias ; un nouvel e-mail est envoyé depuis l’adresse de votre boîte aux lettres. Juste avant l’envoi, Gmail est interrogé à nouveau : si l’adresse n’est pas confirmée, rien n’est envoyé.

Une réponse est ajoutée au fil de discussion de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes aux lettres que celle qui a reçu l’e-mail, la tâche vous le signale avant l’envoi. La réponse reste dans le même fil de discussion.

Après l’envoi d’une réponse, son fil de discussion quitte votre boîte de réception et porte le libellé « En attente » pendant quelques jours (3, sauf indication contraire dans la tâche). Il réapparaît ensuite, ou plus tôt si quelqu’un répond. Il ne reste jamais en attente après la date limite de la tâche : il réapparaît le jour ouvré précédent. Si l’échéance est aujourd’hui, il reste dans votre boîte de réception. La vérification vous le signale avant l’envoi. Il s’agit de votre boîte aux lettres : une réponse qui se contente de promettre que vous ferez le travail ne clôt pas la tâche.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Dans **E-mail et Agenda**, appuyez sur **Connecter Google**, puis connectez-vous. Sur l’écran de Google, le nom Salesflare apparaît, l’entreprise qui crée The Machine.
3. Gmail et Google Agenda sont connectés ensemble.

Si vous vous êtes inscrit avec Google et avez autorisé Gmail et Agenda sur cet écran, les deux services se connectent automatiquement. Un e-mail n’est envoyé que lorsque vous appuyez sur Envoyer.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, sélectionnez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois l’opération terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois qu’il est [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et sélectionnez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Agenda sont connectés ensemble.

Si votre Machine n’est pas associée, ou si vous utilisez votre propre client OAuth Google : ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Agenda associé à la même adresse est également connecté.

Un administrateur Google Workspace devra peut-être autoriser l’app dans la console d’administration.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda sont alors déconnectés pour cette adresse, et votre Machine oublie la connexion. Vos autres Machines conservent la leur. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous mène à cette page. Appuyez sur **Reconnecter** à cet endroit pour vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez Gmail, puis **Détails** et **Déconnecter**. La lecture des e-mails s’arrête. Les e-mails déjà importés sont conservés. Si plus rien n’utilise cette connexion Google, elle est oubliée. Vos autres Machines conservent la leur.

## Désinstaller dans Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou une Machine hébergée) ou votre propre app.
