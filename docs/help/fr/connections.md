---
title: Connexions
area: connections
summary: Toutes vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: cff69004be616078
---
## Comment ça se passe

L’onglet **Connexions** répertorie vos sources par type, puis affiche **Connexions aux sites** et **Vérifications** sous une ligne. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type contenant une source qui nécessite votre attention s’ouvre en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Votre aide est nécessaire) et les dernières données reçues. Touchez-la pour afficher sa fiche et **Détails**.

Un échec de synchronisation rattrapé par une synchronisation ultérieure apparaît en gris. Seul un échec toujours présent lors de la dernière synchronisation est signalé comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre deux lectures ordinaires. Il peut lire plus rapidement lorsqu’il a davantage de données à récupérer, puis reprend son rythme habituel si plusieurs lectures ne rapportent rien de nouveau. Si son code cesse de fonctionner, par exemple après une mise à jour, seul ce connecteur s’arrête. Sa fiche indique **Son code doit être mis à jour** : demandez à The Machine de le corriger dans le chat, et la lecture reprend automatiquement.

Les compteurs indiquent tout ce qu’il a récupéré, y compris son [historique](history.md), les données reçues au cours des dernières 24 heures et celles qui n’ont pas encore été vérifiées. Pour un agenda, le compteur porte sur les événements.

Chaque source porte le nom de son compte, tel que le service l’affiche : votre adresse, un profil X, un espace de travail Slack, ou le nom de la personne qui utilise Signal ou Telegram. Sous le nom figure d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type portent le même nom, une information permet aussi de les distinguer, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne les données qu’elle récupère et, si elle peut effectuer des actions, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options générales apparaissent en dernier : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server récupère les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement les sources qui lui correspondent. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Chaque type se termine par **Une source manque ? Demandez-la.** Tant que le formulaire d’une source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison de proposer une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs, ou une configuration inachevée. La source reste aussi dans son propre groupe, avec la mention **Suggérée**. Ces données sont comptabilisées sur votre Machine et rien n’en sort. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses conversations et sous **Réunions**, sous le nom **Réunions Teams**, pour les notes de réunion. Les deux utilisent le même compte Microsoft. En connecter un connecte donc aussi l’autre.

Une source déjà connectée est indiquée dans la liste, avec son compte. Sélectionnez-la pour en ajouter une autre à côté : son formulaire le précise et contient un lien vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de votre entreprise ou **Perso** (pour les e-mails et les agendas, le choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine et le processus reprend automatiquement une fois la connexion effectuée. GitHub, WhatsApp et Codex affichent un code à saisir. Pour les conversations Telegram et Signal, un QR code à scanner s’affiche.

Si la connexion à LinkedIn est bloquée, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** arrête l’ajout. Vous avez quitté avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil pour reprendre à la même étape. Une fois la source connectée, votre Machine commence à la lire immédiatement et vous indique l’avancement de la première synchronisation.

Sur une Machine hébergée, les sources qui disposent de leur propre connexion se connectent directement ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, comme **Se connecter avec Google**. Vous revenez ensuite à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les conversations Telegram et votre téléphone Android affichent aussi leur code ici.

Si LinkedIn ou X attend encore que vous vous connectiez, l’autre connexion continue d’afficher son propre code ou résultat. Appuyez sur **Retour** depuis ce formulaire pour reprendre la connexion en attente. Si vous essayez d’ajouter une autre source qui configure elle aussi son accès sur votre Machine, celle-ci vous demande de terminer ou d’arrêter la configuration en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter** sur une source ouvre le même formulaire. Il en va de même pour **Reconnecter** et **Terminer** dans **Vous attend**. Sur votre propre ordinateur, `assistant connect` permet de faire la même chose depuis un terminal.

## Travail ou perso

Chaque source est considérée comme professionnelle (pour une entreprise que vous indiquez) ou personnelle. Modifiez ce paramètre sous **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a déterminé le type à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le type est déduit de l’adresse quand c’est possible : un fournisseur de messagerie comme Gmail ou Outlook.com correspond à **Perso**, et le domaine de votre équipe à **Travail**. Une adresse contenant le nom d’une entreprise que vous avez déjà connectée pour le travail, comme acme.io à côté de acme.com, est associée à cette entreprise.

Sinon, la question vous est posée une seule fois, juste après votre connexion. **Modifier** vous permet de choisir vous-même. Si vos e-mails indiquent ensuite l’autre type, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez le modifier.

## Autorisations

Une source peut récupérer des données (qui deviennent des tâches), agir pour vos tâches (lire un document, envoyer, répondre ou modifier quelque chose après votre accord), ou faire les deux. **Détails** propose une option pour chaque possibilité, formulée selon la source :

- E-mails : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Agenda : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Conversations : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Docs et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

L’une des options reste toujours activée. Pour arrêter les deux, déconnectez la source. Les conversations, les applications de tâches et Obsidian n’ont que la deuxième option : les données qu’elles récupèrent sont toujours importées.

Si la première option est désactivée, la synchronisation s’arrête. Si la deuxième est désactivée, votre Machine ne lit, ne rédige et ne modifie rien avec cette source. Pour Obsidian, **Modifier les notes après votre approbation** est désactivée jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. La lecture s’arrête, mais les données déjà récupérées sont conservées. Sur une Machine hébergée, la déconnexion de Google Meet, Google Tasks, Slack, Zoom, Stripe et Salesforce prend une ou deux minutes. Un compte Google ou Microsoft partagé par plusieurs connexions affiche **Déconnecter ↗**, qui ouvre votre page de configuration.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date. Tant que le service n’a pas confirmé la déconnexion, le statut En attente s’affiche et les tentatives se poursuivent. Un compte Google n’apparaît qu’une seule fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte figure sous son type : un compte Google ou Microsoft sous **E-mail**, et Slack sous **Chat**.

## Connexions enregistrées

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lorsque vous vous connectez. Ils apparaissent ensuite sous **Connexions aux sites**. Si un site déconnecte votre Machine, celle-ci s’y reconnecte d’un seul geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** supprime une connexion enregistrée.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** démarre depuis la tâche elle-même, et **Autre nom…** vous permet de choisir un nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas clair, une boîte de dialogue vous demande une fois lequel choisir et mémorise votre choix pour cette tâche.

**Connexions aux sites** répertorie chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le type de compte. Vous pouvez le modifier à tout moment dans ce menu. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous choisissiez. Une tâche qui a utilisé une connexion vous redemande de choisir si vous modifiez son type.

**Importer** permet d’importer les connexions depuis un gestionnaire de mots de passe. Choisissez une option :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action Faire d’une tâche. Connectez-vous sur cette page. Votre Machine poursuit ensuite l’exportation. Une ligne vous indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien pour confirmer l’exportation : votre Machine lance l’opération une fois, puis ouvre le lien automatiquement si l’e-mail arrive dans une boîte aux lettres connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue s’agrandit jusqu’au champ de saisie. Si la page ne correspond pas à ce qui était attendu, les étapes pour terminer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si `op` de 1Password est connecté sur votre Machine, elle récupère plutôt les données directement depuis celui-ci (et depuis `lpass` de LastPass).
- **Depuis un fichier d’exportation** : un fichier CSV provenant de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les connexions à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais son mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Une connexion enregistrée n’est utilisée que pour sa propre adresse Web : le même site, `https` et le même port. Elle ne fonctionne ni sur un site ressemblant ni sur un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les données reçues : les vérifications récentes et les résultats de chacune. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui indique les données qu’elle lit et ce qu’elle peut envoyer.
