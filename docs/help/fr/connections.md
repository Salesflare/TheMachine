---
title: Connexions
area: connections
summary: Vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 264081b7f0c6074e
---
## État des connexions

L’onglet **Connexions** répertorie vos sources par catégorie, avec **Connexions aux sites** et **Vérifications** sous une ligne de séparation. Sur un téléphone, touchez une catégorie pour l’ouvrir, puis **Connexions** pour revenir en arrière. La catégorie qui contient une source nécessitant votre attention s’ouvre en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Vous attend) et les éléments qu’elle a reçus récemment. Touchez-la pour afficher sa fiche et **Détails**.

Un échec de synchronisation rattrapé par une synchronisation ultérieure apparaît en gris. Seul le dernier échec, s’il n’a pas encore été rattrapé, est signalé comme un problème, avec l’heure de la prochaine tentative.

Les nombres indiquent tout ce que la source a importé, y compris son [historique](history.md), les éléments reçus au cours des dernières 24 heures et ceux qui n’ont pas encore été vérifiés. Pour un agenda, ils comptent les événements.

Chaque source porte le nom de son compte, tel que le service l’affiche : votre adresse, un profil X, un espace de travail Slack, ou le nom de la personne associée au compte Signal ou Telegram. Sous le nom, **Travail** ou **Perso** s’affiche en premier, avec l’adresse ou l’identifiant si le nom ne le précise pas déjà. Si deux sources d’une même catégorie ont le même nom, elles indiquent aussi ce qui les distingue, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle importe et, si elle peut agir, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## Ajouter une source

Ouvrez une catégorie (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et code**, **Autres**) et choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options générales apparaissent en dernier : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server importe les réunions, il se trouve donc sous Agenda.

Chaque catégorie propose uniquement les sources qui lui correspondent. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**, et chaque catégorie se termine par **Il manque une source ? Demandez-la.** Lorsqu’un formulaire de source est ouvert, seul le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison de vous proposer une source, avec cette raison indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs, ou une configuration inachevée. La source reste aussi dans sa catégorie, avec la mention **Suggérée**. Ces éléments sont comptabilisés sur votre Machine. Rien n’en sort. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions** en tant que **Réunions Teams** pour les comptes rendus de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc l’autre.

La liste indique les sources que vous avez déjà connectées, avec leur compte. Sélectionnez-en une pour en ajouter une autre à côté : son formulaire le précise et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise, ou **Perso**. Pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne permet pas de le déterminer. Appuyez ensuite sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine. La connexion se poursuit automatiquement une fois la session ouverte. GitHub, WhatsApp et Codex affichent un code à saisir. Telegram et Signal affichent un QR code à scanner.

**Annuler** interrompt l’ajout. Vous êtes parti avant la fin ? Rouvrez **Connexions**, depuis n’importe quel appareil, et reprenez à la même étape. Une fois la source connectée, votre Machine commence immédiatement à la lire et indique l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion s’ouvrent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les chats Telegram et votre téléphone Android affichent aussi leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est définie comme professionnelle (pour une entreprise que vous indiquez) ou personnelle. Modifiez ce réglage sous **Détails**. **Déduit** signifie que votre Machine l’a déterminé à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déterminé à partir de l’adresse lorsqu’elle permet de le faire : un fournisseur de messagerie comme Gmail ou Outlook.com correspond à Perso, et le domaine de votre équipe à Travail. Sinon, la question s’affiche une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si ses e-mails indiquent ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Fonctionnalités

Une source peut importer des signaux (les éléments reçus deviennent des tâches), agir pour vos tâches (lire un document, ou envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. Si elle fait les deux, **Détails** propose un interrupteur pour chacune de ces options : **Apporte des signaux** et **Peut agir**. L’une des deux reste activée. Pour désactiver les deux, déconnectez la source. Les chats, Todoist et Microsoft To Do proposent uniquement **Peut agir**.

Si **Apporte des signaux** est désactivé, la source ne se synchronise pas. Si **Peut agir** est désactivé, votre Machine ne lit, ne rédige ni ne modifie jamais rien avec cette source.

## Supprimer une source

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse d’être lue. Les éléments qu’elle a déjà importés sont conservés. Sur une Machine hébergée, pour une source dont les identifiants sont gérés par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce), **Déconnecter ↗** ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez déconnectés au cours des 30 derniers jours, ainsi que la date. En attendant la confirmation du service, le statut indique En attente et la tentative se poursuit. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous sa catégorie : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** au moment de la connexion. **Connexions aux sites** les répertorie alors. Si un site déconnecte votre Machine, elle peut s’y reconnecter en un seul toucher. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime un identifiant.

Un site peut avoir plusieurs comptes, comme **Travail** et **Perso**. **Enregistrer sous** propose d’abord le côté correspondant à la tâche, et **Autre nom…** vous permet de choisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas clair, une boîte de dialogue vous demande une fois lequel choisir et s’en souvient pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté. Vous pouvez modifier ce côté à tout moment dans le menu. Les identifiants enregistrés avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Une tâche qui utilisait un identifiant vous demande d’en choisir un autre si vous modifiez le côté de cet identifiant.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine et s’affiche directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous sur cette page. Votre Machine clique ensuite sur l’exportation. Une ligne vous indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe maître. LastPass envoie par e-mail un lien pour confirmer l’exportation : votre Machine lance l’opération une fois, puis ouvre elle-même le lien si l’e-mail arrive dans une boîte aux lettres connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, l’affichage zoome sur l’endroit où saisir le texte. Si la page ne correspond pas à ce qui était prévu, les étapes à effectuer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis choisissez ce fichier. Si `op` de 1Password est connecté à votre Machine, elle importe les données depuis celui-ci (et depuis `lpass` de LastPass également).
- **Depuis un fichier d’exportation** : un fichier CSV provenant de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois que vous avez terminé.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais votre mot de passe maître et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré n’est utilisé que pour sa propre adresse web : le même site, `https` et le même port. Pas pour une adresse ressemblante ni pour un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui décrit ce qu’elle lit et ce qu’elle peut envoyer.
