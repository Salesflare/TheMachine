---
title: Connexions
area: connections
summary: Retrouvez vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 7c198b338b3d385a
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type contenant une source qui nécessite votre intervention s’affiche en premier. Chaque source apparaît sur une ligne avec son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Votre aide est nécessaire) et les éléments reçus récemment. Touchez-la pour afficher sa fiche et ses **Détails**.

Un échec de synchronisation rattrapé par une synchronisation ultérieure apparaît en gris. Seul un échec toujours le plus récent apparaît comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre les lectures habituelles. Il peut lire plus rapidement lorsqu’il a davantage de contenu à récupérer, puis reprend son rythme habituel si plusieurs lectures ne trouvent rien de nouveau. Si son code cesse de fonctionner, par exemple après une mise à jour, seul ce connecteur s’arrête. Sa fiche indique **Son code doit être mis à jour**. Demandez à The Machine de le corriger dans le chat : la lecture reprendra automatiquement.

Les compteurs indiquent tout ce qu’elle a récupéré, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Un agenda compte ses événements.

Chaque source porte le nom de son compte, tel que le service l’affiche : votre adresse, un profil X, un espace de travail Slack, ou la personne à qui appartient le compte Signal ou Telegram. Sous le nom : **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne le précise pas déjà. Si deux sources du même type portent le même nom, le nom indique aussi ce qui les différencie, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle récupère et, si elle peut agir, qu’elle le fait uniquement après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options générales apparaissent à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server récupère les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque type se termine par **Une source manque ? Demandez-la.** Lorsqu’un formulaire de source est ouvert, seul le formulaire et **Retour** s’affichent.

**Suggéré pour vous** s’affiche en haut de **Connexions** lorsque votre Machine détecte une raison d’ajouter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs ou une configuration inachevée. La source apparaît aussi dans son propre groupe, avec la mention **Suggérée**. Ces éléments sont comptabilisés sur votre Machine, rien n’en sort. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses chats et sous **Réunions**, sous le nom **Réunions Teams**, pour les notes de réunion. Les deux utilisent le même identifiant Microsoft : en connecter un connecte aussi l’autre.

La liste indique si vous avez déjà connecté une source, ainsi que son compte. Sélectionnez-la pour en ajouter une autre à côté. Son formulaire le précise et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de votre entreprise ou **Perso** (pour les e-mails et les agendas, le choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et la configuration se poursuit automatiquement une fois la connexion effectuée. GitHub, WhatsApp et Codex affichent un code à saisir. Telegram et Signal affichent un QR code à scanner.

Si la connexion à LinkedIn reste bloquée, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** interrompt l’ajout. Vous avez quitté avant la fin ? Rouvrez **Connexions** depuis n’importe quel appareil pour reprendre à la même étape. Une fois la source connectée, votre Machine commence à la lire tout de suite et affiche l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, Telegram et votre téléphone Android affichent également leur code ici.

Si LinkedIn ou X attend toujours que vous vous connectiez, l’autre connexion affiche toujours son propre code ou résultat. Appuyez sur **Retour** dans ce formulaire pour reprendre la connexion en attente. Si vous essayez d’ajouter une autre source dont la configuration s’exécute aussi sur votre Machine, elle vous demande de terminer ou d’interrompre la configuration en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte. La première fois, appuyez sur **Associer cette Machine**. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter** sur une source ou sous **Vous attend** ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle (pour une entreprise que vous nommez) ou personnelle. Modifiez ce choix sous **Détails** : le menu affiche chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. La mention **Déduit** signifie que votre Machine a déterminé le choix à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déterminé à partir de l’adresse lorsqu’elle permet de le faire clairement : un fournisseur de messagerie comme Gmail ou Outlook.com est personnel, le domaine de votre équipe est professionnel. Une adresse qui porte le nom d’une entreprise que vous avez déjà connectée à des fins professionnelles, comme acme.io à côté de acme.com, est associée à cette entreprise.

Sinon, la question vous est posée une fois, juste après votre connexion. **Modifier** vous permet de choisir vous-même. Si un e-mail indique plus tard l’autre choix, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez le modifier.

## Autorisations

Une source peut récupérer des éléments (qui deviennent des tâches), effectuer des actions pour vos tâches (lire un document, envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. **Détails** comporte une option pour chacune de ces fonctions, formulée selon la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Agenda : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Chats : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

L’une des options reste toujours activée. Pour tout arrêter, déconnectez la source. Les chats, les applications de tâches et Obsidian n’ont que la deuxième option : les éléments qu’ils récupèrent sont toujours importés.

Si la première option est désactivée, la synchronisation s’arrête. Si la deuxième est désactivée, votre Machine ne lit, ne rédige et ne modifie jamais rien avec cette source. Pour Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse de lire. Les éléments déjà récupérés sont conservés. Sur une Machine hébergée, les sources dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affichent **Déconnecter ↗**, qui ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date de suppression. En attendant la confirmation du service, le statut indique En attente et les tentatives se poursuivent. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de votre connexion. **Connexions aux sites** les répertorie ensuite. Si un site déconnecte votre Machine, celle-ci s’y reconnecte en un geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** en supprime un.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** permet de commencer par le côté associé à la tâche, et **Autre nom…** permet de saisir un nom personnalisé. Une tâche se connecte avec le compte qui lui correspond. Si le choix n’est pas évident, la boîte de dialogue vous demande une fois lequel utiliser et s’en souvient pour cette tâche.

**Connexions aux sites** affiche chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté associé. Vous pouvez modifier ce choix à tout moment dans le menu. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Une tâche qui utilisait une connexion vous redemande d’en choisir une après que vous avez modifié son côté.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme lorsque vous appuyez sur **Faire** dans une tâche. Connectez-vous sur cette page : votre Machine poursuit jusqu’à l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie par e-mail un lien de confirmation de l’exportation. Votre Machine lance l’exportation une fois, ouvre elle-même le lien lorsque l’e-mail arrive dans une boîte aux lettres connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, l’affichage zoome sur le champ de saisie. Si la page ne correspond pas à ce qui était prévu, les étapes pour terminer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si la session de `op` de 1Password est ouverte sur votre Machine, elle importe les données directement depuis là (c’est aussi possible pour `lpass` de LastPass).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le lorsque vous avez terminé.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré est utilisé uniquement sur sa propre adresse Web : le même site, `https` et le même port. Jamais sur une adresse ressemblante ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui explique ce qu’elle lit et ce qu’elle peut envoyer.
