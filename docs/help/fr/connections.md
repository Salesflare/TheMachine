---
title: Connexions
area: connections
summary: Toutes vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: aa0ea9a16d7dbaf9
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source nécessitant votre attention s’ouvre en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Vous devez intervenir) et les éléments reçus récemment. Touchez-la pour afficher sa fiche et **Détails**.

Un échec de synchronisation rattrapé par une synchronisation ultérieure apparaît en gris. Seul un échec encore récent apparaît comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre les lectures habituelles. Il peut lire plus vite s’il a davantage de contenu à récupérer, puis reprend son rythme habituel si plusieurs lectures n’apportent rien de nouveau.

Les compteurs indiquent tout ce qu’il a récupéré, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Un agenda compte ses événements.

Chaque source porte le nom de son compte, tel que le service l’affiche : votre adresse, un profil X, un espace de travail Slack ou la personne à qui appartient le compte Signal ou Telegram. Sous le nom, vous voyez d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type ont le même nom, leur nom précise aussi ce qui les différencie, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle récupère et, si elle peut effectuer des actions, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options génériques apparaissent à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server récupère les réunions, il se trouve donc sous Agenda.

Chaque type ne propose que ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**, et chaque type se termine par **Une source manque ? Demandez-la.** Lorsqu’un formulaire de source est ouvert, seul le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison d’ajouter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages qui renvoient vers Google Docs ou une configuration qui n’a pas abouti. La source reste aussi dans son propre groupe, où elle porte la mention **Suggérée**. Ces éléments sont comptabilisés sur votre Machine, rien n’en sort. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions**, sous le nom **Réunions Teams**, pour les notes de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc l’autre.

Si vous avez déjà connecté une source, la liste l’indique avec son compte. Sélectionnez-la pour en ajouter une autre à côté : son formulaire le précise et renvoie vers celle que vous avez déjà.

Renseignez les informations requises (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso** (pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne permet pas de trancher), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et la configuration reprend automatiquement une fois la connexion établie. GitHub, WhatsApp et Codex affichent un code à saisir, tandis que les conversations Telegram et Signal affichent un QR code à scanner.

Si la connexion à LinkedIn reste bloquée, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** interrompt l’ajout. Vous êtes parti avant la fin ? Rouvrez **Connexions**, depuis n’importe quel appareil, et la configuration reprend à l’étape où vous vous étiez arrêté. Une fois la source connectée, votre Machine commence à la lire immédiatement et affiche l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici même : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, comme **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les conversations Telegram et votre téléphone Android affichent aussi leur code ici.

Si LinkedIn ou X attend toujours votre connexion, l’autre connexion continue d’afficher son propre code ou résultat. Dans ce formulaire, appuyez sur **Retour** pour reprendre la connexion en attente. Si vous essayez d’ajouter une autre source dont la configuration s’effectue aussi sur votre Machine, elle vous demande de terminer ou d’arrêter celle qui est en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : la première fois, appuyez sur **Associer cette Machine**. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

Le bouton **Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, la commande `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle (pour une entreprise que vous nommez) ou personnelle. Vous pouvez modifier ce réglage sous **Détails** : le menu affiche chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. La mention **Déduit** signifie que votre Machine a fait son choix à partir de l’adresse. Les tâches professionnelles attendent vos jours ouvrés.

Pour les e-mails et agendas Google et Microsoft, le classement est déduit de l’adresse lorsque c’est évident : un fournisseur de messagerie comme Gmail ou Outlook.com indique un compte personnel, le domaine de votre équipe un compte professionnel. Une adresse contenant le nom d’une entreprise que vous avez déjà connectée pour le travail, comme acme.io à côté de acme.com, est associée à cette entreprise.

Sinon, la question vous est posée une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si vos e-mails indiquent ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Autorisations

Une source peut récupérer des éléments (qui deviennent des tâches), effectuer des actions pour vos tâches (lire un document, envoyer une réponse ou modifier quelque chose après votre accord), ou les deux. **Détails** propose un interrupteur pour chaque autorisation, avec les termes propres à la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Calendar : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Conversations : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Docs et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

Un interrupteur reste toujours activé. Pour tout arrêter, déconnectez la source. Une application de chat, une application de tâches et Obsidian ne proposent que le deuxième interrupteur : les éléments qu’ils récupèrent sont toujours importés.

Si le premier interrupteur est désactivé, la source n’est pas synchronisée. Si le deuxième est désactivé, votre Machine ne lit, ne rédige et ne modifie jamais rien dans cette source. Dans Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## Supprimer une source

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors de lire les données. Tout ce qu’elle a déjà récupéré est conservé. Sur une Machine hébergée, les sources dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affichent **Déconnecter ↗**, qui ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, avec la date de suppression. Tant que le service n’a pas confirmé la déconnexion, le statut indique En attente et la tentative continue. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de la connexion. Ils apparaissent ensuite dans **Connexions aux sites**. Si un site déconnecte votre Machine, une seule pression suffit pour vous reconnecter. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime un identifiant.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** utilise par défaut le côté de la tâche, tandis que **Autre nom…** vous permet de saisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas évident, une boîte de dialogue vous demande une fois lequel choisir et mémorise votre choix pour cette tâche.

**Connexions aux sites** affiche chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté. Vous pouvez le modifier à tout moment dans ce menu. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Une tâche qui utilisait une connexion vous demande de choisir à nouveau si vous modifiez son côté.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation du service s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous sur cette page et votre Machine accède à l’exportation. Une ligne vous indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass vous envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance l’opération une fois, puis ouvre elle-même le lien lorsque l’e-mail arrive dans une boîte connectée sous 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, l’affichage zoome sur le champ de saisie. Si la page ne ressemble pas à ce qui était prévu, des instructions vous expliquent comment terminer manuellement. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si `op` de 1Password est connecté à votre Machine, elle récupère les données directement depuis là (c’est aussi possible avec `lpass` de LastPass).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’opération terminée.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré n’est utilisé que sur son adresse Web : le même site, `https` et le même port. Jamais sur une adresse ressemblante ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui indique ce qu’elle lit et ce qu’elle peut envoyer.
