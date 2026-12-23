---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4c90de9b9bc34fd8
---
## Ce que vos e-mails lui apprennent

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails envoyés et reçus. Les nouveaux e-mails arrivent sur votre Machine en environ une minute. Les e-mails que vous envoyez comptent aussi. Votre Machine apprend ainsi comment vous écrivez et quelles promesses vous avez faites.

Les e-mails reçus via un alias d’envoi affichent cet alias comme expéditeur. Lorsque Gmail indique qu’un e-mail envoyé depuis cet alias a été envoyé, il apparaît comme envoyé par vous.

Les e-mails des catégories Promotions, Newsletters, Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, pour plusieurs e-mails à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun e-mail n’est ignoré sans avoir été vu.

Une réaction emoji de Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Fichiers joints à vos e-mails

Votre Machine conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, par parties, avec l’emplacement de chacune : une page, un titre, les cellules d’une feuille ou une diapositive. Le travail d’une tâche, la fonction Demander et une IA connectée avec **Messages** activé reçoivent alors la partie pertinente, ainsi que le nom du fichier et l’e-mail auquel il était joint.

- Un fichier est une source d’information, jamais une tâche à lui seul.
- Il suit son e-mail : même catégorie Travail ou Personnel (un fil personnel dans une boîte professionnelle reste Personnel), mêmes règles, et il disparaît avec l’e-mail. Il est chiffré lorsque la protection des messages est activée.
- Un même fichier joint à plusieurs e-mails n’est lu qu’une fois. Les fichiers de plus de 10 Mo, les PDF numérisés et les autres types de fichiers ne sont pas conservés.
- Depuis Outlook et les autres services de messagerie (IMAP), seuls les fichiers joints aux e-mails des 30 derniers jours sont lus : ces boîtes ne signalent pas la suppression des anciens e-mails.
- Les fichiers des nouveaux e-mails sont ajoutés petit à petit en arrière-plan, puis ceux des anciens e-mails, après le premier passage. Le processus se met en pause comme [Historique](history.md). Aucune IA ne les lit.

## Ce qu’elle peut envoyer

Un e-mail lié à une tâche, uniquement après votre approbation. **Faire** prépare un brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Avec votre propre app sur votre propre ordinateur, la connexion est en lecture seule tant que vous n’avez pas activé vous-même l’envoi.

Le champ **De** dans l’écran de vérification est un petit menu si Gmail autorise cette boîte à envoyer des e-mails sous l’un de vos alias (celui marqué **Les miens** dans les paramètres, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu via cet alias est envoyée depuis celui-ci. Les nouveaux e-mails sont envoyés depuis l’adresse de votre boîte. Juste avant l’envoi, Gmail est interrogé à nouveau : si l’adresse n’est pas confirmée, rien n’est envoyé.

Une réponse est ajoutée au fil de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes que celle qui a reçu l’e-mail, la tâche vous l’indique avant l’envoi. La réponse arrive quand même dans le fil de l’e-mail concerné.

Après l’envoi d’une réponse, son fil quitte votre boîte de réception et reçoit le libellé En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Il réapparaît ensuite, ou plus tôt si quelqu’un répond. Il ne reste jamais en attente au-delà de l’échéance de la tâche : il réapparaît le jour ouvré précédent. Si l’échéance est aujourd’hui, il reste dans votre boîte de réception. L’écran de vérification vous l’indique avant l’envoi. C’est votre boîte de réception : une réponse qui promet seulement d’effectuer le travail ne clôt pas la tâche.

Réagissez une seule fois, depuis ici, à un e-mail direct envoyé depuis une adresse Gmail personnelle vers la vôtre, si votre connexion permet l’envoi. Gmail envoie la réaction comme une réponse et il est impossible de l’annuler après sa livraison. Les e-mails de groupe, les copies cachées et les e-mails protégés ne proposent pas ce menu.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Sous **E-mail et agenda**, appuyez sur **Connecter Google**, puis connectez-vous. L’écran de Google indique Salesflare, l’entreprise qui a créé The Machine.
3. Gmail et Google Calendar sont connectés ensemble.

Vous vous êtes inscrit avec Google et avez autorisé Gmail et Calendar sur cet écran ? Les deux services se connectent automatiquement. L’envoi nécessite toujours votre approbation.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Gmail, puis appuyez sur **Se connecter avec Google**. Vous reviendrez au tableau de bord une fois la connexion terminée.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez Gmail.
2. Appuyez sur **Se connecter avec Google**, puis connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Calendar sont connectés ensemble.

L’association relie la Machine à votre compte. Gmail nécessite toujours une connexion Google distincte. Si une connexion Gmail affiche **Pas encore configuré**, appuyez sur **Connecter Gmail** pour lui donner accès. En attendant, elle patiente et n’est pas considérée comme une synchronisation échouée.

Si la Machine n’est pas associée, ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Calendar associé à la même adresse sera également connecté.

Un administrateur Google Workspace devra peut-être d’abord autoriser l’app dans la console d’administration.

## Déconnecter Gmail

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Calendar seront déconnectés pour cette adresse, et votre Machine oubliera les identifiants de connexion. Vos autres Machines les conservent. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous mène à cette page. **Reconnecter** vous permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis Gmail et **Détails**, et appuyez sur **Déconnecter**. La lecture des e-mails s’arrête. Les données déjà importées sont conservées. Lorsque plus aucun autre service n’utilise cette connexion Google, elle est oubliée. Vos autres Machines la conservent.

## Supprimer l’app de Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou hébergé) ou votre propre app.
