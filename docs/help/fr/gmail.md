---
title: Gmail
area: connections
summary: Lit vos e-mails et rédige des réponses dans votre style. N’envoie un e-mail qu’après votre approbation.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 90401dd20d64c705
---
## Ce qu’elle lit

Tous vos e-mails : ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux, reçus et envoyés. Votre Machine reçoit les nouveaux e-mails en une minute environ. Vos e-mails envoyés sont aussi pris en compte, pour qu’elle apprenne votre façon d’écrire et les promesses que vous avez faites.

Les e-mails que vous recevez depuis un alias d’envoi affichent cet alias comme expéditeur. Quand Gmail indique qu’un e-mail envoyé depuis cet alias a été envoyé, il s’affiche comme le vôtre.

Les e-mails des catégories Promotions, Newsletters, Mises à jour et Forums sont d’abord parcourus rapidement : expéditeur, objet et quelques mots, plusieurs à la fois. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche. Aucun n’est ignoré sans être vu.

Une réaction emoji dans Gmail apparaît sous forme de petit emoji sous l’e-mail auquel elle répond, et non comme un e-mail à part. Elle ne nécessite jamais de réponse et ne devient jamais une tâche.

## Fichiers dans vos e-mails

Votre Machine conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, découpé en parties avec l’emplacement de chacune : une page, un titre, les cellules d’une feuille ou une diapositive. Le travail associé à une tâche, la fonction Ask et une IA connectée avec **Messages** activé reçoivent alors la partie qui contient la réponse, ainsi que le nom du fichier et l’e-mail auquel il était joint.

- Un fichier est une source d’information, jamais une tâche à lui seul.
- Il suit son e-mail : même espace Travail ou Personnel (une conversation personnelle dans une boîte professionnelle reste Personnel), mêmes règles, et il disparaît avec l’e-mail. Il est chiffré si la protection des messages est activée.
- Un même fichier reçu dans plusieurs e-mails n’est lu qu’une fois. Les fichiers de plus de 10 Mo, les PDF numérisés et les autres types de fichiers ne sont pas conservés.
- Depuis Outlook et les autres services de messagerie (IMAP), seuls les fichiers joints aux e-mails des 30 derniers jours sont lus : ces boîtes ne signalent pas la suppression des anciens e-mails.
- Les fichiers des nouveaux e-mails sont traités petit à petit en arrière-plan, puis ceux des anciens e-mails, après le premier passage. Le traitement s’interrompt comme celui de [Historique](history.md). Aucune IA ne les lit.

## Ce qu’elle peut envoyer

Un e-mail associé à une tâche, et seulement après votre approbation. **Faire** prépare un brouillon ; **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant**. **Se connecter avec Google** demande aussi à Google l’autorisation d’envoyer des e-mails. Avec votre propre app sur votre propre ordinateur, la connexion est en lecture seule jusqu’à ce que vous ajoutiez vous-même l’envoi.

Le champ **De** dans l’écran de vérification affiche une liste si Gmail permet à cette boîte d’envoyer des e-mails depuis l’un de vos alias (l’un d’eux est marqué **Les miens** dans les **Paramètres**, [Vos adresses](settings.md#your-addresses)). Une réponse à un e-mail reçu depuis cet alias est envoyée depuis cet alias ; un nouvel e-mail est envoyé depuis l’adresse de votre boîte. Juste avant l’envoi, Gmail vérifie à nouveau l’adresse : s’il ne la confirme pas, rien n’est envoyé.

Une réponse est ajoutée à la conversation de l’e-mail auquel elle répond. Si elle est envoyée depuis une autre de vos boîtes que celle qui a reçu l’e-mail, la tâche vous le signale avant l’envoi. La réponse est quand même ajoutée à la conversation d’origine.

Après l’envoi d’une réponse, sa conversation quitte votre boîte de réception et passe sous le libellé En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Elle y revient ensuite, ou plus tôt si quelqu’un répond. Elle ne reste jamais en attente après la date limite de la tâche : elle revient le jour ouvré précédent, et si l’échéance est aujourd’hui, elle reste dans votre boîte de réception. L’écran de vérification vous le signale avant l’envoi. C’est votre boîte : une réponse qui promet seulement de faire le travail ne clôt pas la tâche.

Vous pouvez envoyer une réaction, une seule fois, à un e-mail direct envoyé depuis une adresse Gmail personnelle à la vôtre, si votre connexion permet l’envoi. Gmail l’envoie comme une réponse et il est impossible de la retirer après sa réception. Les e-mails de groupe, les copies cachées et les e-mails protégés ne proposent pas cette option.

## Connecter Gmail

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Sous **E-mail et Agenda**, appuyez sur **Connecter Google**, puis connectez-vous. L’écran de Google indique Salesflare, l’éditeur de The Machine.
3. Gmail et Google Agenda se connectent ensemble.

Vous vous êtes inscrit avec Google et avez autorisé Gmail et Agenda sur cet écran ? Les deux services se connectent automatiquement. L’envoi n’a lieu que lorsque vous appuyez sur Envoyer.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Gmail, puis appuyez sur **Se connecter avec Google**. Une fois la connexion terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois qu’il est [associé à votre compte](friends.md#a-machine-on-your-own-computer) :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez Gmail.
2. Appuyez sur **Se connecter avec Google** et connectez-vous dans l’onglet qui s’ouvre. Gmail et Google Agenda se connectent ensemble.

L’association relie la Machine à votre compte. Gmail nécessite tout de même sa propre connexion Google. Si une connexion Gmail affiche **Pas encore configuré**, appuyez sur **Connecter Gmail** pour lui donner accès. En attendant, elle patiente sans être considérée comme une synchronisation échouée.

Si la Machine n’est pas associée, ou si vous utilisez votre propre client OAuth Google, ouvrez **Utiliser votre propre app** à cet endroit ou exécutez `assistant connect gmail`. Appuyez sur **Ouvrir Google**, connectez-vous, puis collez l’adresse vers laquelle Google vous redirige. Google Agenda associé à la même adresse se connecte aussi.

Un administrateur Google Workspace devra peut-être autoriser l’app au préalable dans la console d’administration.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda sont déconnectés pour cette adresse, et votre Machine oublie la connexion. Vos autres Machines conservent la leur. Dans le tableau de bord, **Déconnecter ↗** dans Connexions vous mène à cette page. **Reconnecter** vous permet de vous connecter à nouveau sans quitter le tableau de bord.
- Sur votre propre ordinateur : ouvrez **Connexions**, choisissez Gmail, puis **Détails** et **Déconnecter**. La lecture des e-mails s’arrête. Les e-mails déjà importés sont conservés. Si cette connexion Google n’est plus utilisée ailleurs, elle est oubliée. Vos autres Machines conservent la leur.

## Désinstaller l’app de Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez Salesflare (Se connecter avec Google ou hébergement) ou votre propre app.
