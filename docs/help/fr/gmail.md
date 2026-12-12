---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 267a128db9a7acef
---
## Ce qu’elle lit

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux, entrants et sortants. Les nouveaux e-mails arrivent sur votre Machine en environ une minute. Les e-mails que vous envoyez comptent aussi, pour qu’elle apprenne votre façon d’écrire et les promesses que vous faites.

Les e-mails reçus via un alias d’envoi affichent cet alias comme expéditeur. Quand Gmail indique qu’un e-mail envoyé depuis cet alias a été envoyé, il apparaît comme le vôtre.

Les e-mails de type Promotions, newsletters, mises à jour et forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, souvent plusieurs à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Rien n’est ignoré sans avoir été vu.

Une réaction emoji de Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Ce qu’elle peut envoyer

Un e-mail associé à une tâche, et seulement après votre approbation. **Faire** prépare un brouillon ; **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Avec votre propre app sur votre propre ordinateur, la connexion donne uniquement accès à la lecture tant que vous n’avez pas configuré vous-même l’envoi.

Le champ **De** de la vérification propose un petit sélecteur lorsque Gmail autorise cette boîte aux lettres à envoyer des e-mails avec l’un de vos alias (un alias marqué **Les miens** dans les Paramètres, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu via cet alias est envoyée depuis celui-ci ; un nouvel e-mail est envoyé depuis l’adresse de votre boîte aux lettres. Juste avant l’envoi, Gmail vérifie à nouveau l’adresse : s’il ne la confirme pas, rien n’est envoyé.

Une réponse est ajoutée au fil de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes aux lettres que celle qui a reçu l’e-mail, la tâche vous le précise avant l’envoi. La réponse est tout de même ajoutée à leur fil.

Après l’envoi d’une réponse, le fil quitte votre boîte de réception et reçoit le libellé « En attente » pendant quelques jours (3, sauf indication contraire dans la tâche), puis revient, ou plus tôt si quelqu’un répond. Il ne reste jamais en attente au-delà de l’échéance de la tâche : il revient le jour ouvré précédent. Si l’échéance est aujourd’hui, il reste dans votre boîte de réception. La vérification vous le précise avant l’envoi. C’est votre boîte aux lettres : si une réponse se contente de promettre de faire le travail, la tâche reste ouverte.

Réagissez une seule fois depuis ici à un e-mail direct envoyé d’une adresse Gmail personnelle à la vôtre, si votre connexion permet l’envoi. Gmail l’envoie comme une réponse et il est impossible de la retirer après sa livraison. Les e-mails de groupe, les copies cachées et les e-mails protégés n’ont pas de sélecteur.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Sous **E-mail et Agenda**, appuyez sur **Connecter Google** et connectez-vous. Sur la page de Google, le nom Salesflare, l’entreprise qui crée The Machine, s’affiche.
3. Gmail et Google Calendar sont connectés ensemble.

Vous vous êtes inscrit avec Google et avez autorisé Gmail et Calendar sur cette page ? Ils se connectent automatiquement. Un e-mail n’est envoyé que lorsque vous appuyez sur Envoyer.

Ou, dans le tableau de bord : **Connexions**, **E-mail**, sélectionnez Gmail et appuyez sur **Se connecter avec Google**. Une fois terminé, vous revenez au tableau de bord.

Sur votre propre ordinateur, après l’avoir [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et sélectionnez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Calendar sont connectés ensemble.

Si votre ordinateur n’est pas associé, ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app** ici, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Calendar associé à la même adresse est également connecté.

Un administrateur Google Workspace devra peut-être d’abord autoriser l’app dans la console d’administration.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Calendar sont alors déconnectés pour cette adresse, et votre Machine oublie la connexion. Vos autres Machines la conservent. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous y mène. **Reconnecter** permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez Gmail, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les éléments déjà importés restent. Quand plus rien n’utilise cette connexion Google, elle est oubliée. Vos autres Machines la conservent.

## Désinstaller dans Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou Machine hébergée) ou votre propre app.
