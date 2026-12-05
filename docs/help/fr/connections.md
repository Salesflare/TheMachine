---
title: Connexions
area: connections
summary: Vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 528a0ac84b79a4f4
---
## État des connexions

L’onglet **Connexions** répertorie vos sources par type, puis affiche **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type contenant une source qui nécessite votre attention s’ouvre en premier. Chaque source apparaît sur une ligne avec son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Besoin de votre aide) et les dernières données reçues. Touchez-la pour ouvrir sa fiche et consulter **Détails**.

Une erreur de synchronisation rattrapée lors d’une synchronisation ultérieure apparaît en gris. Seule une erreur toujours présente lors de la dernière synchronisation s’affiche comme un problème, avec l’heure de la prochaine tentative.

Ses compteurs indiquent tout ce qu’elle a importé, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Un agenda comptabilise ses événements.

Chaque source porte le nom de son compte, comme le nom du service l’affiche : votre adresse, un profil X, un espace de travail Slack, ou la personne à qui appartiennent le compte Signal ou Telegram. Sous le nom figurent d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne les indique pas déjà. Si deux sources du même type portent le même nom, une précision permet de les distinguer, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle apporte et, si elle peut agir, précise qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## Ajouter une source

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Une option générique apparaît à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server gère les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement les sources qui lui correspondent. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**, et chaque type se termine par **Vous ne trouvez pas votre source ? Demandez-la.** Quand le formulaire d’une source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine repère une raison de vous proposer une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs, ou une configuration inachevée. La source reste aussi dans son groupe, avec la mention **Suggérée**. Votre Machine détecte ces éléments sur votre Machine ; rien n’en sort. Une source déjà connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions** sous le nom **Réunions Teams** pour les notes de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc l’autre.

La liste indique si une source est déjà connectée, avec le compte utilisé. Sélectionnez-la pour en ajouter une autre à côté : son formulaire le précise et renvoie à la source existante.

Saisissez les informations demandées (une clé, une adresse), choisissez **Travail** et le nom de votre entreprise ou **Perso** (pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne suffit pas), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et la procédure continue automatiquement une fois connecté. GitHub, WhatsApp et Codex affichent un code à saisir. Pour les conversations Telegram et Signal, un QR code est à scanner.

**Annuler** interrompt l’ajout. Vous avez quitté avant la fin ? Ouvrez à nouveau **Connexions**, sur n’importe quel appareil, et la procédure reprendra à la même étape. Une fois la source connectée, votre Machine commence aussitôt à la lire et vous indique l’état de la première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent directement ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les conversations Telegram et votre téléphone Android affichent aussi leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle (pour une entreprise que vous indiquez) ou personnelle. Modifiez ce choix sous **Détails**. **Déduit** signifie que votre Machine l’a déterminé à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déduit de l’adresse lorsqu’elle est explicite : un fournisseur de messagerie comme Gmail ou Outlook.com indique **Perso**, le domaine de votre équipe indique **Travail**. Sinon, la question s’affiche une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si vos e-mails indiquent ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Fonctionnalités

Une source peut apporter des signaux (les données reçues deviennent des tâches), agir pour vos tâches (lire un document, ou envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. Si elle fait les deux, **Détails** propose un interrupteur pour chacune : **Apporte des signaux** et **Peut agir**. L’une reste activée. Pour désactiver les deux, déconnectez la source. Un chat, Todoist, Microsoft To Do et Google Tasks proposent uniquement **Peut agir**.

Lorsque **Apporte des signaux** est désactivé, la source ne se synchronise pas. Lorsque **Peut agir** est désactivé, votre Machine ne lit, ne rédige et ne modifie jamais rien avec cette source.

## Supprimer une source

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors de lire les données. Ce qu’elle a déjà importé est conservé. Sur une Machine hébergée, une source dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affiche **Déconnecter ↗**, qui ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, avec la date de suppression. Tant que le service n’a pas confirmé la déconnexion, le statut indique En attente et la tentative continue. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs disposait de sa propre connexion. Chaque compte apparaît sous son type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Connexions aux sites

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** au moment de vous connecter. **Connexions aux sites** les répertorie ensuite. Si un site déconnecte votre Machine, vous pouvez vous reconnecter d’un seul toucher. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime une connexion.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** commence par la catégorie propre à la tâche, et **Autre nom…** vous permet de saisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas évident, une boîte de dialogue vous demande une fois lequel choisir et s’en souvient pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant sa catégorie. Vous pouvez la modifier à tout moment dans ce menu. Les connexions enregistrées avant l’ajout des catégories affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez une. Une tâche qui utilisait une connexion vous redemande laquelle utiliser après un changement de catégorie.

**Importer** ajoute des connexions depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous sur cette page. Votre Machine poursuit ensuite l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine la lance une fois, puis ouvre le lien elle-même si l’e-mail arrive dans une boîte de réception connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue zoome sur la zone de saisie. Si la page ne ressemble pas à ce qui était prévu, les étapes pour terminer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois et le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez-le. Si la connexion à `op` de 1Password est active sur votre Machine, elle lit les données depuis là plutôt (c’est aussi le cas de `lpass` de LastPass).
- **Depuis un fichier d’exportation** : utilisez un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les connexions à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit et ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Une connexion enregistrée est limitée à sa propre adresse Web : le même site, `https` et le même port. Elle ne fonctionne ni sur une adresse similaire ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les données reçues : les vérifications récentes et ce que chacune a trouvé. Consultez l’article [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui décrit ce qu’elle lit et ce qu’elle peut envoyer.
