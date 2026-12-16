---
title: Connexions
area: connections
summary: Toutes vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: ffa2cda150d048b3
---
## Leur état

L’onglet **Connexions** affiche vos sources par type, avec **Connexions aux sites** et **Vérifications** sous une ligne. Sur téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source nécessitant votre intervention s’affiche en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Votre intervention est nécessaire) et les derniers éléments reçus. Touchez-la pour afficher sa fiche et **Détails**.

Une synchronisation échouée, rattrapée par une synchronisation ultérieure, s’affiche en gris. Seul un échec encore récent s’affiche comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre les lectures habituelles. Il peut lire plus vite lorsqu’il a davantage de contenu à récupérer, puis reprend son rythme habituel si plusieurs lectures ne trouvent rien de nouveau.

Les compteurs indiquent tout ce qu’il a récupéré, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Un agenda compte ses événements.

Chaque source porte le nom de son compte, tel que le service le présente : votre adresse, un profil X, un espace de travail Slack, ou la personne à qui appartient le compte Signal ou Telegram. Sous le nom, vous voyez d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type portent le même nom, une précision permet de les distinguer, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle récupère et, si elle peut agir, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options génériques se trouvent à la fin : **Autre e-mail** dans E-mail, **Lien d’agenda (ICS)** et **Autre agenda** dans Agenda. Exchange Server récupère les réunions, il se trouve donc dans Agenda.

Chaque type ne propose que ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque type se termine par **Une source manque ? Demandez-la.** Tant que le formulaire d’une source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine repère une raison de vous proposer une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs ou une configuration inachevée. La source reste aussi dans son propre groupe, marquée **Suggérée**. Ces éléments sont repérés sur votre Machine, rien ne la quitte. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : dans **Chat** pour ses conversations et dans **Réunions** sous le nom **Réunions Teams** pour les notes de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc l’autre.

La liste indique si vous avez déjà connecté une source, ainsi que le compte associé. Sélectionnez-la pour en ajouter une autre à côté : son formulaire l’indique et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de votre entreprise ou **Perso** (pour les e-mails et les agendas, cette question n’apparaît que si l’adresse ne permet pas de répondre), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la connexion s’ouvre dans le navigateur de votre Machine et se poursuit automatiquement une fois connecté. GitHub, WhatsApp et Codex affichent un code à saisir. Les conversations Telegram et Signal affichent un QR code à scanner.

Si la connexion à LinkedIn se bloque, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** interrompt l’ajout. Vous êtes parti avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à l’étape où vous en étiez. Une fois la source connectée, votre Machine commence tout de suite à la lire et vous indique l’état de la première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici même : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les conversations Telegram et votre téléphone Android affichent aussi leur code ici.

Si LinkedIn ou X attend toujours que vous vous connectiez, l’autre connexion affiche toujours son propre code ou résultat. Appuyez sur **Retour** dans ce formulaire pour reprendre la connexion en attente. Si vous tentez d’ajouter une autre source dont la configuration se fait aussi sur votre Machine, elle vous demande de terminer ou d’interrompre la configuration en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter** sur une source ou dans **Vous attend** ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est associée au travail (pour une entreprise que vous indiquez) ou à vos activités personnelles. Modifiez ce réglage dans **Détails** : le menu affiche chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a fait son choix à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déduit de l’adresse lorsque c’est évident : un fournisseur d’e-mail comme Gmail ou Outlook.com indique **Perso**, le domaine de votre équipe indique **Travail**. Sinon, la question vous est posée une fois, juste après la connexion. **Modifier** permet de choisir vous-même. Si les e-mails reçus par la suite indiquent le contraire, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez modifier le choix.

## Autorisations

Une source peut récupérer du contenu (qui devient alors des tâches), effectuer des actions pour vos tâches (lire un document, envoyer ou modifier quelque chose après votre accord), ou faire les deux. **Détails** propose une option pour chaque possibilité, formulée selon la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Calendar : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Conversations : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

L’une des options reste toujours activée. Pour tout arrêter, déconnectez la source. Les conversations, les applications de tâches et Obsidian ne proposent que la deuxième option : tout ce qu’elles récupèrent est toujours importé.

Si la première option est désactivée, la synchronisation s’arrête. Si la deuxième est désactivée, votre Machine ne lit, ne rédige et ne modifie rien avec cette source. Pour Obsidian, **Modifier les notes après votre approbation** est désactivée jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors de lire le contenu. Ce qu’elle a déjà récupéré est conservé. Sur une Machine hébergée, une source dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affiche **Déconnecter ↗**, qui ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date. Tant que le service n’a pas confirmé la déconnexion, le statut indique En attente et les tentatives continuent. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Connexions enregistrées

Pour des sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de la connexion. Le site apparaît alors dans **Connexions aux sites** et, lorsqu’il déconnecte votre Machine, celle-ci peut se reconnecter d’une simple pression. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime une connexion.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** commence par le côté propre à la tâche, et **Autre nom…** vous permet de choisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas évident, la boîte de dialogue vous demande une fois lequel choisir et s’en souvient pour cette tâche.

**Connexions aux sites** affiche chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté associé. Vous pouvez modifier ce choix à tout moment dans ce menu. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Une tâche qui utilisait une connexion vous redemande laquelle utiliser si vous modifiez le côté associé.

**Importer** permet d’importer des connexions depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation du gestionnaire s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme lorsque vous faites **Faire** pour une tâche. Connectez-vous sur cette page, puis votre Machine poursuit l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance l’exportation une fois, puis ouvre elle-même ce lien lorsque l’e-mail arrive dans une boîte aux lettres connectée, dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur téléphone, la vue zoome sur l’endroit où saisir le texte. Si la page ne ressemble pas à ce qui est prévu, les étapes pour terminer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis choisissez ce fichier. Si `op` de 1Password est connecté sur votre Machine, elle récupère les données directement depuis l’application (et depuis `lpass` de LastPass aussi).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les connexions à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Une connexion enregistrée ne fonctionne que sur sa propre adresse Web : le même site, `https` et le même port. Elle ne fonctionne ni sur une adresse ressemblante ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit le contenu reçu : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui explique ce qu’elle lit et ce qu’elle peut envoyer.
