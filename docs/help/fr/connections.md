---
title: Connexions
area: connections
summary: Toutes vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 27c0bd1c6072fdcc
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** sous une ligne de séparation. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source nécessitant votre intervention s’ouvre en premier. Chaque source apparaît sur une ligne : son état (**Connectée**, **En attente de la première synchronisation**, **Reconnexion automatique** ou **Votre aide est nécessaire**) et les dernières données reçues. Touchez-la pour ouvrir sa fiche et consulter les **Détails**.

Une synchronisation échouée, rattrapée par une synchronisation ultérieure, apparaît en gris. Seule une erreur toujours présente lors de la dernière synchronisation s’affiche comme un problème, avec l’heure de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre les lectures habituelles. Il peut lire plus souvent lorsqu’il a davantage de données à récupérer, puis reprend son rythme habituel si plusieurs lectures ne trouvent rien de nouveau.

Les compteurs indiquent tout ce qu’il a récupéré, y compris son [historique](history.md), les données reçues au cours des dernières 24 heures et celles qui n’ont pas encore été vérifiées. Un agenda compte ses événements.

Chaque source porte le nom de son compte, tel que le service l’indique : votre adresse, un profil X, un espace de travail Slack, ou le nom de la personne associée à Signal ou Telegram. Sous le nom, vous voyez d’abord **Travail** ou **Perso**, ainsi que l’adresse ou l’identifiant si le nom ne l’indique pas déjà. Si deux sources du même type ont le même nom, celui-ci précise aussi ce qui les distingue, comme Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne les données qu’elle récupère et, si elle peut effectuer des actions, précise qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune source n’est encore connectée. Les options génériques apparaissent à la fin : **Autre e-mail** sous E-mail, **Lien d’agenda (ICS)** et **Autre agenda** sous Agenda. Exchange Server gère les réunions, il se trouve donc sous Agenda.

Chaque type propose uniquement ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Le dernier élément de chaque type est **Une source manque ? Demandez-la.** Quand le formulaire d’une source est ouvert, seuls le formulaire et **Retour** s’affichent.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison d’ajouter une source. Cette raison est indiquée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs, ou une configuration inachevée. La source reste aussi dans son propre groupe, avec la mention **Suggérée**. Ces données sont comptabilisées sur votre Machine, rien ne la quitte. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : sous **Chat** pour ses chats et sous **Réunions** sous le nom **Réunions Teams** pour les notes de réunion. Les deux utilisent la même connexion Microsoft. Connecter l’une connecte donc l’autre.

La liste indique si vous avez déjà connecté une source, ainsi que le compte associé. Sélectionnez-la pour en ajouter une autre à côté : son formulaire le précise et contient un lien vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso** (les services de messagerie et les agendas ne le demandent que si l’adresse ne suffit pas), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine, et la configuration reprend automatiquement une fois la connexion établie. GitHub, WhatsApp et Codex affichent un code à saisir, tandis que Telegram et Signal affichent un QR code à scanner.

Si la connexion LinkedIn est bloquée, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** arrête l’ajout de la source. Vous avez quitté avant la fin ? Rouvrez **Connexions**, depuis n’importe quel appareil, pour reprendre à la même étape. Une fois la source connectée, votre Machine commence aussitôt à la lire et indique l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent directement ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion correspondant, par exemple **Se connecter avec Google**. Vous revenez alors au formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les chats Telegram et votre téléphone Android affichent aussi leur code ici.

Si LinkedIn ou X attend toujours que vous vous connectiez, l’autre connexion affiche toujours son propre code ou résultat. Appuyez sur **Retour** dans ce formulaire pour reprendre la connexion en attente. Si vous tentez d’ajouter une autre source dont la configuration s’effectue aussi sur votre Machine, celle-ci vous demande de terminer ou d’arrêter la configuration en attente.

Sur votre propre ordinateur, les mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

Appuyer sur **Reconnecter** dans une source ou dans **Vous attend** ouvre le même formulaire. Sur votre propre ordinateur, la commande `assistant connect` fait la même chose dans un terminal.

## Travail ou perso

Chaque source est associée au travail (pour une entreprise que vous indiquez) ou à votre usage personnel. Modifiez ce choix dans **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. La mention **Deviner** signifie que votre Machine a choisi en fonction de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, l’adresse permet de déterminer le type de compte quand c’est possible : une adresse d’un fournisseur de messagerie comme Gmail ou Outlook.com correspond à Perso, et le domaine de votre entreprise à Travail. Sinon, la question s’affiche une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si les e-mails indiquent plus tard l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez modifier ce choix.

## Autorisations

Une source peut récupérer des données (qui deviennent des tâches), effectuer des actions pour vos tâches (lire un document, ou envoyer, répondre ou modifier quelque chose après votre accord), ou les deux. Dans **Détails**, chaque source propose un interrupteur pour chaque autorisation, avec son propre libellé :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Calendar : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Chats : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

Un interrupteur reste toujours activé. Pour arrêter les deux, déconnectez la source. Les chats, les applications de tâches et Obsidian n’ont que le deuxième interrupteur : tout ce qu’ils récupèrent est toujours importé.

Désactivez le premier interrupteur pour arrêter la synchronisation. Désactivez le deuxième pour empêcher votre Machine de lire, de rédiger ou de modifier quoi que ce soit avec cette source. Dans Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. Elle cesse de lire les données. Celles qu’elle a déjà récupérées sont conservées. Sur une Machine hébergée, une source dont la page de configuration gère la connexion (Google, Microsoft, Google Meet, Slack, Zoom, Stripe et Salesforce) affiche **Déconnecter ↗**, qui ouvre cette page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date de suppression. En attendant la confirmation du service, le statut **En attente** s’affiche et la tentative se poursuit. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Connexions enregistrées

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** lors de la connexion. **Connexions aux sites** les répertorie ensuite. Si un site déconnecte votre Machine, celle-ci se reconnecte en un geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** permet d’en supprimer un.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** ouvre la fenêtre depuis le côté associé à la tâche, et **Autre nom…** vous permet de choisir votre propre nom. Une tâche se connecte avec le compte qui lui correspond. Si ce n’est pas clair, une boîte de dialogue vous demande une fois lequel choisir et mémorise votre choix pour cette tâche.

**Connexions aux sites** répertorie chaque site une fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté associé. Vous pouvez le modifier à tout moment dans ce menu. Les connexions enregistrées avant la prise en charge des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Une tâche qui utilisait une connexion vous en demande une nouvelle après que vous avez modifié son côté.

**Importer** permet d’importer des connexions depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation s’ouvre dans le navigateur de votre Machine, directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous, et votre Machine lance l’exportation. Une ligne vous indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe principal. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance l’opération une fois, puis ouvre elle-même le lien lorsque l’e-mail arrive dans une boîte de réception connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, la vue s’agrandit jusqu’au champ où vous devez saisir du texte. Si la page ne correspond pas à ce qui est attendu, les étapes pour terminer manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois, puis le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez-le. Si `op` de 1Password est connecté sur votre Machine, elle importe les données directement depuis là (idem pour `lpass` de LastPass).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’opération terminée.

Cochez ensuite les connexions à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit ni ne lit jamais votre mot de passe principal et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Une connexion enregistrée est utilisée uniquement pour l’adresse web du site correspondant : même site, `https` et même port. Pas pour une adresse qui lui ressemble, ni pour un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine lit les données reçues : les vérifications récentes et ce que chacune a trouvé. Consultez l’article [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui indique les données qu’elle lit et ce qu’elle peut envoyer.
