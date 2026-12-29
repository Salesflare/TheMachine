---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: c7d1546a0af4a304
---
## Ce qu’elle lit

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux, reçus et envoyés. Les nouveaux e-mails arrivent sur votre Machine en une minute environ. Les e-mails que vous envoyez sont également pris en compte. Elle apprend ainsi votre style d’écriture et les promesses que vous avez faites.

Les e-mails que vous recevez depuis un alias d’envoi affichent cet alias comme expéditeur. Quand Gmail indique que les e-mails de cet alias ont été envoyés, ils apparaissent comme les vôtres.

Les e-mails des catégories Promotions, Newsletters, Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, plusieurs à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun e-mail n’est ignoré sans avoir été vu.

Une réaction avec un emoji dans Gmail apparaît sous forme de petit emoji sous l’e-mail concerné, et non comme un e-mail à part. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Fichiers joints à vos e-mails

Votre Machine conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails. Il est découpé en parties, avec l’emplacement de chacune : une page, un titre, les cellules d’une feuille ou une diapositive. Les tâches en cours, Demander et une IA connectée lorsque **Messages** est activé reçoivent ensuite la partie pertinente, avec le nom du fichier et l’e-mail auquel il était joint.

- Un fichier contient des informations, mais ne devient jamais une tâche à lui seul.
- Il suit l’e-mail auquel il est joint : même catégorie Travail ou Perso (un fil personnel dans une boîte professionnelle reste Perso), mêmes règles, et il est supprimé avec l’e-mail. Il est chiffré lorsque la protection des messages est activée.
- Un même fichier joint à plusieurs e-mails n’est lu qu’une fois. Les fichiers de plus de 10 Mo, les PDF numérisés et les autres types de fichiers ne sont pas conservés.
- Dans Outlook et les autres services de messagerie (IMAP), seuls les fichiers joints aux e-mails des 30 derniers jours sont lus : ces boîtes ne signalent pas la suppression des anciens e-mails.
- Les fichiers des nouveaux e-mails sont récupérés petit à petit en arrière-plan, puis ceux des anciens e-mails, après le premier passage. La récupération s’interrompt comme pour l’[Historique](history.md). Aucune IA ne lit ces fichiers.

## Ce qu’elle peut envoyer

Un e-mail associé à une tâche, et seulement après votre approbation. **Faire** prépare un brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier, et rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Avec votre propre app sur votre propre ordinateur, la connexion est en lecture seule jusqu’à ce que vous ajoutiez vous-même l’envoi.

Le champ **De** de l’écran de vérification affiche un petit sélecteur lorsque Gmail permet à cette boîte d’envoyer des e-mails depuis l’un de vos alias (l’un de ceux indiqués comme **Les miens** dans les Paramètres, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu sur cet alias est envoyée depuis celui-ci. Un nouvel e-mail est envoyé depuis l’adresse de votre boîte. Juste avant l’envoi, Gmail est interrogé à nouveau : si l’adresse n’est pas confirmée, rien n’est envoyé.

Une réponse est ajoutée au fil de l’e-mail concerné. Si elle est envoyée depuis une autre de vos boîtes que celle qui a reçu l’e-mail, la tâche vous l’indique avant l’envoi. La réponse reste dans le fil de l’e-mail.

Après l’envoi d’une réponse, le fil quitte votre boîte de réception et passe sous le libellé En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Il y revient à la fin de cette période, ou plus tôt si quelqu’un répond. Il ne reste jamais masqué après la date limite de la tâche : il revient le jour ouvré précédent. Si la tâche arrive à échéance aujourd’hui, le fil reste dans votre boîte de réception. L’écran de vérification vous le précise avant l’envoi. Cela ne concerne que votre boîte de réception : une réponse qui ne fait que promettre que le travail sera fait ne ferme pas la tâche.

Réagissez une seule fois depuis ici à un e-mail direct envoyé d’une adresse Gmail personnelle à la vôtre, si votre connexion permet l’envoi. Gmail l’envoie comme une réponse et il est impossible de l’annuler après sa réception. Les e-mails de groupe, les copies cachées et les e-mails protégés ne proposent pas de sélecteur.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Dans **Mail et agenda**, appuyez sur **Connecter Google**, puis connectez-vous. L’écran de Google indique le nom Salesflare, l’éditeur de The Machine.
3. Gmail et Google Agenda sont connectés ensemble.

Si vous vous êtes inscrit avec Google et avez autorisé Gmail et Agenda sur cet écran, les deux services se connectent automatiquement. Les e-mails ne sont envoyés qu’avec votre approbation.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, sélectionnez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois la configuration terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois la Machine [associée à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et sélectionnez Gmail.
2. Appuyez sur **Se connecter avec Google**, puis connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Agenda sont connectés ensemble.

L’association relie la Machine à votre compte. Gmail nécessite tout de même une connexion Google distincte. Si une connexion Gmail affiche **Pas encore configuré**, appuyez sur **Connecter Gmail** pour lui donner accès. En attendant, elle reste en pause et n’est pas considérée comme une synchronisation en échec.

Vous préférez ne pas l’associer ? Utilisez votre propre client OAuth Google : ouvrez **Utiliser votre propre app** à cet endroit ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google** et connectez-vous. Google Agenda sera également connecté pour la même adresse.

Dans l’app The Machine, sur votre téléphone ou votre ordinateur, ainsi que dans un navigateur sur l’ordinateur de la Machine, la configuration se poursuit automatiquement dès que vous avez autorisé l’accès.

Dans un autre navigateur, appuyez sur **Ouvrir dans l’app The Machine** : la configuration s’y poursuit et la page que vous avez quittée s’ouvre automatiquement. Vous n’avez pas l’app sur cet appareil ? Appuyez sur **Télécharger l’app** ou sur **Coller une adresse à la place**. Autorisez l’accès, puis copiez l’adresse de la page qui ne s’ouvre pas et collez-la dans le tableau de bord.

Vous avez fermé la page de Google ou êtes revenu trop tard ? La configuration est toujours en cours : appuyez sur **Rouvrir Google**.

Un administrateur Google Workspace devra peut-être d’abord autoriser l’app dans la console d’administration.

## Déconnecter Gmail

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda sont alors déconnectés pour cette adresse, et votre Machine oublie les identifiants de connexion. Vos autres Machines les conservent. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous mène à cette page. **Reconnecter** vous permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez Gmail, puis **Détails** et **Déconnecter**. La lecture des e-mails s’arrête. Les données déjà récupérées sont conservées. La connexion Google est oubliée lorsqu’aucun autre service ne l’utilise. Vos autres Machines la conservent.

## Désinstaller l’app de Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google, ou Machine hébergée) ou votre propre app.
