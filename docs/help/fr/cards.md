---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6f74043e9d608e5b
---
Votre Machine lit tout ce qui est nouveau et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou le traitement d’un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum, et votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû d’ici demain. Chaque tâche affiche **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le valider), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine est en train de s’en occuper) ou, pour le briefing d’une réunion ou le récap quotidien, une ligne indiquant qu’il s’agit uniquement d’une lecture, sans action à faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : vos promesses et celles que d’autres vous ont faites. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure à laquelle elles ont été terminées, comme « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche conservée. » **Ouvrir** permet d’y accéder. La recherche retrouve une tâche grâce à son titre ou au destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou dues d’ici demain apparaissent d’abord, puis les questions de votre Fleet, les suivis d’un tableau et le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues d’ici demain apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore clôturée. **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais en retard. Quand un message indique qu’une tâche est terminée, elle se clôt automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se clôt aussi automatiquement. Une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne clôt pas la tâche.

Si un message vient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » Elle identifie la personne par sa propre adresse, jamais par le nom utilisé dans le message. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend encore quelqu’un d’autre, par exemple une révision ou une réponse, indique l’étape en question avec **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la réactive. C’est aussi le cas après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique alors qui doit encore répondre.

Quand une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôt alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche revient avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine vérifie que le résultat correspond à ce qui a été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la clôture que si tout correspond, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie d’un échange est toujours en cours, la tâche revient et en précise la raison.

Si la réponse figure déjà dans une autre tâche, par exemple une réponse à leur envoyer, la tâche en attente se clôt à la place et renvoie vers cette autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y figurait pas au début de l’attente, votre Machine le vérifie de la même manière avant de clôturer la tâche. Elle consulte uniquement la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le lendemain matin. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles apparaissent en premier après quelques jours d’absence. Une nouveauté signifie un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Consulter la tâche ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque en une seule confirmation toutes les tâches de Plus anciennes comme pas nécessaires, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôt, avec **Annuler**. **Garder** la conserve, et elle ne vous le demande plus. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et le nombre affiché sur l’icône de l’application ainsi que le récap du matin cessent de la compter. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut recevoir une tâche avec une prochaine étape précise, jusqu’à trois fois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, une ligne l’indique, avec **Vérifier maintenant** en dessous.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type. Votre téléphone et votre ordinateur appliquent le même filtre. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il comptabilisait, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste sur tous vos appareils jusqu’au prochain récap.

Si aucun récap récent n’est disponible, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche dans votre autre domaine. Les sources qu’elle peut consulter et utiliser pour envoyer des messages sont déplacées avec elle. **Annuler** dans la notification la remet à sa place.

Quand une tâche a besoin de votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous ne touchez pas cette option. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine trouve où elle doit aller. En attendant, elle n’est ni Travail ni Perso et reste privée.

Une tâche peut toujours consulter les messages dont elle provient. Quand elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez classée dans Perso compte comme Perso. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un membre de votre famille qui écrit à votre adresse professionnelle, est classée dans Perso dès le départ.

Le travail qui vous arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) liée au travail, est classé dans Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez une autre méthode.

Une telle tâche Perso répond toujours depuis l’adresse professionnelle à laquelle son e-mail a été envoyé, et n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

Quand au moins deux tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste. Chaque brouillon s’affiche en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Mettre en attente** et **Ignorer**. Sur ordinateur, Entrée envoie ce qui est affiché, `S` met en attente, `→` passe à la tâche suivante et Échap arrête le parcours. L’en-tête indique la durée estimée à votre rythme, par exemple « environ 2 min ».

À la fin, un récap indique ce qui a été envoyé ou clôturé et ce qui est encore en préparation.

Une tâche qui vous pose une question est exclue des deux catégories : elle attend votre réponse, pas que vous touchiez un bouton.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant votre récap du matin. La section Vérifications sous Connexions indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez inactive depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. S’il n’y a aucune tâche ouverte, touchez la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre la section Vérifications sous Connexions. S’il y a des tâches ouvertes, cette option se trouve en haut de la liste sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare ont leur propre rythme.

## Dernière vérification

Après une vérification qui a consulté de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Si une nouvelle tâche est mise en attente jusqu’à un moment plus opportun, comme votre récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message ne nécessitait rien, comme « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a donné qu’une vague. Touchez un élément pour le lire avec le contexte de la conversation.

Les 10 premiers résultats s’affichent. Touchez en dessous pour voir les suivants. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et pour repérer les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme votre récap du matin ou une notification de correctif, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche sa prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet de préciser ce qu’il faut changer : la façon de procéder ou, une fois le brouillon prêt, les modifications à y apporter. Si vous commencez à écrire sans terminer, votre texte vous attendra à votre retour. **Annuler** l’efface.

**Marquer comme fait** indique que la tâche est traitée. Sur ordinateur, le bouton se trouve avec les autres quand ils tiennent sur une ligne. Sur téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question. Dans les autres cas, il se trouve en haut du menu **…**. La tâche disparaît immédiatement de la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser hors de l’écran avec la souris pour le fermer plus tôt. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son domaine Travail ou Perso. Cette information ne s’affiche pas dans la tâche. Elle fait partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour qu’elle soit faite d’une autre façon, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple une mise en attente et sa durée. Si votre Machine n’a pas pu modifier quelque chose, comme une échéance, elle vous le dit.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la réviser](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** réactive une tâche clôturée. Elle revient aussi automatiquement en cas de nouveauté, comme un nouveau message de leur part, mais pas après votre propre réponse. Elle indique alors la date de son retour et s’affiche comme une nouvelle tâche. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les informations de paiement fournies sur la facture. Ce n’est pas le cas des factures payées automatiquement, comme un prélèvement automatique ou une carte enregistrée. Quand un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant que votre paiement a été reçu, la tâche se clôt automatiquement. **Annuler** la réactive pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se clôt automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « Plus nécessaire ». **Annuler** la réactive pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que la tâche est déjà faite, par exemple si la personne a été sollicitée et a répondu oui, la tâche se clôt automatiquement. **Annuler** la réactive pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Si un nouveau message modifie le plan, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et explique pourquoi. **Annuler** la réactive pendant un jour.

Lors de vos premières tâches, un court conseil présente les actions principales : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les personnes et les organisations s’affichent avec leur photo ou leur logo si le Graph en possède un, sinon avec leurs initiales. Si un logo est illisible en petit, par exemple un logo blanc sur fond transparent ou un long nom, l’initiale s’affiche aussi.

Parfois, une ligne discrète indique ce qui est inconnu, comme « Dernier contact par e-mail il y a 12 jours, rien depuis ». Elle s’affiche lorsque le dernier échange est ancien ou sans réponse et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, l’option Connecter à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre, avec une indication de sa conclusion en dessous, comme « Fait : Sam l’a signée mardi ».

Une ligne discrète au-dessus du brouillon indique de quel message il provient, avec le logo du service. Touchez-la pour lire le fil. Le brouillon affiche le logo du service auquel il est destiné, pour voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte de la contribution d’une personne ailleurs, comme la suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « Basé sur le message de Sam dans #ops ». Touchez-la pour lire le message. Cette indication disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) apparaît sous la forme d’une seule conversation, de la plus ancienne à la plus récente : les messages qui précèdent celui concerné par la tâche et les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application. Le message associé à la tâche porte la mention « Cette tâche » et s’affiche dans la conversation. **Afficher les messages précédents** ajoute les messages plus anciens. Les autres messages d’un fil d’e-mails sont repliés au-dessus et en dessous du message concerné.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail** ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les éléments absents de son en-tête, comme les adresses complètes en copie, les destinataires en copie cachée ou une autre adresse de réponse. Si aucun détail ne s’ajoute, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages précédant le début du fil. Le lien d’une tâche vers le message associé l’ouvre également ici, avec **Ouvrir dans Slack** en bas.

**Détails** affiche le nom, le projet et le domaine (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Le titre ouvre le chat. Une tâche terminée reste succincte. Le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. ».

## Créer une tâche vous-même

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, sous **+** sur téléphone ou avec `N`) permet de créer une tâche pour n’importe quoi. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée au bon endroit selon la personne et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date de plus longtemps.

Si vous fermez la fenêtre avant de l’ajouter, le texte et vos choix seront là la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, comme « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône de calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, un e-mail, un message Slack, Teams, WhatsApp, Telegram ou tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit pour s’en occuper. Les fichiers suffisent à eux seuls : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit : touchez-la pour la voir en taille réelle.
