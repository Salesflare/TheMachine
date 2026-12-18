---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e1941700fbd0e372
---
## Ce qu’elle lit

Tous vos e-mails : ceux des 7 derniers jours à la connexion, puis tous les nouveaux, envoyés comme reçus. Les nouveaux e-mails arrivent sur votre Machine en une minute environ. Les e-mails que vous envoyez comptent aussi. Elle apprend ainsi votre façon d’écrire et les promesses que vous faites.

Les e-mails que vous recevez via une adresse secondaire d’envoi affichent cette adresse comme expéditeur. Quand Gmail indique qu’un e-mail envoyé depuis cette adresse a été envoyé, il apparaît comme étant de vous.

Les e-mails promotionnels, les newsletters et ceux des catégories Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, plusieurs à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun e-mail n’est ignoré sans avoir été examiné.

Une réaction emoji dans Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part. Elle n’appelle jamais de réponse et ne devient jamais une tâche.

## Fichiers joints à vos e-mails

Votre Machine conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, par parties, avec l’emplacement de chacune : une page, un titre, les cellules d’une feuille ou une diapositive. Le contexte de travail d’une tâche, les questions posées via la fonction Ask et une IA connectée lorsque **Messages** est activé reçoivent ensuite la partie qui répond à la question, avec le nom du fichier et l’e-mail auquel il était joint.

- Un fichier est une source d’information, jamais une tâche à lui seul.
- Il suit l’e-mail : même catégorie Travail ou Personnel (un fil personnel dans une boîte professionnelle reste Personnel), mêmes règles, et il disparaît avec l’e-mail. Il est chiffré lorsque la protection des messages est activée.
- Si un même fichier est joint à plusieurs e-mails, il n’est lu qu’une fois. Les fichiers de plus de 10 Mo, les PDF numérisés et les autres types de fichiers ne sont pas conservés.
- Pour Outlook et les autres services de messagerie (IMAP), seuls les fichiers joints aux e-mails des 30 derniers jours sont lus : ces boîtes aux lettres n’indiquent pas quand vous supprimez les anciens e-mails.
- Les fichiers des nouveaux e-mails sont traités par petits lots en arrière-plan, puis ceux des e-mails plus anciens, après le premier examen. Le traitement s’interrompt comme pour [Historique](history.md). Aucune IA ne les lit.

## Ce qu’elle peut envoyer

Un e-mail lié à une tâche, et seulement après votre approbation. **Faire** prépare un brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Avec votre propre app sur votre propre ordinateur, la connexion est en lecture seule jusqu’à ce que vous configuriez vous-même l’envoi.

Dans l’écran de vérification, **De** affiche un petit menu si Gmail permet à cette boîte aux lettres d’envoyer des e-mails en utilisant l’une de vos adresses secondaires (l’une d’elles est indiquée comme **Les miens** dans **Paramètres**, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu sur cette adresse secondaire part de cette adresse. Un nouvel e-mail part de l’adresse de votre boîte aux lettres. Juste avant l’envoi, Gmail vérifie à nouveau l’adresse : s’il ne la confirme pas, rien n’est envoyé.

Une réponse est ajoutée au fil de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes aux lettres que celle qui a reçu l’e-mail, la tâche vous l’indique avant l’envoi. La réponse est quand même ajoutée à leur fil.

Après l’envoi d’une réponse, son fil quitte votre boîte de réception et reçoit le libellé « En attente » pendant quelques jours (3, sauf indication contraire dans la tâche). Il revient ensuite, ou plus tôt si quelqu’un répond. Il ne reste jamais absent au-delà de l’échéance de la tâche : il revient le jour ouvré précédent. Si l’échéance est aujourd’hui, il reste dans votre boîte de réception. L’écran de vérification vous l’indique avant l’envoi. Cela concerne votre boîte aux lettres : une réponse qui ne fait que promettre d’effectuer le travail ne clôt pas la tâche.

Réagissez une fois depuis ici à un e-mail direct envoyé depuis une adresse Gmail personnelle vers la vôtre, si votre connexion permet l’envoi. Gmail l’envoie comme une réponse, qui ne peut pas être retirée après sa livraison. Les e-mails de groupe, les copies cachées et les e-mails protégés ne proposent pas de menu de réaction.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Sous **E-mail et Agenda**, appuyez sur **Connecter Google**, puis connectez-vous. Sur la page de Google, le nom Salesflare, qui crée The Machine, s’affiche.
3. Gmail et Google Agenda sont connectés ensemble.

Si vous vous êtes inscrit avec Google et avez autorisé Gmail et Agenda sur cette page, les services se connectent automatiquement. L’envoi nécessite toujours votre approbation.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois l’opération terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois qu’elle est [associée à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Agenda sont connectés ensemble.

L’association relie la Machine à votre compte. Gmail nécessite toujours une connexion Google distincte. Si une connexion Gmail affiche **Pas encore configuré**, appuyez sur **Connecter Gmail** pour lui donner accès. En attendant, elle est en pause et n’est pas comptée comme une synchronisation en échec.

Si la Machine n’est pas associée, ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app** ici, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Agenda associé à la même adresse est également connecté.

Un administrateur Google Workspace devra peut-être d’abord autoriser l’app dans la console d’administration.

## Déconnecter Gmail

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda sont alors déconnectés pour cette adresse, et votre Machine oublie la connexion. Vos autres Machines conservent la leur. Dans le tableau de bord, **Déconnecter ↗** sous Connexions vous amène à cette page. **Reconnecter** vous permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, ouvrez Gmail, puis **Détails** et **Déconnecter**. La lecture des e-mails s’arrête. Les données déjà importées sont conservées. Si aucun autre service n’utilise cette connexion Google, la Machine l’oublie. Vos autres Machines conservent la leur.

## Révoquer l’accès dans Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou Machine hébergée) ou votre propre app.
