---
title: Connexions
area: connections
summary: Toutes vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f100e11c54c5b6e7
---
## Leur état

L’onglet **Connexions** classe vos sources par type. Les **Connexions aux sites** et les **Vérifications** apparaissent sous un séparateur. Sur téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source nécessitant votre attention s’ouvre en premier. Chaque source apparaît sur une ligne avec son état (Connectée, En attente de la première synchro, Reconnexion automatique ou Attend votre aide) et les derniers éléments reçus. Touchez la ligne pour ouvrir sa carte et consulter les **Détails**.

Un échec de synchronisation rattrapé lors d’une synchronisation ultérieure apparaît en gris. Seul le dernier échec, s’il n’a pas encore été rattrapé, apparaît comme un problème, avec la date de la prochaine tentative.

Quand une source vous demande de vous reconnecter, votre Machine vous en informe une fois, pendant vos heures de travail : « Gmail (sam@acme.com) vous demande de vous reconnecter. Aucun nouvel e-mail n’a été reçu depuis le mar. 22 déc. à 14:10. » Ouvrez ce message pour arriver sur **Reconnecter**. Si la source est toujours en attente après 3 jours, vous recevez un rappel. Gmail et Google Agenda partagent la même connexion, ils font donc l’objet d’un seul message.

Les problèmes que vous ne pouvez pas résoudre, comme une panne de service ou une limite atteinte, font l’objet de nouvelles tentatives automatiques. Après un jour, un message apparaît dans **Vous attend**. Une source qui n’a rien reçu depuis 60 jours, ou que vous avez mise en pause, apparaît uniquement ici.

Un connecteur créé par votre Machine attend au moins une minute entre deux lectures habituelles. Il peut lire plus rapidement lorsqu’il a davantage de données à récupérer, puis reprend son rythme habituel si plusieurs lectures n’apportent rien de nouveau. Si son code cesse de fonctionner, par exemple après une mise à jour, seul ce connecteur s’arrête. Sa carte indique **Son code doit être mis à jour**. Demandez à The Machine de le corriger dans le chat, et la lecture reprendra automatiquement.

Les compteurs indiquent tout ce que la source a reçu, y compris son [historique](history.md), ce qu’elle a reçu au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Pour un agenda, ils comptent les événements.

Chaque source porte le nom de son compte, tel que le service l’affiche : votre adresse, un profil X, un espace de travail Slack ou le nom de la personne à qui appartient le compte Signal ou Telegram. Sous le nom figure d’abord **Travail** ou **Perso**, ainsi que l’adresse ou le nom d’utilisateur si le nom ne les indique pas déjà. Si deux sources du même type ont le même nom, une précision permet de les distinguer, comme pour Slack ou X, ou avec l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle reçoit et, si elle peut agir, précise qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Statistiques**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options génériques se trouvent à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server permet de lire les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement les sources qui lui correspondent. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque type se termine par **Une source vous manque ? Demandez-la.** Tant que le formulaire d’une source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** quand votre Machine détecte une raison d’ajouter une source. La raison est indiquée sur une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs ou une configuration inachevée. La source reste aussi dans son propre groupe, où elle porte la mention **Suggérée**. Ces éléments sont comptabilisés sur votre Machine. Rien n’en sort. Une source déjà connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour les conversations et sous **Réunions**, sous le nom **Réunions Teams**, pour les notes de réunion. Les deux utilisent les mêmes identifiants Microsoft. En connecter une connecte donc l’autre.

La liste indique si vous avez déjà connecté une source, ainsi que le compte associé. Sélectionnez-la pour en ajouter une autre à côté : le formulaire l’indique et comporte un lien vers celle que vous avez déjà.

Saisissez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso**, puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et la configuration se poursuit automatiquement une fois la connexion établie. GitHub, WhatsApp et Codex affichent un code à saisir. Telegram et Signal affichent un QR code à scanner.

Si la connexion à LinkedIn se bloque, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** interrompt l’ajout. Vous avez quitté avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à la même étape. Une fois la source connectée, votre Machine commence aussitôt à la lire et affiche l’état de la première synchronisation.

Sur une Machine hébergée, les sources qui ont leurs propres identifiants se connectent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Appuyez sur son bouton de connexion, par exemple **Se connecter avec Google**. L’adresse ou l’espace de travail utilisé pour vous connecter détermine si le compte est classé **Travail** ou **Perso**. Le formulaire vous l’indique, avec **Modifier** à côté.

Si la connexion ne précise pas à qui appartient le compte, comme pour WhatsApp ou GitHub, choisissez **Travail**, avec le nom de votre entreprise, ou **Perso**. WhatsApp sélectionne **Perso** par défaut. Si la connexion n’aboutit pas, **Réessayer** conserve votre choix et vous reconnecte au même compte.

Après la connexion, ce formulaire indique le résultat. Les codes de GitHub, de WhatsApp, de Codex, des chats Telegram et de votre téléphone Android s’affichent également ici.

Si LinkedIn ou X attend toujours que vous vous connectiez, l’autre connexion continue d’afficher son propre code ou résultat. Appuyez sur **Retour** dans ce formulaire pour reprendre la connexion en attente. Si vous essayez d’ajouter une autre source qui effectue aussi sa configuration sur votre Machine, elle vous demande de terminer ou d’arrêter la configuration en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter** sur une source ouvre le même formulaire. Il en va de même pour **Reconnecter** et **Terminer** dans **Vous attend**. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle, pour une entreprise que vous indiquez, ou personnelle. Modifiez ce choix dans **Détails** : le menu affiche chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a fait son choix à partir de l’adresse. Les tâches Travail attendent vos jours travaillés. Dans une Fleet Travail, votre équipe voit le [travail client que vous partagez](team-graph.md). Les éléments Perso restent privés.

Pour les e-mails et les agendas Google et Microsoft, le classement est déduit de l’adresse lorsque c’est évident : un fournisseur de messagerie comme Gmail ou Outlook.com correspond à **Perso**, le domaine de votre équipe à **Travail**. Une adresse qui reprend le nom d’une entreprise déjà connectée pour le travail, comme acme.io à côté de acme.com, est associée à cette entreprise.

Sinon, la question s’affiche une fois, juste après votre connexion. **Modifier** vous permet de faire votre propre choix. Si vos e-mails indiquent ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez modifier ce choix.

## Autorisations

Une source peut recevoir des éléments, qui deviennent des tâches, effectuer des actions pour vos tâches (lire un document, ou envoyer, répondre ou modifier quelque chose après votre accord), ou les deux. **Détails** propose un interrupteur pour chaque autorisation, avec le libellé propre à la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Agenda : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**. La deuxième autorisation ne fonctionne que si [la connexion peut apporter des modifications](google-calendar.md#what-it-can-do).
- Chat : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes que vous approuvez**.

L’un des deux reste toujours activé. Pour arrêter les deux, déconnectez la source. Les chats, les applications de tâches et Obsidian ne proposent que le deuxième interrupteur : les éléments qu’ils reçoivent sont toujours importés.

Si le premier interrupteur est désactivé, la source n’est pas synchronisée. Si le deuxième est désactivé, votre Machine ne lit, ne rédige ni ne modifie rien avec cette source. Pour Obsidian, **Modifier les notes que vous approuvez** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors de lire les données. Ce qu’elle a déjà importé reste. Deux exceptions, également indiquées dans la fenêtre : les notes du coffre Obsidian sont supprimées de votre Machine, tout comme sa copie de vos chats Telegram ou Signal.

Pour supprimer aussi ces données, choisissez **Déconnecter et supprimer ses données**, ou **Supprimer les données** plus tard sous **Déconnecté récemment**. La fenêtre indique d’abord le nombre de messages et de tâches qui seront supprimés. Une tâche qui repose aussi sur une autre connexion, ou que vous avez créée vous-même, conserve son titre et les fichiers que vous avez ajoutés. Son texte, son brouillon et ses résultats sont supprimés. Un brouillon que vous avez modifié ou approuvé est conservé.

Ce que votre Machine a appris reste si vous l’avez aussi indiqué ailleurs : dans une autre tâche, dans un chat ou dans un message qui reste. Les connexions Google Docs qui utilisent un compte Gmail cessent en même temps que lui, mais conservent les données importées jusqu’à ce que vous choisissiez aussi **Supprimer les données** pour ces connexions.

Rien ne change dans le compte lui-même ni dans ce que vous avez partagé avec une Fleet Travail. Une copie de sécurité reste sur votre Machine pendant 7 jours, puis elle est supprimée.

Les sauvegardes précédentes contiennent toujours ces données : si vous en restaurez une, elles réapparaissent. Elles sont supprimées à nouveau lors de la prochaine sauvegarde nocturne. Si vous reconnectez le compte, il importe à nouveau les données des derniers jours.

Avec beaucoup de messages, la suppression peut prendre une heure. Votre Machine continue de travailler et reprend après un redémarrage.

Sur une Machine hébergée, la déconnexion de Google Meet, Google Tasks, Slack, Zoom, Stripe et Salesforce prend une minute ou deux. Un compte Google ou Microsoft, que plusieurs connexions peuvent utiliser, affiche **Déconnecter ↗**. Ce bouton ouvre votre page de configuration. Google Docs, Microsoft OneDrive, Teams et Microsoft To Do affichent **Retirer ↗**, qui ouvre leur ligne correspondante sur cette page.

**Déconnecté récemment** répertorie les connexions dont les données sont encore présentes, ainsi que les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours.

En attendant la confirmation du service, l’état indique En attente et la Machine continue de réessayer. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Google Docs avait sa propre connexion. Chaque connexion apparaît sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour des sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de votre connexion. La liste des **Connexions aux sites** les répertorie. Si un site déconnecte votre Machine, une seule pression suffit pour vous reconnecter. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime un identifiant.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** propose d’abord la catégorie propre à la tâche, et **Autre nom…** vous permet de donner un nom de votre choix. Une tâche utilise les identifiants correspondant à sa catégorie. Si le choix n’est pas évident, une boîte de dialogue vous demande une fois lequel utiliser et le mémorise pour cette tâche.

Les **Connexions aux sites** répertorient chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant sa catégorie. Vous pouvez la modifier à tout moment. Pour les identifiants enregistrés avant la création des comptes, **Travail ou perso ?** s’affiche jusqu’à ce que vous fassiez un choix. Une tâche qui utilisait ces identifiants fait un nouveau choix si vous modifiez sa catégorie.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action Faire d’une tâche. Connectez-vous, et votre Machine poursuit jusqu’à l’exportation. Une ligne vous indique ce qu’il vous reste à faire, comme saisir votre mot de passe principal. LastPass vous envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance l’opération une fois, puis ouvre le lien elle-même si l’e-mail arrive dans une boîte connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur téléphone, l’affichage zoome sur le champ de saisie. Si la page ne ressemble pas à ce qui était prévu, les étapes à suivre manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si `op` de 1Password est connecté à votre Machine, elle importe les données depuis là (c’est aussi le cas de `lpass` de LastPass).
- **Depuis un fichier d’export** : un fichier CSV exporté depuis 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré est utilisé uniquement pour son adresse Web, le même site, `https` et le même port. Pas pour une adresse ressemblante ni pour un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui indique ce qu’elle lit et ce qu’elle peut envoyer.
