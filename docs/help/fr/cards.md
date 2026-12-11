---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4e30b1f0ec21e727
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou le traitement d’un problème, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour au maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui arrive à échéance demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne précisant qu’il s’agit simplement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : tâches repliées, sans nouveauté depuis une semaine (voir ci-dessous).
- **En attente des autres** : tâches repliées dont la prochaine étape revient à quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : tâches mises en attente, messages qui [partent plus tard](send-later.md) et tâches sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : vos promesses et celles que les autres vous ont faites. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche maintenue ouverte. » **Ouvrir** vous y conduit. La recherche retrouve une tâche par son titre ou par son destinataire, même dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou à échéance demain ou avant, puis les questions de votre Fleet, les suivis d’un tableau et le reste. Dans chaque groupe, les plus récentes apparaissent d’abord. Une tâche garde sa place pendant que votre Machine la prépare et lorsqu’elle est terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou à échéance demain ou avant apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, comme « PR #3451 fusionnée », mais qu’elle n’est pas encore clôturée. **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais signalées comme en retard. Lorsqu’un message indique qu’elle est terminée, la tâche se clôture automatiquement après un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se clôture aussi automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne clôture pas la tâche.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » Le nom affiché est celui de l’adresse réelle, jamais celui que la personne a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une vérification ou une réponse, indique l’étape sous **En attente de**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après une question que vous avez renvoyée : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique alors qui doit encore répondre.

Si une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôture pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se clôture automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche revient avec **Écrivez une courte relance** dans son chat. Pour modifier les critères de fin, indiquez-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne clôture la tâche que si tout correspond, et indique ce qu’elle a vérifié. S’il y a une différence, si la personne a ignoré votre accord ou si votre partie d’un échange est toujours en cours, la tâche réapparaît et l’indique.

Si la réponse de la personne se trouve déjà dans une autre tâche, par exemple une réponse à son intention, la tâche en attente se clôture à sa place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom sera cité, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, alors qu’il n’y figurait pas lorsque la tâche est passée en attente, il est vérifié de la même manière avant la clôture. Votre Machine lit uniquement la page comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le lendemain matin de l’échéance. Sinon, la tâche revient comme d’habitude, avec « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles apparaissent en premier après quelques jours d’absence. Il n’y a pas de nouveauté si aucun nouveau message n’a été reçu et si vous n’avez rien fait sur la tâche, par exemple envoyer un message dans le chat, la modifier ou la mettre en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Une nouveauté fait revenir la tâche dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une fois la question : **Toujours utile ?** **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve, et elle ne pose plus la question. Sans réponse pendant une autre semaine, elle est repliée dans Revient plus tard, et elle n’est plus comptée sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique, avec **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur appliquent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir en arrière. Une alerte concernant votre Machine elle-même, comme un composant qui ne cesse de redémarrer, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptait, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Appuyez dessus pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou que vous appuyez sur son **×**, il disparaît de tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est toujours en cours, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les sources qu’elle peut lire et les canaux depuis lesquels elle peut envoyer des messages changent avec elle. **Annuler** dans la note permet de la ramener à son domaine d’origine.

Si une tâche a besoin de votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et poursuit son travail. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement une fois son domaine déterminé. En attendant, elle n’est ni Travail ni Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée comme Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises alimentent les tâches de cette entreprise, tandis qu’une tâche concernant votre vie personnelle, par exemple un membre de votre famille qui écrit à votre adresse professionnelle, est classée Perso dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est classé Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche classée Perso de cette façon répond tout de même depuis l’adresse professionnelle qui a reçu l’e-mail, et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Si plusieurs tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste. Chaque brouillon s’affiche en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** remplace les boutons par une zone de texte. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions. Vous pouvez passer à la suivante pendant la réécriture. Quand le nouveau brouillon est prêt, il revient à la fin du parcours avec la mention **Nouveau brouillon**.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le parcours indique le nombre de tâches envoyées ou clôturées, ainsi que celles toujours en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour voir son statut, avec **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, cette ligne se trouve en haut sur ordinateur. Elle ne s’affiche brièvement que pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi poser la question dans un chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent telles quelles. Lorsqu’une nouvelle tâche attend un meilleur moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Appuyez sur la ligne pour voir chaque fil d’e-mail, chat et notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche associée ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a trouvé qu’une vague. Appuyez dessus pour lire le message et le contexte de la conversation.

Les 10 premiers résultats s’affichent. Appuyez en dessous pour voir les autres. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Le décompte porte uniquement sur les e-mails qui vous sont adressés. Vos propres réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou un avis de résolution, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet d’indiquer ce qui doit changer : la façon de faire ou, une fois le brouillon prêt, ce qu’il faut modifier dans celui-ci. Si vous laissez votre texte inachevé, vous le retrouverez à votre retour. **Annuler** le supprime.

**Marquer comme fait** indique que la tâche est terminée. Sur ordinateur, le bouton se trouve avec les autres s’ils tiennent sur une ligne. Sur téléphone, il est visible pour une tâche prête, sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser avec la souris pour le fermer plus vite. Le changement est conservé.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack, ou en assistant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat envoyés aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son domaine Travail ou Perso. Cette information n’apparaît pas sur la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour que la tâche soit faite autrement, indiquez-le dans son **Chat**. Sa réponse mentionne uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si elle n’a pas pu modifier un élément, comme une date d’échéance, elle le précise.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en … ». Votre titre reste inchangé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle revient aussi automatiquement lorsqu’un nouvel événement se produit, comme un nouveau message de la personne, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et apparaît parmi les nouvelles. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore régler vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les informations de paiement indiquées sur la facture. Les factures réglées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur confirme avoir reçu votre règlement, la tâche se clôture automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se clôture automatiquement une fois ce délai passé. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit signalé comme prêt, votre Machine consulte vos conversations récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message reçu par la suite montre que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, elle se clôture automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Si un message plus récent change les plans, par exemple si une fête est déplacée ou une réservation annulée, The Machine met à jour ses tâches automatiquement. Une tâche toujours utile suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire » ; son chat indique « Mis à jour : » et en précise la raison. **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce présente les principales actions : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Lors de votre première journée, un message de bienvenue en haut de Tâches indique qui attend votre réponse depuis le plus longtemps. Le brouillon de cette réponse est préparé en premier pour être prêt dès votre arrivée.

Chaque tâche commence par son titre. La ligne dessous indique les personnes concernées, l’organisation si la tâche la concerne (et non simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de réception. Appuyez sur un nom pour ouvrir la page de la personne dans le Graph.

Les noms et organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales dans le cas contraire. Si un logo est illisible à cette taille, par exemple du texte blanc sur fond transparent ou un logotype horizontal, l’initiale s’affiche à la place.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle s’affiche si le dernier échange date ou est resté sans réponse, et mentionne les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, appuyez sur Connecter à côté pour ouvrir la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la manière dont elle s’est terminée dessous, par exemple « Terminée : Sam l’a signée mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat s’ouvre comme tel, avec un champ de réponse ; un e-mail s’ouvre dans son fil, avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il sera envoyé, pour voir tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une suggestion faite ailleurs, par exemple par un collègue dans Slack, une ligne l’indique, comme « Basé sur le message de Sam dans #ops ». Appuyez dessus pour lire le message. Il disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans une vue, dans un chat ou dans un fil d’e-mail. **Afficher les messages précédents**, ou faites défiler vers le haut, pour afficher les messages plus anciens. Les autres messages d’un e-mail sont repliés au-dessus et en dessous. **Retour à la tâche**, indiqué par une flèche de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, l’e-mail s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. Si rien n’est à ajouter, cette section est absente.

Une réponse dans un fil Slack affiche aussi les messages qui précèdent le début du fil. **Ouvrir dans Slack**, ou le nom de l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (appuyez sur l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui dont vous attendez la suite : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) crée une tâche pour n’importe quel besoin. La création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée selon son sujet et les personnes concernées. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date.

Si vous fermez le formulaire avant de créer la tâche, votre texte et vos choix seront conservés pour la prochaine fois, mais pas les fichiers. **Supprimer** dans le message permet de les effacer.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », aussi dans votre langue. L’icône du calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez joindre jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche, et The Machine les lit lorsqu’elle s’en occupe. Les fichiers suffisent à créer une tâche : elle extrait les informations d’un PDF ou d’un fichier texte. Une photo s’affiche en petit ; appuyez dessus pour l’agrandir.
