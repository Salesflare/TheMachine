---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2ddc97b38d5ebec8
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement lorsqu’un élément nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut de la liste, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, avec d’abord ce qui est dû pour demain au plus tard. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seul pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne précisant qu’il s’agit uniquement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine, repliées plus bas.
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre, repliées plus bas.
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et ceux qui n’ont pas reçu de réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : les promesses que vous avez faites et celles que d’autres vous ont faites. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui promet seulement d’effectuer le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous y mène. La recherche permet de retrouver une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord ce qui est en retard ou dû pour demain au plus tard, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues pour demain au plus tard s’affichent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’a pas encore été clôturée. **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais en retard. Si cette mention apparaît dans un message, la tâche se clôture automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se clôture aussi automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne clôture pas la tâche.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une relecture ou une réponse, indique l’étape en question sous **En attente de**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après que vous avez posé une question en retour : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin une fois l’échéance passée. Elle précise alors qui doit encore répondre.

Lorsqu’une tâche porte sur un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôture pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôture alors automatiquement, avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui est considéré comme terminé, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne clôture la tâche que si les éléments concordent, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie d’un échange est toujours en cours, la tâche réapparaît et en précise la raison.

Lorsque la réponse se trouve déjà dans une autre tâche, par exemple une réponse à votre message, la tâche en attente se clôture à la place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, alors qu’il n’y figurait pas au début de l’attente, votre Machine le vérifie de la même façon avant de clôturer la tâche. Elle ne fait que consulter la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance est encore à venir, votre Machine consulte la page une nouvelle fois le lendemain matin. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifiée » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les nouvelles tâches s’affichent en premier après quelques jours d’absence. Il n’y a pas de nouveauté lorsqu’aucun nouveau message n’a été reçu et que vous n’avez rien fait sur la tâche, comme écrire dans le chat, la modifier ou la mettre en attente. La consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme inutiles toutes les tâches de Plus anciennes après une seule confirmation. **Pas nécessaire** permet de le faire une par une, avec **Annuler**. Toute nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve, et la question ne sera plus posée. Si vous ne répondez pas pendant une semaine de plus, la tâche est repliée dans Revient plus tard, et elle n’est plus comptée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, écrire dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut donner lieu à une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Lorsque rien ne nécessite votre attention, votre Machine fait une pause et laisse la liste vide. Pendant une vérification, elle se réactive et vous le signale. Si une vérification a échoué ou tarde, une ligne l’indique, avec **Vérifier maintenant** juste en dessous.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type. Votre téléphone et votre ordinateur gardent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la vue précédente. Une alerte concernant votre Machine elle-même, comme un élément qui redémarre sans cesse, n’est ni Travail ni Perso et n’apparaît que sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptait, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois que vous l’avez ouvert ou que vous avez touché son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou pour la seule catégorie sélectionnée.

Une tâche liée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** permet de déplacer une tâche vers votre autre domaine. Les éléments auxquels votre Machine peut accéder pour lire et envoyer des messages sont déplacés avec elle. **Annuler** sur la note permet de la remettre à sa place.

Lorsqu’une tâche nécessite votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et se poursuit. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous ne touchez pas cette option. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine trouve où elle appartient. En attendant, elle n’est attribuée ni à Travail ni à Perso, et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez définie comme Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises alimentent les tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est considérée comme personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est considéré comme professionnel dès le départ.

Une tâche que vous avez déplacée ou créée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, mais pas où la réponse est envoyée : elle part toujours dans la conversation concernée, même après un déplacement, à moins que vous ne choisissiez une autre méthode.

Une tâche personnelle de ce type répond toujours depuis l’adresse professionnelle qui a reçu son e-mail, et n’apparaît jamais dans un Fleet ni dans le Graph d’équipe.

Si vous avez au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste. Chaque brouillon s’affiche en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

Fait marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie ce qui est à l’écran, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

À la fin, un récap indique ce qui a été envoyé ou clôturé, et ce qui est toujours en préparation.

Les tâches qui vous posent une question sont exclues des deux vues : elles attendent votre réponse, pas que vous touchiez un bouton.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications s’interrompent. Les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la section Vérifications indique « En pause pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte toutes les sources immédiatement. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher son état et **Détails**, qui ouvre la section Vérifications sous Connexions. S’il y a des tâches ouvertes, l’option se trouve tout en haut sur ordinateur. Une courte ligne y apparaît uniquement pendant une vérification, ou si l’une d’elles a échoué ou prend du retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare gardent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé parmi toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Si une nouvelle tâche attend un moment plus opportun, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’a rien donné, comme « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’a fourni qu’une réponse vague. Touchez un élément pour le lire avec son contexte.

Les 10 premiers éléments s’affichent, puis une action en dessous permet de voir la suite. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou un avis de réparation, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme les autres.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet d’indiquer ce qui doit changer : la façon de procéder ou, une fois le brouillon prêt, les changements à y apporter. Si vous commencez à écrire sans finir, votre texte vous attend à votre retour. **Annuler** l’efface.

**Marquer comme fait** indique que la tâche est réglée. Sur ordinateur, le bouton apparaît avec les autres si tous tiennent sur une seule ligne. Sur téléphone, il est visible pour une tâche prête sans brouillon ou pour une tâche qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Faites glisser le message pour le faire disparaître, ou faites-le glisser hors de l’écran avec la souris, pour le fermer plus vite. Le changement est conservé.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant un jour après avoir touché **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat adressés aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes du domaine Travail ou Perso de la tâche. Ces éléments ne s’affichent pas dans la tâche. Ils font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour que la tâche soit effectuée autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme une mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse le précise.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la relire](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle réapparaît aussi automatiquement lorsqu’un nouvel élément se produit, comme un nouveau message de la personne concernée, mais pas lorsque vous répondez vous-même. La tâche indique alors quand elle est revenue et apparaît comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore régler vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les modalités de paiement précisées sur la facture. Les factures déjà réglées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur confirme l’avoir reçu, la tâche se clôture automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure définie, comme une confirmation à envoyer avant une réunion, se clôture automatiquement une fois ce délai passé. Elle est déplacée dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine consulte vos chats récents avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se clôture automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche le message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête est déplacée ou une réservation annulée, The Machine met à jour elle-même ses tâches. Une tâche toujours utile suit le nouveau plan. Si rien ne reste à faire, elle est déplacée dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et en donne la raison. **Annuler** la fait réapparaître pendant un jour.

Lors de vos premières tâches, un court conseil présente les principales actions : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé avant d’appuyer sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou que vous appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne dessous indique de qui il s’agit, l’organisation si la tâche la concerne, et non simplement parce qu’une personne y travaille, le projet, Travail ou Perso, ainsi que la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales dans le cas contraire. Si le logo est difficile à lire en petit, par exemple s’il est blanc sur fond transparent ou s’il s’agit d’un long nom, les initiales s’affichent aussi.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis. » Elle apparaît lorsque le dernier échange est ancien ou sans réponse, et mentionne les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, **Connecter** à côté de son nom ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la manière dont elle s’est achevée juste en dessous, par exemple « Fait : Sam l’a signée mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient et affiche le logo du service concerné. Touchez-la pour lire le fil. Le brouillon affiche le logo du service auquel il est destiné. Vous voyez ainsi tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsque le brouillon s’appuie sur l’avis d’une personne donné ailleurs, comme une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche sous la forme d’une conversation, dans l’ordre chronologique : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application. Le message associé à la tâche porte la mention « Cette tâche » et s’affiche à l’écran. **Afficher les messages précédents** permet d’ajouter les messages plus anciens. Dans un fil d’e-mails, les autres messages sont repliés au-dessus et en dessous.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses apparaissent sous forme de liens, jamais sous forme de texte brut `<mailto:…>`.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

La section **Détails** d’un e-mail affiche uniquement les informations absentes de son en-tête, comme les adresses Cc complètes, les adresses Bcc ou une autre adresse de réponse. Si aucune information ne s’y ajoute, la section est vide.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. Le lien d’une tâche vers son propre message l’ouvre également ici, avec **Ouvrir dans Slack** dans son menu **⋮**.

**Détails** affiche son nom, son projet et son domaine (touchez un élément pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne concernée, celui qui est en attente : « E-mail à Pat · mar. ».

## Créer une tâche soi-même

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée là où elle doit l’être, selon la personne et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant d’ajouter la tâche, votre texte et vos choix seront conservés pour votre prochaine visite, mais pas les fichiers. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel The Machine a accès. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers suffisent à eux seuls : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de vignette. Touchez-la pour l’agrandir.
