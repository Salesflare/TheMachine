---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4471cfb0ee7f553f
---
Votre Machine lit tous les nouveaux messages et ne crée une tâche que lorsqu’un élément nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou le traitement d’un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour au maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend une action de votre part, en commençant par ce qui est dû d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de terminer l’action), **Vous attend** (une décision ou une réponse est nécessaire avant de continuer ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre vous indique laquelle), **En préparation…** (votre Machine y travaille) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant que vous n’avez qu’à le lire, sans rien faire (**Fait** permet de le retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de leur clôture, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lundi. » Une réponse qui promet seulement d’effectuer le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche conservée. » **Ouvrir** vous y mène. La recherche permet de retrouver une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau et enfin le reste. Dans chaque groupe, les plus récentes s’affichent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Les autres groupes ouverts affichent d’abord les tâches en retard ou dues d’ici demain, puis le reste de la plus récente à la plus ancienne. La barre latérale garde le même ordre.

**Semble fait** signifie que votre Machine considère la tâche comme terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore fermée. **Rouvrir** la remet dans votre liste, et votre Machine en tire des enseignements. Ces tâches ne sont jamais signalées comme en retard. Quand un message l’indique, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme aussi automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne ferme pas la tâche.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » L’expéditeur est affiché avec sa propre adresse, jamais avec le nom qu’il a utilisé. Votre Machine vérifie ce type de message auprès de la personne correspondant à l’adresse que vous connaissez déjà, jamais auprès de son auteur.

Une tâche qui attend toujours une autre personne, par exemple pour une vérification ou une réponse, indique l’étape concernée avec **En attente de**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. Il en va de même après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore répondre.

Quand une tâche concerne un résultat qui doit être fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour changer ce qui compte comme terminé, indiquez-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui a été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent et indique ce qu’elle a vérifié. En cas de différence, si votre accord a été ignoré ou si votre partie de l’échange n’est pas encore terminée, la tâche réapparaît et en indique la raison.

Si le résultat doit apparaître sur une page web publique mentionnée dans les messages, par exemple un article où votre nom figurera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît et qu’il n’y figurait pas au début de l’attente, elle le vérifie de la même manière avant de fermer la tâche. Elle se contente de lire la page, comme le ferait n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une fois de plus le lendemain matin. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifiée » ou « Impossible à ouvrir » et la page correspondante dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles soient prioritaires après quelques jours d’absence. Il n’y a rien de nouveau si aucun nouveau message n’est arrivé et si vous n’avez rien fait sur la tâche, comme envoyer un message dans le chat, la modifier ou la mettre en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une seule confirmation, tout comme **Pas nécessaire** le fait pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine vous demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve, et elle ne vous le demande plus. Sans réponse après une autre semaine, elle est repliée dans Revient plus tard, et elle n’est plus comptée dans le nombre affiché sur l’icône de l’app ni dans le récap du matin. Le fait de l’ouvrir, d’envoyer un message dans le chat, de la modifier, de la mettre en attente ou de recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut recevoir une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, une ligne l’indique, avec **Vérifier maintenant** juste en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur utilisent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il comptait, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou que vous touchez son **×**, il apparaît sur tous vos appareils jusqu’au prochain récap.

Si vous n’avez pas reçu de récap récemment, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou seulement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom de celui-ci sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de changer de projet ou de retirer la tâche du projet. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et depuis lesquels elle peut envoyer des messages sont déplacés avec elle. **Annuler** dans la note permet de la déplacer à nouveau.

Lorsqu’une tâche doit passer dans votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et le travail continue. Sinon, elle affiche **Déplacer vers Travail**, et rien ne change tant que vous n’avez pas touché ce bouton. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès qu’elle trouve le domaine auquel elle appartient. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez étiquetée Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un message de votre famille reçu sur votre adresse professionnelle, est personnelle dès le départ.

Une tâche professionnelle qui arrive sur un compte personnel, par exemple un message d’un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est professionnelle dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche s’affiche et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond toujours depuis l’adresse professionnelle à laquelle son e-mail a été reçu, et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, en affichant chaque brouillon en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Mettre en attente** et **Ignorer**. Sur ordinateur, Entrée envoie ce qui est à l’écran, `S` met en attente, `→` passe la tâche et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

À la fin, le récapitulatif indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

Les tâches qui vous posent une question ne sont pas incluses : elles attendent votre réponse, pas un clic.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Elle vérifie les nouveaux messages dès que 40 messages sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont en pause : les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la section Vérifications indique « En pause pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’app, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiatement.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre Vérifications dans Connexions. Si des tâches sont ouvertes, l’option se trouve en haut de la liste sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare gardent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Cette ligne concerne uniquement cette vérification : les tâches déjà dans votre liste restent en attente. Si une nouvelle tâche attend le bon moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mail, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle aucune tâche n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Si la vérification n’a donné qu’une raison vague, le fil n’en affiche aucune. Touchez un élément pour le lire, avec les messages échangés autour.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir le reste. Un chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme votre récap du matin ou une notification de correctif, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** vous permet d’indiquer ce qu’il faut changer : la manière de procéder ou, une fois le brouillon prêt, ce qu’il faut modifier dedans. Si vous laissez votre demande inachevée, elle vous attendra à votre retour. **Annuler** la supprime.

**Marquer comme fait** signifie que la tâche est traitée. Sur ordinateur, cette option apparaît avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou une tâche qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après avoir touché **Marquer comme fait**, votre Machine associe la tâche à ce que vous avez fait ailleurs : votre propre e-mail ou message de chat aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son domaine Travail ou Perso. Ces éléments ne s’affichent pas dans la tâche. Ils font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour que la tâche soit effectuée autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, comme la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, votre Machine vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez choisir pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat, par exemple : « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle revient aussi automatiquement en cas de nouveauté, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche avec le montant, l’échéance et les modalités de paiement indiquées sur la facture. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne créent pas de tâche. Lorsqu’un e-mail ultérieur indique que la facture a été payée, par exemple si l’expéditeur confirme avoir reçu votre paiement, la tâche se ferme automatiquement. **Annuler** la rétablit pendant un jour.

Une tâche qui n’était utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la rétablit pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lus. Si un message ultérieur montre que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la rétablit pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent change le plan, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit le nouveau plan. Si rien ne reste à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire », son chat indique « Mis à jour : » et la raison, et **Annuler** la rétablit pendant un jour.

Pour vos premières tâches, une courte astuce présente les principales actions : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé tant que vous n’avez pas appuyé sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou que vous appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend le plus longtemps votre réponse. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation lorsqu’il y en a une (pas uniquement parce qu’une personne y travaille), le projet, Travail ou Perso et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et organisations sont accompagnés de leur photo ou de leur logo si le Graph en possède un, ou de leurs initiales dans le cas contraire. Un logo difficile à lire dans une petite taille, par exemple du texte blanc sur fond transparent ou un mot-symbole très large, est remplacé par l’initiale.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, rien depuis ». Elle s’affiche lorsque le dernier échange avec la personne remonte à longtemps ou est resté sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de deviner.

Lorsqu’un canal non connecté est indiqué, touchez **Connecter** à côté pour ouvrir la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée garde son titre, avec la manière dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Touchez-la pour lire le fil. Le brouillon affiche le logo de sa destination, pour vous permettre de voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une intervention d’une autre personne, comme une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « Basé sur le message de Sam dans #ops ». Touchez-la pour lire le message. Cette indication disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche sous la forme d’une seule conversation, du plus ancien au plus récent : les messages qui précèdent celui auquel la tâche se rapporte, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app. Le message lié à la tâche porte la mention « Cette tâche » et s’ouvre à l’écran. **Afficher les messages précédents** ajoute les messages plus anciens. Un e-mail affiche le reste du fil sous forme repliée au-dessus et en dessous.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail** ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, l’e-mail s’ouvre dans l’app Gmail si elle est installée.

La section **Détails** d’un e-mail affiche uniquement les informations absentes de son en-tête, comme les adresses complètes en copie, les adresses en copie cachée ou une adresse de réponse différente. Elle n’apparaît pas s’il n’y a rien à ajouter.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. Le lien d’une tâche vers le message concerné l’ouvre également ici, avec **Ouvrir dans Slack** en bas.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche indiquant « En attente de » contient un lien vers votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) ajoute une tâche pour n’importe quel élément. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée là où elle doit être, selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date de longtemps.

Fermez la tâche avant de l’ajouter pour retrouver votre texte et vos choix la prochaine fois ; les fichiers ne sont pas conservés. **Supprimer** dans le message permet de les retirer.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des raccourcis et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel The Machine a accès. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers suffisent à eux seuls : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit format. Touchez-la pour l’agrandir.
