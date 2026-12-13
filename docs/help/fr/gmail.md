---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e75b65d19ce3d8ac
---
## Ce que Gmail lit

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux, reçus et envoyés. Les nouveaux e-mails arrivent sur votre Machine en une minute environ. Les e-mails que vous envoyez sont aussi pris en compte. Votre Machine apprend ainsi votre style d’écriture et les promesses que vous avez faites.

Les e-mails reçus via un alias d’envoi affichent cet alias comme expéditeur. Quand Gmail les marque comme envoyés depuis cet alias, ils apparaissent comme les vôtres.

Les e-mails des catégories Promotions, Newsletters, Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, plusieurs à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun e-mail n’est ignoré sans avoir été vu.

Une réaction emoji depuis Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Fichiers joints à vos e-mails

Votre Machine conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, par parties, avec l’emplacement de chacune : une page, un titre, des cellules de feuille de calcul ou une diapositive. Le travail d’une tâche, la fonction Poser une question et une IA connectée avec **Messages** activé reçoivent ensuite la partie pertinente, ainsi que le nom du fichier et l’e-mail auquel il était joint.

- Un fichier contient des informations, mais ne devient jamais une tâche à lui seul.
- Il suit l’e-mail auquel il est joint : même catégorie Travail ou Personnel (un fil personnel dans une boîte de réception professionnelle reste Personnel), mêmes règles, et il est supprimé avec l’e-mail. Il est chiffré lorsque la protection des messages est activée.
- Un même fichier joint à plusieurs e-mails n’est lu qu’une fois. Les fichiers de plus de 10 Mo, les PDF numérisés et les fichiers d’autres types ne sont pas conservés.
- Avec Outlook et les autres services de messagerie (IMAP), seuls les fichiers joints aux e-mails des 30 derniers jours sont lus : ces boîtes de réception ne signalent pas la suppression des anciens e-mails.
- Les fichiers des nouveaux e-mails sont récupérés progressivement en arrière-plan, puis ceux des anciens e-mails, après le premier chargement. La récupération se met en pause comme [Historique](history.md). Aucune IA ne les lit.

## Ce que Gmail peut envoyer

Un e-mail lié à une tâche, uniquement après votre approbation. **Faire** prépare un brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier, et rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Avec votre propre application sur votre ordinateur, la connexion est en lecture seule jusqu’à ce que vous configuriez vous-même l’envoi.

Dans la fenêtre de vérification, **De** propose un petit menu lorsque Gmail permet à cette boîte de réception d’envoyer des e-mails depuis l’un de vos alias (l’un d’eux est marqué **Les miens** dans les **Paramètres**, sous [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu à cette adresse est envoyée depuis cet alias. Un nouvel e-mail est envoyé depuis l’adresse de votre boîte de réception. Juste avant l’envoi, Gmail vérifie à nouveau l’adresse : si elle n’est pas confirmée, l’e-mail n’est pas envoyé.

Une réponse est ajoutée au fil de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes de réception que celle où l’e-mail a été reçu, la tâche vous le signale avant l’envoi. La réponse est tout de même ajoutée à leur fil.

Après l’envoi d’une réponse, son fil quitte votre boîte de réception et reçoit le libellé « En attente » pendant quelques jours (3, sauf indication contraire dans la tâche). Il réapparaît ensuite, ou plus tôt si quelqu’un répond. Il ne reste jamais masqué après l’échéance de la tâche : il réapparaît le jour ouvré précédent, et s’il arrive à échéance aujourd’hui, il reste dans votre boîte de réception. La fenêtre de vérification vous le signale avant l’envoi. C’est votre boîte de réception : une réponse qui promet seulement de faire le travail ne ferme pas la tâche.

Vous pouvez envoyer une réaction depuis cette page à un e-mail direct envoyé depuis une adresse Gmail personnelle vers la vôtre, si votre connexion permet l’envoi. Gmail l’envoie comme une réponse et il est impossible de la retirer une fois qu’elle a été envoyée. Les e-mails de groupe, les copies cachées et les e-mails protégés ne proposent pas de menu de sélection.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Sous **E-mail et agenda**, appuyez sur **Connecter Google** et connectez-vous. Sur la page de Google, le nom Salesflare apparaît. C’est l’entreprise qui crée The Machine.
3. Gmail et Google Agenda sont connectés ensemble.

Si vous vous êtes inscrit avec Google et avez autorisé Gmail et Agenda sur cette page, ils se connectent automatiquement. Un e-mail est envoyé uniquement lorsque vous appuyez sur Envoyer.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois la connexion terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois qu’il est [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Agenda sont connectés ensemble.

Si votre ordinateur n’est pas associé, ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app** ici, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Agenda associé à la même adresse est également connecté.

Un administrateur Google Workspace devra peut-être autoriser l’application dans la console d’administration.

## Déconnecter Gmail

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda sont alors déconnectés pour cette adresse, et votre Machine oublie la connexion. Vos autres Machines conservent la leur. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous mène à cette page. **Reconnecter** vous permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez Gmail, puis **Détails** et **Déconnecter**. Gmail cesse alors de lire vos e-mails. Les données déjà récupérées sont conservées. La connexion Google est oubliée lorsqu’aucun autre service ne l’utilise. Vos autres Machines conservent la leur.

## Supprimer l’application de votre compte Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions à des applications et services tiers, et supprimez Salesflare (Connexion avec Google ou hébergée) ou votre propre application.
