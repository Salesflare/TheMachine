---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: bb09c7c8220a3648
---
## Ce que Gmail lit

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux, envoyés comme reçus. Les nouveaux e-mails arrivent sur votre Machine en une minute environ. Les e-mails que vous envoyez sont également pris en compte. Votre assistante apprend ainsi votre façon d’écrire et les promesses que vous faites.

Les e-mails que vous recevez via un alias d’envoi affichent cet alias comme expéditeur. Quand Gmail indique qu’un e-mail envoyé depuis cet alias a été envoyé, il apparaît comme le vôtre.

Les e-mails de type Promotions, newsletters, Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, plusieurs à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun e-mail n’est ignoré sans avoir été vu.

Une réaction emoji depuis Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Fichiers joints à vos e-mails

Votre Machine conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, découpé en sections avec l’emplacement de chacune : une page, un titre, les cellules d’une feuille ou une diapositive. La tâche, **Ask** et une IA connectée avec **Messages** activé reçoivent ensuite la section pertinente, avec le nom du fichier et l’e-mail auquel il était joint.

- Un fichier est une source d’information, jamais une tâche à lui seul.
- Il suit son e-mail : même catégorie Travail ou Personnel (une conversation personnelle dans une boîte professionnelle reste Personnel), mêmes règles, et il disparaît avec l’e-mail. Il est chiffré lorsque la protection des messages est activée.
- Un même fichier joint à plusieurs e-mails n’est lu qu’une fois. Les fichiers de plus de 10 Mo, les PDF numérisés et les autres types de fichiers ne sont pas conservés.
- Depuis Outlook et les autres services de messagerie (IMAP), seuls les fichiers des e-mails reçus au cours des 30 derniers jours sont lus : ces boîtes ne signalent pas la suppression des anciens e-mails.
- Les fichiers des nouveaux e-mails arrivent progressivement en arrière-plan, puis ceux des e-mails plus anciens, après la première analyse. Le processus se met en pause comme [Historique](history.md). Aucune IA ne les lit.

## Ce que Gmail peut envoyer

Un e-mail associé à une tâche, et seulement après votre approbation. **Faire** prépare un brouillon ; **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Si vous utilisez votre propre app sur votre ordinateur, la connexion est en lecture seule jusqu’à ce que vous ajoutiez vous-même l’envoi.

Dans la fenêtre de vérification, **De** ouvre un petit menu si Gmail autorise cette boîte à envoyer des e-mails depuis l’un de vos alias (celui marqué **Les miens** dans les Paramètres, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu sur cet alias part de cet alias ; un nouvel e-mail part de l’adresse de votre boîte. Juste avant l’envoi, Gmail est à nouveau interrogé : s’il ne confirme pas l’adresse, rien n’est envoyé.

Une réponse est ajoutée à la conversation de l’e-mail auquel elle répond. Si elle part d’une autre de vos boîtes que celle qui a reçu l’e-mail, la tâche vous le signale avant l’envoi. La réponse est tout de même ajoutée à leur conversation.

Après l’envoi d’une réponse, sa conversation quitte votre boîte de réception et porte le libellé En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Elle y revient ensuite, ou plus tôt si quelqu’un répond. Elle ne reste jamais en attente après l’échéance de la tâche : elle revient le jour ouvré précédent. Si l’échéance est aujourd’hui, elle reste dans votre boîte de réception. La vérification vous le signale avant l’envoi. Cela concerne votre boîte de réception : une réponse qui se contente de promettre que le travail sera fait ne clôt pas la tâche.

Vous pouvez réagir une fois depuis cette page à un e-mail direct envoyé depuis une adresse Gmail personnelle vers la vôtre, si votre connexion permet l’envoi. Gmail l’envoie comme une réponse et il est impossible de la retirer après sa livraison. Les e-mails de groupe, les copies cachées et les e-mails protégés ne proposent pas de menu de sélection.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Sous **Mail et calendrier**, appuyez sur **Connecter Google** et connectez-vous. Sur la page de Google, le nom Salesflare apparaît. C’est l’entreprise qui crée The Machine.
3. Gmail et Google Agenda sont connectés ensemble.

Vous vous êtes inscrit avec Google et avez autorisé Gmail et Agenda sur cette page ? Les deux services se connectent automatiquement. Les e-mails ne sont envoyés qu’avec votre approbation.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois la connexion terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Agenda sont connectés ensemble.

L’association relie la Machine à votre compte. Gmail nécessite toujours une connexion Google distincte. Si une connexion Gmail indique **Pas encore configuré**, appuyez sur **Connecter Gmail** pour lui donner accès. En attendant, elle reste en attente et ne compte pas comme une synchronisation échouée.

Si la Machine n’est pas associée ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app**, ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Agenda pour la même adresse est également connecté.

Un administrateur Google Workspace devra peut-être d’abord autoriser l’app dans la console d’administration.

## Supprimer Gmail

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda sont alors déconnectés pour cette adresse, et votre Machine oublie la connexion. Vos autres Machines conservent la leur. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous mène à cette page. **Reconnecter** permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, choisissez Gmail, puis **Détails** et **Déconnecter**. La connexion cesse de lire vos e-mails. Les données déjà importées sont conservées. Si plus rien d’autre n’utilise cette connexion Google, elle est oubliée. Vos autres Machines conservent la leur.

## Désinstaller l’app sur Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou hébergé) ou votre propre app.
