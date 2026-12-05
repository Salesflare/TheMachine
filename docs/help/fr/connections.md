---
title: Connexions
area: connections
summary: Vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f0b908e223714763
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** en dessous d’une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source nécessitant votre attention s’ouvre en premier. Chaque source apparaît sur une ligne avec son état (connectée, en attente de la première synchronisation, reconnexion automatique ou besoin de votre aide) et les éléments reçus récemment. Touchez-la pour afficher sa fiche et **Détails**.

Une synchronisation échouée qui a été rattrapée par la suivante apparaît en gris. Seul un échec qui reste le plus récent est signalé comme un problème, avec la date de la prochaine tentative.

Les compteurs indiquent tout ce qu’elle a importé, y compris son [historique](history.md), les éléments reçus au cours des dernières 24 heures et ceux qui n’ont pas encore été vérifiés. Un agenda compte ses événements.

Chaque source porte le nom de son compte, tel que le service l’indique : votre adresse, un profil X, un espace de travail Slack, ou le nom associé à votre compte Signal ou Telegram. Sous le nom : **Travail** ou **Perso** en premier, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type portent le même nom, une précision les distingue, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle importe et, si elle peut agir, qu’elle le fait uniquement après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options générales apparaissent à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server importe les réunions : il se trouve donc sous Agenda.

Chaque type propose uniquement ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**, et chaque type se termine par **Une source manque ? Demandez-la.** Lorsqu’un formulaire de source est ouvert, seul le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison de connecter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs ou une configuration inachevée. La source reste aussi dans son propre groupe, avec la mention **Suggérée**. Ces informations sont traitées sur votre Machine : rien n’en sort. Une source déjà connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour les chats et sous **Réunions** comme **Réunions Teams** pour les notes de réunion. Les deux utilisent la même connexion Microsoft, donc en connecter une connecte aussi l’autre.

La liste indique quand une source est déjà connectée, avec le compte associé. Sélectionnez-la pour en ajouter une autre à côté : son formulaire le précise et propose un lien vers celle que vous avez déjà.

Saisissez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso** (pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et la connexion se poursuit automatiquement une fois que vous êtes connecté. GitHub, WhatsApp et Codex affichent un code à saisir, tandis que les chats Telegram et Signal affichent un QR code à scanner.

**Annuler** arrête l’ajout. Vous êtes parti avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à la même étape. Une fois connectée, votre Machine commence à lire la source immédiatement et vous indique l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les chats Telegram et votre téléphone Android affichent aussi leur code ici.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est considérée comme professionnelle (pour une entreprise que vous indiquez) ou personnelle. Modifiez ce choix sous **Détails**. **Estimé** signifie que votre Machine l’a déduit de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déduit de l’adresse quand c’est évident : un fournisseur de messagerie comme Gmail ou Outlook.com indique un compte personnel, tandis que le domaine de votre équipe indique un compte professionnel. Sinon, la question s’affiche une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si un e-mail indique ensuite l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une seule fois si vous souhaitez la modifier.

## Fonctionnalités

Une source peut importer des signaux (les éléments reçus deviennent des tâches), effectuer des actions pour vos tâches (lire un document, envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. Si elle fait les deux, **Détails** propose un interrupteur pour chaque option : **Apporte des signaux** et **Peut agir**. L’une des deux reste toujours activée. Pour désactiver les deux, déconnectez la source. Un chat, Todoist, Microsoft To Do, Google Tasks et Obsidian proposent uniquement **Peut agir**.

Si **Apporte des signaux** est désactivé, la source n’est pas synchronisée. Si **Peut agir** est désactivé, votre Machine ne lit, ne rédige ni ne modifie jamais quoi que ce soit avec cette source. Pour Obsidian, **Peut agir** est désactivé tant que vous ne l’activez pas.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse alors d’être lue. Les éléments qu’elle a déjà importés sont conservés. Sur une Machine hébergée, les sources dont la connexion est gérée par votre page de configuration (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affichent **Déconnecter ↗**, qui ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date de suppression. Tant que le service n’a pas confirmé la déconnexion, le statut indique « En attente » et la tentative se poursuit. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour des sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lorsque vous vous connectez. Ils apparaissent alors sous **Connexions aux sites** et, lorsqu’un site déconnecte votre Machine, celle-ci peut s’y reconnecter en un seul geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** permet d’en supprimer un.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** utilise d’abord l’option propre à la tâche, et **Autre nom…** vous permet de saisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si le choix n’est pas évident, une boîte de dialogue vous demande une fois lequel utiliser et le mémorise pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant leur type. Vous pouvez modifier ce type à tout moment dans le menu. Les identifiants enregistrés avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous choisissiez une option. Une tâche qui a utilisé un identifiant vous redemande d’en choisir un après que vous avez modifié son type.

**Importer** permet d’importer des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine et s’affiche directement dans la boîte de dialogue, comme pour l’action d’une tâche avec **Faire**. Connectez-vous sur cette page. Votre Machine lance ensuite l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie par e-mail un lien de confirmation de l’exportation : votre Machine lance l’exportation une fois, ouvre le lien automatiquement si l’e-mail arrive dans une boîte connectée dans les 10 minutes, sinon elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, l’affichage zoome sur le champ de saisie. Si la page ne correspond pas à ce qui était prévu, les étapes à suivre manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis choisissez ce fichier. Si `op` de 1Password est connecté à votre Machine, celle-ci l’utilise directement (et utilise aussi `lpass` de LastPass, le cas échéant).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré est uniquement utilisé pour l’adresse Web correspondante : le même site, `https` et le même port. Il ne fonctionne pas avec une adresse ressemblante ni avec un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine traite les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, avec ce qu’elle lit et ce qu’elle peut envoyer.
