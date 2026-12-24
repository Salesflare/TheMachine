---
title: Connexions
area: connections
summary: Vos sources au même endroit : leur état, comment en ajouter une ou en déconnecter une.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b2b3c51a78abf999
---
## Leur état

L’onglet **Connexions** répertorie vos sources par type, avec **Connexions aux sites** et **Vérifications** sous une ligne de séparation. Sur un téléphone, touchez un type pour l’ouvrir, puis **Connexions** pour revenir en arrière. Le type qui contient une source qui attend votre intervention s’affiche en premier. Chaque source apparaît sur une ligne : son état (Connectée, En attente de la première synchronisation, Reconnexion automatique ou Besoin de votre aide) et les derniers éléments reçus. Touchez-la pour afficher sa fiche et **Détails**.

Un échec de synchronisation rattrapé par une synchronisation ultérieure apparaît en gris. Seul un échec encore le plus récent est signalé comme un problème, avec la date de la prochaine tentative.

Un connecteur créé par votre Machine attend au moins une minute entre les lectures habituelles. Il peut lire plus rapidement s’il a davantage de données à récupérer, puis reprend son rythme normal si plusieurs lectures ne trouvent rien de nouveau. Si son code cesse de fonctionner, par exemple après une mise à jour, seul ce connecteur s’arrête. Sa fiche indique **Son code doit être mis à jour**. Demandez à The Machine de le corriger dans le chat : la lecture reprendra automatiquement.

Ses compteurs indiquent tout ce qu’il a récupéré, y compris son [historique](history.md), les éléments reçus au cours des dernières 24 heures et ceux qui n’ont pas encore été vérifiés. Pour un agenda, ils comptent les événements.

Chaque source porte le nom de son compte, comme le nom du service : votre adresse, un profil X, un espace de travail Slack ou le nom de la personne dont provient le compte Signal ou Telegram. Sous le nom, vous voyez d’abord **Travail** ou **Perso**, puis l’adresse ou l’identifiant si le nom ne le précise pas déjà. Si deux sources du même type ont le même nom, leur nom indique aussi ce qui les différencie, par exemple Slack ou X, ou l’adresse de l’espace de travail.

Chaque source indique aussi en une ligne ce qu’elle récupère et, si elle peut agir, qu’elle ne le fait qu’après que vous avez appuyé sur **Envoyer** ou donné votre accord.

## En ajouter une

Ouvrez un type (**E-mail**, **Agenda**, **Chat**, **Réunions**, **Documents et fichiers**, **Clients**, **Projets et tâches**, **Code**, **Statistiques**, **Autres**), puis choisissez une source sous **En ajouter un autre**, ou sous la liste si aucune n’est encore connectée. Les sources génériques apparaissent en dernier : **Autre e-mail** dans E-mail, **Lien d’agenda (ICS)** et **Autre agenda** dans Agenda. Exchange Server permet de lire les réunions : il se trouve donc dans Agenda.

Chaque type propose uniquement ses propres sources. Sur une Machine hébergée, **E-mail** propose aussi **Connecter Google**, **Connecter Microsoft** et **Connecter un autre e-mail**. Le dernier élément de chaque type est **Source manquante ? Demandez son ajout.** Tant que le formulaire d’une source est ouvert, seuls le formulaire et **Retour** sont affichés.

**Suggéré pour vous** apparaît en haut de **Connexions** lorsque votre Machine détecte une raison de vous proposer une source. Cette raison est résumée en une ligne : des e-mails de Stripe, des réunions Zoom dans votre agenda, des messages contenant des liens vers Google Docs ou une configuration inachevée. La source reste aussi dans son propre groupe, où elle porte la mention **Suggérée**. Ces suggestions sont calculées sur votre Machine : aucune donnée ne la quitte. Une source connectée n’est jamais suggérée.

Microsoft Teams apparaît deux fois : dans **Chat** pour ses conversations et dans **Réunions** sous **Réunions Teams** pour les comptes rendus de réunion. Les deux utilisent la même connexion Microsoft. En connecter une connecte donc l’autre.

Une source déjà connectée est indiquée dans la liste avec son compte. Sélectionnez-la pour en ajouter une autre à côté : son formulaire le précise et renvoie vers celle que vous avez déjà.

Renseignez les informations demandées (une clé, une adresse), choisissez **Travail** avec le nom de l’entreprise ou **Perso** (pour les e-mails et les agendas, ce choix n’est demandé que si l’adresse ne permet pas de le déterminer), puis appuyez sur **Connecter**. Pour un site comme LinkedIn ou X, la page de connexion s’ouvre dans le navigateur de votre Machine. La configuration reprend automatiquement une fois la connexion effectuée. GitHub, WhatsApp et Codex affichent un code à saisir. Pour les chats Telegram et Signal, un QR code s’affiche pour être scanné.

Si la connexion à LinkedIn reste bloquée, choisissez **Utiliser le navigateur de votre Machine** pour reprendre là où vous en étiez.

**Annuler** interrompt l’ajout. Vous avez quitté la page avant la fin ? Rouvrez **Connexions** sur n’importe quel appareil : vous reprendrez à l’étape en cours. Une fois la source connectée, votre Machine commence aussitôt à la lire et vous indique l’état de sa première synchronisation.

Sur une Machine hébergée, les sources qui ont leur propre connexion se connectent directement ici : Google, Microsoft (Outlook, OneDrive et Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce et Trello.

Choisissez **Travail** ou **Perso**, puis appuyez sur le bouton de connexion, par exemple **Se connecter avec Google**. Vous revenez à ce formulaire, qui indique le résultat. GitHub, WhatsApp, Codex, les chats Telegram et votre téléphone Android affichent aussi leur code ici.

Si LinkedIn ou X attend encore votre connexion, l’autre source continue d’afficher son propre code ou résultat. Dans le formulaire de cette source, appuyez sur **Retour** pour reprendre la connexion en attente. Si vous tentez d’ajouter une autre source qui lance aussi sa configuration sur votre Machine, vous devrez terminer ou arrêter celle qui est en attente.

Sur votre propre ordinateur, ces mêmes sources se connectent une fois votre Machine associée à votre compte : appuyez sur **Associer cette Machine** la première fois. Certaines proposent aussi une autre méthode, comme votre propre application ou une clé.

**Reconnecter** sur une source ouvre le même formulaire. **Reconnecter** et **Terminer** dans **Vous attend** font de même. Sur votre propre ordinateur, `assistant connect` permet de faire la même chose dans un terminal.

## Travail ou perso

Chaque source est classée comme professionnelle (pour une entreprise que vous nommez) ou personnelle. Modifiez ce choix dans **Détails** : le menu répertorie chacune de vos entreprises, **Perso** et **Travail, autre entreprise…**. **Déduit** signifie que votre Machine a fait son choix à partir de l’adresse. Les tâches professionnelles attendent vos jours de travail.

Pour les e-mails et les agendas Google et Microsoft, le choix est déterminé par l’adresse quand c’est évident : une adresse chez un fournisseur de messagerie comme Gmail ou Outlook.com est personnelle, et le domaine de votre équipe indique un usage professionnel. Une adresse qui reprend le nom d’une entreprise que vous avez déjà connectée pour le travail, comme acme.io à côté de acme.com, est associée à cette entreprise.

Sinon, la question vous est posée une fois, juste après la connexion. **Modifier** vous permet de choisir vous-même. Si les e-mails indiquent plus tard l’autre option, la tâche **Tirez le meilleur de The Machine** vous demande une fois si vous souhaitez la modifier.

## Autorisations

Une source peut récupérer des données (qui deviennent des tâches), effectuer des actions pour vos tâches (lire un document, envoyer ou modifier quelque chose après votre accord), ou faire les deux. **Détails** contient un interrupteur pour chaque autorisation, formulée selon la source :

- E-mail : **Lire les e-mails** et **Envoyer les e-mails après votre approbation**.
- Google Agenda : **Lire les événements** et **Ajouter et modifier les événements après votre approbation**.
- Chats : **Envoyer les messages après votre approbation**. Intercom : **Envoyer les réponses après votre approbation**.
- Documents et Notion : **Lire les commentaires et les partages** (Notion : **Lire les pages et les commentaires**) et **Ouvrir des documents et apporter les modifications que vous approuvez** (Notion : **Ouvrir des pages et apporter les modifications que vous approuvez**).
- Linear : **Lire les tickets** et **Ajouter et mettre à jour les tickets après votre approbation**.
- Todoist, TickTick, Microsoft To Do et Google Tasks : **Ajouter et clôturer des tâches**.
- Obsidian : **Modifier les notes après votre approbation**.

Un interrupteur reste toujours activé : pour arrêter les deux types d’action, déconnectez la source. Un chat, une application de tâches et Obsidian n’ont que le deuxième interrupteur : les données qu’ils récupèrent sont toujours importées.

Si le premier interrupteur est désactivé, la synchronisation s’arrête. Si le deuxième est désactivé, votre Machine ne lit, ne rédige et ne modifie jamais rien dans cette source. Pour Obsidian, **Modifier les notes après votre approbation** est désactivé jusqu’à ce que vous l’activiez.

## En supprimer une

Ouvrez la source, puis **Détails** et **Déconnecter**. La lecture s’arrête, mais les données déjà récupérées sont conservées.

Sur une Machine hébergée, la déconnexion de Google Meet, Google Tasks, Slack, Zoom, Stripe et Salesforce prend une minute ou deux. Un compte Google ou Microsoft utilisé par plusieurs connexions affiche alors **Déconnecter ↗**, qui ouvre la page de configuration. Google Docs, Microsoft OneDrive, Teams et To Do affichent **Retirer ↗**, qui ouvre la ligne correspondante sur leur propre page.

**Déconnecté récemment** répertorie les comptes Google, Microsoft, Zoom, Slack, Stripe et Salesforce que vous avez supprimés au cours des 30 derniers jours, ainsi que la date de suppression. Tant que le service n’a pas confirmé la suppression, le statut indique En attente et la Machine réessaie. Un compte Google n’apparaît qu’une fois, même si Google Meet ou Docs avait sa propre connexion. Chaque compte apparaît sous son propre type : un compte Google ou Microsoft sous **E-mail**, Slack sous **Chat**.

## Connexions enregistrées

Pour les sites comme LinkedIn ou X, cochez **Enregistrer pour la prochaine fois** au moment de vous connecter. Le site apparaît alors dans **Connexions aux sites**. Si le site déconnecte votre Machine, vous pouvez vous reconnecter d’un seul geste. Les mots de passe restent chiffrés sur votre Machine. **Oublier** permet de supprimer une connexion enregistrée.

Un site peut avoir plusieurs comptes, par exemple **Travail** et **Perso**. **Enregistrer sous** utilise par défaut le côté correspondant à la tâche. **Autre nom…** vous permet de choisir un nom. Une tâche utilise le compte qui lui correspond. Si ce n’est pas clair, une boîte de dialogue vous demande une fois lequel utiliser et mémorise ce choix pour cette tâche.

**Connexions aux sites** affiche chaque site une seule fois, avec ses comptes en dessous : le nom d’utilisateur et un menu indiquant le côté. Vous pouvez le modifier à tout moment dans ce menu. Les connexions enregistrées avant l’ajout des comptes affichent **Travail ou perso ?** jusqu’à ce que vous en choisissiez un. Si vous modifiez le côté d’une connexion, une tâche qui l’utilisait vous redemande lequel choisir.

**Importer** permet d’importer des connexions depuis un gestionnaire de mots de passe. Choisissez-en un :

- **LastPass**, **Bitwarden** ou **Gestionnaire de mots de passe de Google** : la page d’exportation du service s’ouvre dans le navigateur de votre Machine, affiché directement dans la boîte de dialogue, comme pour l’action **Faire** d’une tâche. Connectez-vous sur cette page. Votre Machine poursuit ensuite l’exportation. Une ligne vous indique ce qu’il vous reste à faire, par exemple saisir votre mot de passe maître. LastPass envoie un lien par e-mail pour confirmer l’exportation : votre Machine lance l’exportation une fois, puis ouvre le lien automatiquement si l’e-mail arrive dans une boîte de réception connectée dans les 10 minutes. Sinon, elle vous demande de confirmer et de relancer l’exportation. Sur un téléphone, l’affichage zoome sur le champ de saisie. Si la page ne correspond pas à ce qui était prévu, les étapes à suivre manuellement s’affichent à la place. Votre Machine récupère le fichier, le lit une fois et le supprime.
- **1Password** : exportez un fichier CSV depuis l’application 1Password sur un ordinateur, puis sélectionnez ce fichier. Si la session 1Password dans `op` est ouverte sur votre Machine, elle récupère les données directement depuis là (c’est aussi le cas de `lpass` de LastPass).
- **Depuis un fichier d’exportation** : un fichier CSV de 1Password, LastPass, Bitwarden ou Chrome. Supprimez-le une fois l’importation terminée.

Cochez ensuite les connexions à conserver. Votre Machine ne se connecte jamais à votre gestionnaire de mots de passe à votre place, ne saisit et ne lit jamais son mot de passe maître et ne montre jamais la page à l’assistante : vous saisissez vous-même le mot de passe sur la page.

Une connexion enregistrée ne s’utilise que pour l’adresse Web correspondante : le même site, `https` et le même port. Pas pour une adresse qui lui ressemble ni pour un autre sous-domaine.

## Vérifications

**Vérifications** indique comment votre Machine traite les données reçues : les vérifications récentes et ce que chacune a trouvé. Consultez [Aucune nouvelle tâche](reviews-paused.md).

Chaque connexion a son propre article dans cette section, qui décrit ce qu’elle lit et ce qu’elle peut envoyer.
