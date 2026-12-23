---
title: Connexions
area: connections
summary: Retrouvez vos sources au même endroit : leur état, comment en ajouter une et comment en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b647e26b49b1ff89
---
## État des connexions

L’onglet **Connexions** répertorie vos sources par catégorie, avec **Connexions aux sites** et **Vérifications** sous une ligne de séparation. Sur un téléphone, touchez une catégorie pour l’ouvrir, puis **Connexions** pour revenir en arrière. La catégorie contenant une source qui vous attend s’ouvre en premier. Chaque source s’affiche sur une ligne avec son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Vous attend) et les éléments reçus récemment. Touchez-la pour afficher sa fiche et **Détails**.

Une synchronisation échouée que la suivante a rattrapée apparaît en gris. Seul un échec qui reste le plus récent est signalé comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre deux lectures habituelles. Il peut lire plus rapidement s’il a davantage de choses à récupérer, puis reprend son rythme habituel si plusieurs lectures ne rapportent rien de nouveau. Si son code cesse de fonctionner, par exemple après une mise à jour, seul ce connecteur s’arrête. Sa fiche indique **Son code doit être mis à jour**. Demandez à The Machine de le réparer dans le chat, et la lecture reprendra automatiquement.

Ses compteurs indiquent tout ce qu’il a récupéré, y compris son [historique](history.md), ce qui est arrivé au cours des dernières 24 heures et ce qui n’a pas encore été vérifié. Un agenda compte ses événements.

Chaque source porte le nom de son compte, tel que le service le présente : votre adresse, un profil X, un espace de travail Slack, ou la personne à qui appartient le compte Signal ou Telegram. Sous le nom : **Travail** ou **Perso** d’abord, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources d’une même catégorie portent le même nom, leur nom précise aussi ce qui les distingue, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique également en une ligne ce qu’elle récupère et, si elle peut agir, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## Ajouter une connexion

Ouvrez une catégorie (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options générales se trouvent à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server récupère les réunions, il se trouve donc sous Agenda.

Chaque catégorie ne propose que ses propres sources. Sur une Machine hébergée, la catégorie **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque catégorie se termine par **Il manque une source ? Demandez-la.** Tant que le formulaire d’une source est ouvert, seuls ce formulaire et **Retour** s’affichent.

**Suggéré pour vous** s’affiche en haut de **Connexions** quand votre Machine détecte une raison de proposer une source. Cette raison tient en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs, ou une configuration qui n’a pas abouti. La source reste aussi dans son propre groupe, avec la mention **Suggérée**. Ces éléments sont comptabilisés sur votre Machine, rien n’en sort. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions**, sous le nom **Réunions Teams**, pour ses notes de réunion. Les deux utilisent la même connexion Microsoft, donc en connecter une connecte l’autre.

La liste indique si une source est déjà connectée, ainsi que le compte associé. Sélectionnez-la pour en ajouter une autre à côté : son formulaire l’indique et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de votre entreprise ou **Perso** (pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine. La configuration se poursuit automatiquement une fois la connexion établie. GitHub, WhatsApp et Codex affichent un code à saisir. Les chats Telegram et Signal affichent un QR code à scanner.

Si la connexion à LinkedIn est bloquée, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** arrête l’ajout. Vous avez quitté avant la fin ? Rouvrez **Connexions**, depuis n’importe quel appareil, et reprenez à la même étape. Une fois la source connectée, votre Machine commence à la lire tout de suite et vous indique l’avancement de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent directement ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les chats Telegram et votre téléphone Android affichent aussi leur code ici.

Si LinkedIn ou X attend encore votre connexion, l’autre source connectée affiche toujours son propre code ou résultat. Appuyez sur **Retour** depuis son formulaire pour reprendre la connexion en attente. Si vous essayez d’ajouter une autre source qui configure aussi la connexion sur votre Machine, vous devrez terminer ou arrêter celle qui est en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter**, sur une source ou dans **Vous attend**, ouvre le même formulaire. Sur votre propre ordinateur, `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle (pour une entreprise que vous indiquez) ou personnelle. Modifiez ce choix sous **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a fait son choix à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le classement est déduit de l’adresse quand elle est explicite : un fournisseur de messagerie comme Gmail ou Outlook.com signifie Perso, le domaine de votre équipe signifie Travail. Une adresse contenant le nom d’une entreprise que vous avez déjà connectée pour le travail, comme acme.io à côté de acme.com, est associée à cette entreprise.

Sinon, la question vous est posée une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si vos e-mails indiquent plus tard le contraire, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez changer ce choix.

## Autorisations

Une source peut récupérer des éléments (qui deviennent des tâches), agir pour vos tâches (lire un document, envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. **Détails** propose une option pour chaque fonction, formulée selon la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Calendar : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Chats : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Docs et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

L’une des options reste toujours activée. Pour tout arrêter, déconnectez la source. Les chats, les applications de tâches et Obsidian ne proposent que la deuxième option : les éléments qu’ils récupèrent sont toujours importés.

Désactivez la première option pour arrêter la synchronisation. Si la deuxième est désactivée, votre Machine ne lit, ne rédige et ne modifie jamais rien dans cette source. Pour Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## Supprimer une connexion

Ouvrez la source, puis **Détails** et **Déconnecter**. La lecture s’arrête, mais les éléments déjà récupérés sont conservés. Sur une Machine hébergée, la déconnexion de Google Meet, Google Tasks, Slack, Zoom, Stripe et Salesforce prend une ou deux minutes. Un compte Google ou Microsoft partagé par plusieurs connexions affiche alors **Déconnecter ↗**, qui ouvre votre page de configuration.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, avec la date. En attendant la confirmation du service, le statut indique En attente et la Machine continue d’essayer. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte figure sous sa catégorie : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Identifiants enregistrés

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de la connexion. Ils apparaissent alors dans **Connexions aux sites**. Si un site déconnecte votre Machine, elle s’y reconnecte en un seul geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime un identifiant.

Un site peut avoir plusieurs comptes, comme **Travail** et **Perso**. **Enregistrer sous** propose d’abord la catégorie de la tâche. **Autre nom…** vous permet de choisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas clair, la boîte de dialogue vous demande une fois lequel utiliser et s’en souvient pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant sa catégorie. Vous pouvez modifier cette catégorie à tout moment. Les identifiants enregistrés avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez une. Une tâche qui utilisait un identifiant vous le redemande si vous changez sa catégorie.

**Importer** permet d’ajouter des identifiants depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine, affiché directement dans la boîte de dialogue, comme lorsque vous sélectionnez **Faire** pour une tâche. Connectez-vous, et votre Machine poursuit les étapes jusqu’à l’exportation. Une ligne indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance la procédure une fois, puis ouvre elle-même ce lien si l’e-mail arrive dans une boîte connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue est agrandie autour du champ de saisie. Si la page ne ressemble pas à ce qui était attendu, les étapes pour terminer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois et le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si `op` de 1Password est connecté sur votre Machine, elle lit les données depuis ce compte (et celles de `lpass` de LastPass également).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les identifiants à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et n’affiche jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Un identifiant enregistré est utilisé uniquement sur son adresse Web : le même site, `https` et le même port. Jamais sur une adresse qui lui ressemble ou sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les éléments reçus : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui indique ce qu’elle lit et ce qu’elle peut envoyer.
