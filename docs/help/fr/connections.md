---
title: Connexions
area: connections
summary: Retrouvez vos sources au même endroit : leur état, comment en ajouter une ou la déconnecter.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 8e318965ad361eb8
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source qui vous attend s’ouvre en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Besoin de votre aide) et les dernières données reçues. Touchez-la pour ouvrir sa fiche et afficher **Détails**.

Une synchronisation échouée, rattrapée par une synchronisation ultérieure, apparaît en gris. Seul un échec toujours présent dans la dernière synchronisation est signalé comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre les lectures habituelles. Il peut lire plus souvent lorsqu’il a davantage de données à récupérer, puis reprend son rythme habituel si plusieurs lectures ne rapportent rien de nouveau. Si son code cesse de fonctionner, par exemple après une mise à jour, seul ce connecteur s’arrête. Sa fiche indique **Son code doit être mis à jour** : demandez à The Machine de le réparer dans le chat. La lecture reprendra automatiquement.

Les compteurs indiquent tout ce qu’elle a récupéré, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Pour un agenda, ils comptent les événements.

Chaque source porte le nom de son compte, comme le service le désigne : votre adresse, un profil X, un espace de travail Slack, ou le nom de la personne qui utilise Signal ou Telegram. Sous le nom figure d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type ont le même nom, leur nom précise aussi ce qui les différencie, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle récupère et, si elle peut effectuer des actions, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options générales apparaissent en dernier : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server récupère les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**, et chaque type se termine par **Une source manque ? Demandez-la.** Quand le formulaire d’une source est ouvert, seul le formulaire et **Retour** sont affichés.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine repère une raison d’ajouter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs, ou une configuration inachevée. La source reste également dans son propre groupe, avec la mention **Suggérée**. Ces informations sont comptabilisées sur votre Machine et rien ne la quitte. Une source déjà connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions** sous le nom **Réunions Teams** pour les notes de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc aussi l’autre.

La liste indique si vous avez déjà connecté une source, ainsi que son compte. Choisissez-la pour en ajouter une autre à ses côtés : son formulaire le précise et contient un lien vers la source déjà connectée.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso** (pour les e-mails et les agendas, le choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la connexion s’ouvre dans le navigateur de votre Machine et se poursuit automatiquement une fois la connexion effectuée. GitHub, WhatsApp et Codex affichent un code à saisir. Les conversations Telegram et Signal affichent un QR code à scanner.

Si la connexion à LinkedIn se bloque, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** interrompt l’ajout. Vous avez quitté avant la fin ? Ouvrez de nouveau **Connexions**, sur n’importe quel appareil, pour reprendre à la même étape. Une fois la source connectée, votre Machine commence à la lire et affiche l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les conversations Telegram et votre téléphone Android affichent aussi leur code ici.

Si LinkedIn ou X attend toujours que vous vous connectiez, l’autre connexion continue d’afficher son propre code ou résultat. Appuyez sur **Retour** dans ce formulaire pour reprendre la connexion en attente. Si vous essayez d’ajouter une autre source qui effectue aussi sa configuration sur votre Machine, elle vous propose de terminer ou d’arrêter la configuration en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter** sur une source ouvre le même formulaire. C’est aussi le cas de **Reconnecter** et **Terminer** dans **Vous attend**. Sur votre propre ordinateur, `assistant connect` permet de faire la même chose dans un terminal.

## Travail ou perso

Chaque source est considérée comme professionnelle (pour une entreprise que vous nommez) ou personnelle. Modifiez ce choix sous **Détails** : le menu affiche chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a fait son choix à partir de l’adresse. Les tâches professionnelles attendent vos jours travaillés.

Pour les e-mails et les agendas Google et Microsoft, le choix est fait à partir de l’adresse lorsque c’est possible : une adresse d’un fournisseur de messagerie comme Gmail ou Outlook.com est personnelle, le domaine de votre équipe est professionnel. Une adresse contenant le nom d’une entreprise que vous avez déjà connectée pour le travail, comme acme.io à côté de acme.com, est associée à cette entreprise.

Sinon, la question vous est posée une fois, juste après la connexion. **Modifier** vous permet de faire le choix vous-même. Si ses e-mails indiquent ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Autorisations

Une source peut récupérer des données (qui deviennent des tâches), effectuer des actions pour vos tâches (lire un document, envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. **Détails** propose un bouton pour chacune de ces options, avec le libellé propre à la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Agenda : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Chats : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

L’une des options reste toujours activée. Pour désactiver les deux, déconnectez la source. Les chats, les applications de tâches et Obsidian n’ont que le deuxième bouton : les données qu’ils récupèrent arrivent toujours.

Si le premier bouton est désactivé, la synchronisation s’arrête. Si le deuxième est désactivé, votre Machine ne lit, ne rédige et ne modifie jamais rien avec cette source. Dans Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà récupérées sont conservées.

Sur une Machine hébergée, la déconnexion de Google Meet, Google Tasks, Slack, Zoom, Stripe et Salesforce prend une minute ou deux. Pour un compte Google ou Microsoft partagé par plusieurs connexions, **Déconnecter ↗** ouvre votre page de configuration. Pour Google Docs, Microsoft OneDrive, Teams et To Do, **Retirer ↗** ouvre la ligne correspondante sur cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date de suppression. Tant que le service n’a pas confirmé la suppression, le statut En attente s’affiche et la tentative continue. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte figure sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Connexions enregistrées

Pour des sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lorsque vous vous connectez. Les comptes apparaissent alors dans **Connexions aux sites**. Si un site déconnecte votre Machine, elle s’y reconnecte en un seul geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime une connexion.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** propose d’abord le côté associé à la tâche, et **Autre nom…** vous permet de donner le nom de votre choix. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas clair, la boîte de dialogue vous demande une fois lequel choisir et s’en souvient pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté associé. Vous pouvez modifier ce choix à tout moment. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Une tâche qui utilisait une connexion en choisit une autre après que vous avez modifié le côté associé.

**Importer** ajoute des connexions depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : sa page d’exportation s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous sur cette page, puis votre Machine lance l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine la lance une fois et ouvre elle-même le lien lorsque l’e-mail arrive dans une boîte de réception connectée sous 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue s’agrandit à l’endroit où vous saisissez le texte. Si la page ne ressemble pas à ce qui est prévu, les étapes pour terminer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis choisissez ce fichier. Si `op` de 1Password est connecté sur votre Machine, elle récupère les données directement depuis là (ainsi que `lpass` de LastPass).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’opération terminée.

Cochez ensuite les connexions à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Une connexion enregistrée n’est utilisée que pour son adresse Web : le même site, `https` et le même port. Pas pour une adresse qui lui ressemble ni pour un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les données reçues : les vérifications récentes et ce que chacune a détecté. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui précise ce qu’elle lit et ce qu’elle peut envoyer.
