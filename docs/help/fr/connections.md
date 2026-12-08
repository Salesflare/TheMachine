---
title: Connexions
area: connections
summary: Retrouvez vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b7398ec52b046278
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, puis affiche **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Un type contenant une source qui vous attend s’ouvre en premier. Chaque source apparaît sur une ligne avec son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Votre aide est nécessaire) et les derniers éléments reçus. Touchez-la pour afficher sa fiche et **Détails**.

Un échec de synchronisation rattrapé par une synchronisation ultérieure apparaît en gris. Seul un échec toujours le plus récent apparaît comme un problème, avec la date de la prochaine tentative.

Les compteurs indiquent tout ce que la source a importé, y compris son [historique](history.md), les éléments reçus au cours des dernières 24 heures et ceux qui n’ont pas encore été vérifiés. Un agenda compte ses événements.

Chaque source porte le nom de son compte, tel que le service le nomme : votre adresse, un profil X, un espace de travail Slack ou le nom de la personne qui utilise Signal ou Telegram. Sous le nom apparaît d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type portent le même nom, une précision permet de les distinguer, par exemple Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle importe et, si elle peut agir, précise qu’elle n’agit qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options génériques apparaissent en dernier : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server importe les réunions, il se trouve donc sous Agenda.

Chaque type ne propose que ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque type se termine par **Il manque une source ? Demandez-la.** Tant que le formulaire d’une source est ouvert, seuls le formulaire et **Retour** sont affichés.

**Suggéré pour vous** apparaît en haut de **Connexions** quand votre Machine détecte une raison d’ajouter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs ou une configuration inachevée. La source reste aussi dans son propre groupe, avec la mention **Suggérée**. Ces éléments sont comptés sur votre Machine, rien ne la quitte. Une source déjà connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions**, sous le nom **Réunions Teams**, pour les notes de réunion. Les deux utilisent le même compte Microsoft. En connecter un connecte donc l’autre.

Une source déjà connectée est signalée dans la liste, avec son compte. Sélectionnez-la pour en ajouter une autre à côté : son formulaire l’indique et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de votre entreprise ou **Perso** (pour les e-mails et les agendas, le choix n’est demandé que si l’adresse ne suffit pas), puis appuyez sur **Connecter**. Un site comme LinkedIn ou X ouvre sa page de connexion dans le navigateur de votre Machine et poursuit automatiquement une fois votre session ouverte. GitHub, WhatsApp et Codex affichent un code à saisir. Les conversations Telegram et Signal affichent un QR code à scanner.

**Annuler** arrête l’ajout. Vous êtes parti avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à la même étape. Une fois la source connectée, votre Machine commence à l’importer aussitôt et indique l’état de la première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion vous permettent de vous connecter directement ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les conversations Telegram et votre téléphone Android affichent aussi leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte. La première fois, appuyez sur **Associer cette Machine**. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` permet de faire la même chose dans un terminal.

## Travail ou perso

Chaque source est considérée comme professionnelle (pour une entreprise que vous indiquez) ou personnelle. Modifiez ce choix dans **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a choisi en fonction de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déduit de l’adresse quand c’est évident : un fournisseur d’e-mail comme Gmail ou Outlook.com correspond à Perso, le domaine de votre équipe à Travail. Sinon, la question vous est posée une seule fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si vos e-mails indiquent ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Autorisations

Une source peut importer des éléments (qui deviennent des tâches), agir pour vos tâches (lire un document, ou envoyer, répondre à un message ou modifier quelque chose après votre accord), ou faire les deux. **Détails** propose un interrupteur pour chaque autorisation, avec les termes propres à la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Calendar : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Chats : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

L’une des autorisations reste toujours activée. Pour désactiver les deux, déconnectez la source. Les chats, les applications de tâches et Obsidian ne proposent que le deuxième interrupteur : les éléments qu’ils importent arrivent toujours.

Si la première autorisation est désactivée, la source ne se synchronise pas. Si la deuxième est désactivée, votre Machine ne lit, ne rédige ni ne modifie jamais rien avec cette source. Pour Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors d’importer des éléments. Ceux qu’elle a déjà importés sont conservés. Sur une Machine hébergée, les sources dont les informations de connexion sont conservées par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affichent **Déconnecter ↗**, qui ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date de suppression. Tant que le service n’a pas confirmé la déconnexion, le statut En attente s’affiche et les tentatives continuent. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait ses propres informations de connexion. Chaque compte apparaît sous son type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de la connexion. Ils apparaissent alors dans **Connexions aux sites**. Si un site déconnecte votre Machine, vous pouvez vous y reconnecter en un seul geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime un identifiant.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** propose d’abord le côté indiqué dans la tâche, et **Autre nom…** vous permet de saisir le nom de votre choix. Une tâche utilise le compte qui lui correspond. Si ce n’est pas évident, une boîte de dialogue vous demande une seule fois lequel choisir et mémorise ce choix pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté. Vous pouvez le modifier à tout moment dans ce menu. Les identifiants enregistrés avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Une tâche qui utilisait un identifiant vous redemande d’en choisir un après le changement de côté.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine et s’affiche directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous sur cette page. Votre Machine lance ensuite l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance la procédure une fois, ouvre le lien elle-même lorsque l’e-mail arrive dans une boîte de réception connectée dans les 10 minutes, sinon elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue s’agrandit jusqu’au champ de saisie. Si la page ne correspond pas à ce qui était prévu, des étapes à suivre manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez-le. Si `op` de 1Password est connecté sur votre Machine, celle-ci importe les données directement depuis là, tout comme `lpass` de LastPass.
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois que vous avez terminé.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais votre mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré ne s’utilise que sur sa propre adresse Web : le même site, `https` et le même port. Jamais sur une adresse similaire ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui précise ce qu’elle lit et ce qu’elle peut envoyer.
