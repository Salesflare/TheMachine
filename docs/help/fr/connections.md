---
title: Connexions
area: connections
summary: Retrouvez vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: e7a2e62a69051081
---
## Leur état

L’onglet **Connexions** répertorie vos sources par catégorie. **Connexions aux sites** et **Vérifications** apparaissent sous une ligne de séparation. Sur un téléphone, touchez une catégorie pour l’ouvrir, puis **Connexions** pour revenir en arrière. Les catégories qui contiennent une source qui attend votre intervention s’affichent en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Nécessite votre aide) et les dernières données reçues. Touchez-la pour ouvrir sa fiche et consulter **Détails**.

Une synchronisation échouée, compensée par une synchronisation ultérieure, apparaît en gris. Seule la dernière synchronisation échouée est signalée comme un problème, avec l’heure de la prochaine tentative.

Les compteurs indiquent tout ce que la source a importé, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Pour un agenda, ils comptent les événements.

Chaque source porte le nom de son compte, tel que le service l’affiche : votre adresse, un profil X, un espace de travail Slack ou le nom de la personne qui utilise Signal ou Telegram. Sous le nom figure d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne les indique pas déjà. Si deux sources de la même catégorie portent le même nom, une précision permet de les distinguer, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle importe et, si elle peut agir, précise qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez une catégorie (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options générales apparaissent en dernier : **Autre e-mail** dans E-mail, puis **Lien d’agenda (ICS)** et **Autre agenda** dans Agenda. Exchange Server importe les réunions, il se trouve donc dans Agenda.

Chaque catégorie propose uniquement ses propres sources. Sur une Machine hébergée, la catégorie **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. La dernière option de chaque catégorie est **Une source manque ? Demandez-la.** Quand le formulaire d’une source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** quand votre Machine détecte une raison de connecter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs ou une configuration inachevée. La source reste aussi dans sa catégorie, avec la mention **Suggérée**. Ces informations sont comptabilisées sur votre Machine, rien n’en sort. Une source déjà connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses chats, et sous **Réunions** comme **Réunions Teams** pour les notes de réunion. Les deux utilisent la même connexion Microsoft. Connecter l’un connecte donc l’autre.

Une source déjà connectée est indiquée comme telle dans la liste, avec son compte. Sélectionnez-la pour en ajouter une autre à côté : son formulaire le précise et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de votre entreprise ou **Perso** (pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et la configuration se poursuit automatiquement une fois connecté. GitHub, WhatsApp et Codex affichent un code à saisir. Telegram et Signal affichent un QR code à scanner.

**Annuler** interrompt l’ajout. Vous avez quitté avant la fin ? Ouvrez de nouveau **Connexions** sur n’importe quel appareil : la configuration reprend à l’étape où vous en étiez. Une fois la source connectée, votre Machine commence à la lire immédiatement et vous indique l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, par exemple **Se connecter avec Google**. Vous revenez au formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les chats Telegram et votre téléphone Android affichent également leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle (pour une entreprise que vous indiquez) ou personnelle. Modifiez ce choix dans **Détails**. **Déterminé automatiquement** signifie que votre Machine l’a déduit de l’adresse. Les tâches professionnelles attendent vos jours travaillés.

Pour les e-mails et les agendas Google et Microsoft, le classement est déduit de l’adresse quand c’est possible : un fournisseur de messagerie comme Gmail ou Outlook.com correspond à Perso, et le domaine de votre équipe à Travail. Sinon, la question vous est posée une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si vos e-mails indiquent ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Fonctionnalités

Une source peut importer des signaux (ce qui arrive devient des tâches), agir pour vos tâches (lire un document, envoyer ou modifier quelque chose après votre accord), ou faire les deux. Si elle fait les deux, **Détails** affiche un interrupteur pour chaque option : **Apporte des signaux** et **Peut agir**. L’une des deux reste activée. Pour désactiver les deux, déconnectez la source. Un chat propose uniquement **Peut agir**.

Si **Apporte des signaux** est désactivé, la synchronisation s’arrête. Si **Peut agir** est désactivé, votre Machine ne lit, ne rédige et ne modifie jamais rien avec cette source.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors de lire les données. Ce qu’elle a déjà importé est conservé. Sur une Machine hébergée, une source dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affiche **Déconnecter ↗**. Cette option ouvre votre page de configuration.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, avec la date de suppression. Tant que le service n’a pas confirmé la suppression, l’état En attente s’affiche et les tentatives se poursuivent. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte figure dans sa catégorie : un compte Google ou Microsoft sous **E-mail**, et Slack sous **Chat**.

## Identifiants enregistrés

Pour des sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** au moment de vous connecter. **Connexions aux sites** les répertorie ensuite. Si un site déconnecte votre Machine, celle-ci peut s’y reconnecter d’une seule pression. Les mots de passe restent chiffrés sur votre Machine. **Oublier** en supprime un.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** propose d’abord le côté associé à la tâche, et **Autre nom…** vous permet de choisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas clair, une boîte de dialogue vous demande une fois lequel utiliser, puis s’en souvient pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant leur catégorie. Vous pouvez modifier cette catégorie à tout moment dans le menu. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez une. Après un changement de catégorie, la tâche qui utilisait cette connexion vous demande de choisir à nouveau.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine et s’affiche directement dans la boîte de dialogue, comme lorsqu’une tâche exécute une action avec **Faire**. Connectez-vous sur cette page. Votre Machine lance ensuite l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe maître. LastPass envoie un lien par e-mail pour confirmer l’exportation. Votre Machine lance l’exportation une fois, puis ouvre elle-même le lien si l’e-mail arrive dans une boîte connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue se déplace jusqu’au champ de saisie. Si la page ne correspond pas à ce qui était prévu, les étapes à suivre manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis choisissez ce fichier. Si `op` de 1Password est connecté à votre Machine, elle importe les données depuis cette source à la place (même chose pour `lpass` de LastPass).
- **Depuis un fichier d’exportation** : choisissez un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe maître et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré ne s’utilise que sur son adresse Web : le même site, `https` et le même port. Il ne fonctionne ni sur une adresse qui lui ressemble ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les données reçues : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui indique ce qu’elle lit et ce qu’elle peut envoyer.
