---
title: Connexions
area: connections
summary: Toutes vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 1a8df9f5e0d59ba9
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, puis affiche **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source qui vous attend s’ouvre en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Votre aide est nécessaire) et les derniers éléments reçus. Touchez-la pour afficher sa fiche et **Détails**.

Une synchronisation en échec rattrapée par la suivante apparaît en gris. Seul un échec encore récent apparaît comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre les lectures ordinaires. Il peut lire plus vite s’il a davantage de données à récupérer, puis reprend son rythme habituel si plusieurs lectures ne trouvent rien de nouveau.

Les compteurs indiquent tout ce qu’il a récupéré, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Pour un agenda, le compteur indique le nombre d’événements.

Chaque source porte le nom de son compte, comme le service l’affiche : votre adresse, un profil X, un espace de travail Slack, ou la personne à qui appartient le compte Signal ou Telegram. Sous le nom, vous voyez d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type portent le même nom, une précision les distingue, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle récupère et, si elle peut agir, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si rien n’est encore connecté. Une option générale se trouve tout en bas : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server permet de lire les réunions, il se trouve donc sous Agenda.

Chaque type ne propose que ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**, et chaque type se termine par **Une source manque ? Demandez-la.** Tant que le formulaire d’une source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison de vous proposer une source. Cette raison tient en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages qui renvoient vers Google Docs ou une configuration inachevée. La source reste aussi dans son propre groupe, avec la mention **Suggérée**. Ce calcul se fait sur votre Machine, rien ne la quitte. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations, et sous **Réunions** sous le nom **Réunions Teams** pour les notes de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc l’autre.

La liste indique les sources déjà connectées et leurs comptes. Sélectionnez-en une pour en ajouter une autre à ses côtés : son formulaire le précise et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso** (pour les e-mails et les agendas, le choix n’est demandé que si l’adresse ne permet pas de trancher), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et la configuration reprend automatiquement une fois la connexion effectuée. GitHub, WhatsApp et Codex affichent un code à saisir, tandis que les conversations Telegram et Signal affichent un QR code à scanner.

**Annuler** arrête l’ajout. Vous êtes parti avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à l’étape où vous vous étiez arrêté. Une fois la source connectée, votre Machine commence aussitôt à la lire et vous indique l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les conversations Telegram et votre téléphone Android affichent aussi leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte. Appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

Le bouton **Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle, pour une entreprise que vous indiquez, ou personnelle. Modifiez ce choix sous **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Deviner** signifie que votre Machine a déduit la catégorie à partir de l’adresse. Les tâches professionnelles attendent vos jours travaillés.

Pour les e-mails et les agendas Google et Microsoft, la catégorie est déduite de l’adresse lorsqu’elle est évidente : un fournisseur de messagerie comme Gmail ou Outlook.com indique un compte personnel, tandis que le domaine de votre équipe indique un compte professionnel. Sinon, la question vous est posée une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si les e-mails indiquent ensuite l’autre catégorie, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Autorisations

Une source peut récupérer des éléments (qui deviennent des tâches), agir pour vos tâches (lire un document, ou envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. **Détails** comporte un interrupteur pour chaque autorisation, avec les termes propres à la source :

- E-mails : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Agenda : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Conversations : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

Un interrupteur reste toujours activé. Pour désactiver les deux autorisations, déconnectez la source. Les conversations, les applications de tâches et Obsidian n’ont que le deuxième interrupteur : tout ce qu’elles récupèrent arrive toujours.

Si vous désactivez le premier interrupteur, la synchronisation s’arrête. Si vous désactivez le deuxième, votre Machine ne lit, ne rédige ni ne modifie jamais rien dans cette source. Pour Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les éléments déjà récupérés sont conservés. Sur une Machine hébergée, une source dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affiche **Déconnecter ↗**. Ce bouton ouvre votre page de configuration.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date de suppression. Tant que le service n’a pas confirmé la déconnexion, le statut En attente s’affiche et les tentatives continuent. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son type : un compte Google ou Microsoft sous **E-mail**, et Slack sous **Chat**.

## Identifiants enregistrés

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** au moment de vous connecter. Ils apparaissent ensuite sous **Connexions aux sites**. Si un site déconnecte votre Machine, une seule pression suffit pour vous reconnecter. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime un identifiant.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** commence par la catégorie de la tâche, et **Autre nom…** vous permet d’en choisir une. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas évident, une boîte de dialogue vous demande une fois lequel choisir et mémorise votre choix pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois et ses comptes en dessous : le nom d’utilisateur et un menu indiquant la catégorie. Vous pouvez la modifier à tout moment dans ce menu. Les identifiants enregistrés avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous choisissiez une catégorie. Si une tâche utilisait un identifiant, elle vous redemande lequel utiliser après un changement de catégorie.

**Importer** permet d’importer les identifiants d’un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation du gestionnaire s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action Faire d’une tâche. Connectez-vous sur cette page, puis votre Machine lance l’exportation. Une ligne indique ce qu’il vous reste à faire, comme saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance l’opération une fois, puis ouvre ce lien si l’e-mail arrive dans une boîte connectée sous 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue zoome jusqu’au champ de saisie. Si la page ne ressemble pas à ce qui était prévu, les étapes à suivre manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si le `op` de 1Password est connecté sur votre Machine, celle-ci l’utilise à la place (et celui de LastPass, `lpass`, aussi).
- **Depuis un fichier d’exportation** : un fichier CSV exporté depuis 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal, et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré ne fonctionne que sur sa propre adresse Web : le même site, `https` et le même port. Pas sur une adresse qui lui ressemble ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit ce qui arrive : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui précise ce qu’elle lit et ce qu’elle peut envoyer.
