---
title: Connexions
area: connections
summary: Toutes vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f500a88455b30ef0
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** en dessous d’un trait. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source qui vous attend s’affiche en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Besoin de votre aide) et ce qu’elle a reçu récemment. Touchez-la pour ouvrir sa fiche et ses **Détails**.

Une synchronisation qui a échoué, mais qu’une synchronisation ultérieure a rattrapée, apparaît en gris. Seul le dernier échec est signalé comme un problème, avec l’heure de la prochaine tentative.

Les compteurs indiquent tout ce qu’elle a importé, y compris son [historique](history.md), ce qu’elle a reçu au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Pour un agenda, ils comptent les événements.

Chaque source porte le nom de son compte, tel que le service l’affiche : votre adresse, un profil X, un espace de travail Slack ou le nom de la personne à qui appartient le compte Signal ou Telegram. Sous le nom : **Travail** ou **Perso** en premier, puis l’adresse ou le nom d’utilisateur si le nom ne les indique pas déjà. Si deux sources du même type portent le même nom, une indication permet de les distinguer, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle importe et, si elle peut agir, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options génériques apparaissent en dernier : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server permet de lire les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque type se termine par **Une source manque ? Faites-le-nous savoir.** Lorsqu’un formulaire de source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison de connecter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages qui renvoient vers Google Docs ou une configuration qui n’a pas abouti. La source reste également dans son propre groupe, avec la mention **Suggérée**. Ces données sont comptabilisées sur votre Machine et n’en sortent pas. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions**, sous **Réunions Teams**, pour les notes de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc l’autre.

Une source déjà connectée est signalée dans la liste, avec son compte. Sélectionnez-la pour en ajouter une autre à côté : son formulaire l’indique et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso** (pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et le processus se poursuit automatiquement une fois la connexion établie. GitHub, WhatsApp et Codex affichent un code à saisir. Telegram et Signal affichent un QR code à scanner.

**Annuler** interrompt l’ajout. Vous avez quitté avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à l’étape où vous en étiez. Une fois la source connectée, votre Machine commence aussitôt à la lire et affiche l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique si la connexion a réussi. GitHub, WhatsApp, Codex, Telegram et votre téléphone Android affichent également leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : la première fois, appuyez sur **Associer cette Machine**. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est considérée comme professionnelle (pour une entreprise que vous nommez) ou personnelle. Modifiez ce réglage dans **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a déterminé le type à partir de l’adresse. Les tâches professionnelles attendent vos jours travaillés.

Pour les e-mails et les agendas Google et Microsoft, le type est déduit de l’adresse lorsque c’est évident : un fournisseur d’e-mail comme Gmail ou Outlook.com indique un compte personnel, le domaine de votre équipe indique un compte professionnel. Sinon, la question s’affiche une fois, juste après la connexion. **Modifier** permet de le définir vous-même. Si les e-mails reçus indiquent ensuite l’autre type, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez le modifier.

## Autorisations

Une source peut importer des éléments (qui deviennent des tâches), agir pour vos tâches (lire un document, ou envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. **Détails** propose un interrupteur pour chaque autorisation, formulé selon la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Calendar : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Conversations : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les commentaires et les mentions**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

L’un des interrupteurs reste activé : pour désactiver les deux, déconnectez la source. Une conversation, une application de tâches et Obsidian n’ont que le deuxième interrupteur : tout ce qu’ils importent est toujours importé.

Quand le premier interrupteur est désactivé, la source ne se synchronise pas. Quand le deuxième est désactivé, votre Machine ne lit, ne rédige et ne modifie jamais rien dans cette source. Dans Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## Supprimer une source

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors de lire les données. Tout ce qu’elle a déjà importé est conservé. Sur une Machine hébergée, pour les sources dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce), **Déconnecter ↗** ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, avec la date de suppression. Tant que le service n’a pas confirmé la déconnexion, son état est En attente et les tentatives se poursuivent. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Connexions enregistrées

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** au moment de vous connecter. Ils apparaissent ensuite dans **Connexions aux sites**. Si un site déconnecte votre Machine, vous pouvez la reconnecter d’un seul geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime une connexion enregistrée.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** propose d’abord le côté associé à la tâche, et **Autre nom…** permet de saisir un nom de votre choix. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas évident, une boîte de dialogue vous demande une fois lequel choisir et s’en souvient pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté associé. Vous pouvez le modifier à tout moment dans ce menu. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Si une tâche utilisait cette connexion, elle vous redemande laquelle utiliser après que vous avez modifié son côté.

**Importer** permet d’importer des connexions depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation du gestionnaire s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous, puis votre Machine poursuit l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance le processus une fois, puis ouvre elle-même le lien lorsque l’e-mail arrive dans une boîte de réception connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la page est agrandie à l’endroit où vous devez saisir du texte. Si la page ne correspond pas à ce qui est attendu, les étapes pour terminer l’opération manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si `op` de 1Password est connecté sur votre Machine, elle importe plutôt les données depuis là (et celles de `lpass` de LastPass).
- **Depuis un fichier d’exportation** : un fichier CSV exporté depuis 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’opération terminée.

Cochez ensuite les connexions à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Une connexion enregistrée est utilisée uniquement sur son adresse web : le même site, `https` et le même port. Pas sur une adresse similaire ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments importés : les vérifications récentes et ce que chacune a trouvé. Consultez l’article [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui indique ce qu’elle lit et ce qu’elle peut envoyer.
