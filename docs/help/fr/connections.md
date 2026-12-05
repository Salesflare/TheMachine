---
title: Connexions
area: connections
summary: Vos sources au même endroit : leur état, comment en ajouter une ou la déconnecter.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 4487bbfae48b07fc
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Si une source nécessite votre intervention, son type s’ouvre en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Vous attend) et ce qu’elle a reçu récemment. Touchez-la pour afficher sa fiche et ses **Détails**.

Une synchronisation qui a échoué, mais qu’une synchronisation ultérieure a rattrapée, apparaît en gris. Seul un échec toujours présent dans la dernière synchronisation est signalé comme un problème, avec la date de la prochaine tentative.

Les compteurs indiquent tout ce que la source a importé, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Pour un agenda, ils comptent les événements.

Chaque source porte le nom de son compte, tel que le service le désigne : votre adresse, un profil X, un espace de travail Slack, ou la personne à qui appartient le compte Signal ou Telegram. Sous le nom figurent d’abord **Travail** ou **Perso**, ainsi que l’adresse ou le nom d’utilisateur si le nom ne l’indique pas déjà. Si deux sources du même type ont le même nom, une précision permet aussi de les distinguer, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle importe et, si elle peut agir, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options diverses apparaissent à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server importe les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque type se termine par **Une source manque ? Demandez-la.** Lorsqu’un formulaire est ouvert, seul celui-ci et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison de vous proposer une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs, ou une configuration qui n’a pas abouti. La source reste aussi dans son propre groupe, avec la mention **Suggérée**. Ces éléments sont comptés sur votre Machine, rien ne la quitte. Une source déjà connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations, et sous **Réunions** sous le nom **Réunions Teams** pour les comptes rendus de réunion. Les deux utilisent la même connexion Microsoft : connecter l’un connecte aussi l’autre.

Une source que vous avez déjà connectée est signalée dans la liste avec son compte. Sélectionnez-la pour en ajouter une autre à côté : son formulaire l’indique et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées, par exemple une clé ou une adresse, choisissez **Travail** avec le nom de l’entreprise ou **Perso** (pour les e-mails et les agendas, la question ne s’affiche que si l’adresse ne permet pas de déterminer le choix), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et le processus reprend automatiquement une fois la connexion établie. GitHub, WhatsApp et Codex affichent un code à saisir. Telegram et Signal affichent un QR code à scanner.

**Annuler** interrompt l’ajout. Vous êtes parti avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à la même étape. Une fois la source connectée, votre Machine commence tout de suite à la lire et vous indique l’état de la première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent directement ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, comme **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, Telegram et votre téléphone Android affichent aussi leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

Le bouton **Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, la commande `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est considérée comme professionnelle, pour une entreprise que vous nommez, ou personnelle. Modifiez ce choix sous **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a déterminé le choix à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déduit de l’adresse quand c’est évident : un fournisseur de messagerie comme Gmail ou Outlook.com est considéré comme personnel, et le domaine de votre équipe comme professionnel. Sinon, la question s’affiche une fois, juste après votre connexion. **Modifier** vous permet de choisir vous-même. Si les e-mails indiquent ensuite l’autre choix, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez le modifier.

## Autorisations

Une source peut importer des signaux (ce qui arrive devient des tâches), effectuer des actions pour vos tâches (lire un document, ou envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. Si elle fait les deux, **Détails** propose un interrupteur pour chaque option : **Apporte des signaux** et **Peut agir**. L’une des deux reste activée. Pour désactiver les deux, déconnectez la source. Un chat, Todoist, Microsoft To Do, Google Tasks et Obsidian proposent uniquement **Peut agir**.

Si **Apporte des signaux** est désactivé, la source ne se synchronise pas. Si **Peut agir** est désactivé, votre Machine ne lit, ne rédige et ne modifie jamais rien avec cette source. Pour Obsidian, **Peut agir** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse d’être lue. Les éléments qu’elle a déjà importés sont conservés. Sur une Machine hébergée, pour une source dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce), **Déconnecter ↗** s’affiche et ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, avec la date de suppression. Tant que le service n’a pas confirmé la suppression, l’état En attente s’affiche et la tentative se poursuit. Un compte Google n’apparaît qu’une seule fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte est répertorié sous son type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de votre connexion. **Connexions aux sites** les répertorie ensuite. Si un site déconnecte votre Machine, une seule pression suffit pour vous reconnecter. Les mots de passe restent chiffrés sur votre Machine. **Oublier** en supprime un.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** commence par le compte associé à la tâche, et **Autre nom…** vous permet d’en choisir un autre. Une tâche se connecte avec le compte qui lui correspond. Si le choix n’est pas évident, une boîte de dialogue vous demande une fois lequel utiliser et s’en souvient pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant son type. Vous pouvez modifier ce choix à tout moment dans le menu. Les identifiants enregistrés avant la prise en charge de plusieurs comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Après une modification, une tâche qui utilisait cet identifiant vous demande de choisir à nouveau.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous sur cette page. Votre Machine poursuit ensuite l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien pour confirmer l’exportation : votre Machine lance le processus une fois, puis ouvre ce lien automatiquement si l’e-mail arrive dans une boîte aux lettres connectée sous 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue zoome sur la zone de saisie. Si la page ne correspond pas à ce qui était prévu, les étapes à effectuer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez-le. Si `op` de 1Password est connecté sur votre Machine, celle-ci importe plutôt les données directement depuis le service (c’est aussi le cas de `lpass` de LastPass).
- **Depuis un fichier d’exportation** : importez un fichier CSV depuis 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois que vous avez terminé.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré est utilisé uniquement sur son adresse Web : le même site, `https` et le même port. Il ne fonctionne ni sur une adresse qui lui ressemble ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui explique ce qu’elle lit et ce qu’elle peut envoyer.
