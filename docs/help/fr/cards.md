---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 535edd221e88a5a2
---
Votre Machine lit chaque nouvel élément et ne crée une tâche que si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support que votre équipe gère ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où se trouvent les tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, la dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou la résolution d’un problème, s’est déroulée pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum, et votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû au plus tard demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le finaliser), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seul pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le briefing d’une réunion ou le récap quotidien, une ligne indiquant qu’il n’y a rien à faire et qu’il suffit de lire (**Fait** permet de fermer la tâche).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et ceux pour lesquels vous n’avez pas répondu à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : celles que vous avez faites et celles que d’autres vous ont faites. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de clôture, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois comporter une courte note sur un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes habituelles n’ont pas de note. Votre Machine utilise les sources liées au domaine de la tâche et exclut celles qui sont privées.

Après votre envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui ne fait que promettre le travail, comme « Je vous l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous y mène. La recherche permet de trouver une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues au plus tard demain, puis les questions de votre Fleet, ensuite les suivis d’un tableau, puis le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues au plus tard demain apparaissent d’abord, puis les autres, des plus récentes aux plus anciennes. La barre latérale conserve le même ordre.

Juste après les tâches bientôt dues viennent celles qui comptent le plus. Celles qui perdent leur intérêt apparaissent en dernier. Votre Machine évalue leur importance à partir de ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le risque qu’une attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe avant les autres tâches qui ne sont pas bientôt dues. La mention **Contribue à :** et l’objectif s’affichent en dessous.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche reste ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous choisissiez **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne ferme pas la tâche.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne correspondant à l’adresse que vous connaissez déjà, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une relecture ou une réponse, indique l’étape concernée sous **En attente de :**. Elle reste dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après que vous avez posé une question en retour : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore répondre.

Lorsqu’une tâche porte sur un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’affiche sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message indique que le résultat est obtenu. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche revient avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui est considéré comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui avait été convenu dans la conversation, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie de l’échange est encore en attente, la tâche réapparaît et précise pourquoi.

Si la réponse de l’autre personne figure déjà sur une autre tâche, par exemple une réponse qui lui est adressée, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article où votre nom figurera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y figurait pas au début de l’attente, votre Machine le vérifie de la même manière avant de fermer la tâche. Elle se contente de consulter la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat ne figure pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le lendemain matin de l’échéance. Sinon, la tâche revient comme auparavant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes apparaissent en premier après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu aucun nouveau message ni aucune action de votre part sur la tâche, comme un message de chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, bientôt dues et celles dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent avec l’attente, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Tout nouvel élément sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une seule fois la question **Toujours utile ?**. **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne réapparaît plus. Sans réponse pendant une autre semaine, elle est repliée dans Revient plus tard, et son nombre n’est plus comptabilisé sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet sans activité et sans tâche ouverte peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine reste en veille et la liste est vide. Pendant une vérification, elle se réveille et vous l’indique. Si une vérification a échoué ou a du retard, une ligne le signale avec **Vérifier maintenant** en dessous.

**Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’une catégorie. Le choix est le même sur votre téléphone et votre ordinateur. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’affichage complet. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et ne s’affiche que sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre catégorie : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et son contenu, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire le récap, puis **Copier** pour le coller où vous voulez. Une fois le récap ouvert ou son **×** touché, il reste sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est toujours en cours, pour Travail et Perso, ou uniquement pour la catégorie sélectionnée.

Une tâche liée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et envoyer changent avec elle. **Annuler** dans le message la remet à sa place.

Lorsqu’une tâche doit passer dans votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée et se poursuit automatiquement. Sinon, elle affiche **Déplacer vers Travail** et rien ne change avant que vous la touchiez. Une tâche que vous avez créée sans choisir Travail ou Perso est déplacée automatiquement une fois que son domaine est déterminé. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez étiquetée Perso est considérée comme personnelle. Les e-mails de vos autres entreprises sont associés aux tâches de l’entreprise concernée. Une tâche concernant votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Le travail qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) liée au travail, est professionnel dès le départ.

Une tâche que vous avez vous-même déplacée ou classée reste toujours à l’endroit choisi. Travail ou Perso détermine où elle s’affiche et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé, et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque vous avez au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique la durée estimée à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** remplace les boutons par un champ de saisie. Ctrl+Entrée (⌘Entrée sur Mac) envoie le texte saisi et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Entrée permet de passer à la suivante pendant la réécriture. Lorsque le nouveau brouillon est prêt, la tâche réapparaît à la fin du parcours, sous **Nouveau brouillon**.

Si une modification est suggérée sous le champ, touchez-la pour la demander directement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de répondre. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récapitulatif indique ce qui a été envoyé ou fermé, ainsi que ce qui est toujours en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les nouveaux éléments dès que 40 messages sont en attente ou que le message le plus ancien d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la ligne des vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher avec **Détails**, qui ouvre les vérifications sous Connexions. Si des tâches sont ouvertes, cette option apparaît en haut sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou en cas d’échec ou de retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qui a été trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est mise en attente jusqu’à un moment plus adapté, par exemple jusqu’au récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain, 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification, avec l’icône de sa source : son auteur, son objet ou les premiers mots, et la tâche créée ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison lorsque la vérification n’en a fourni qu’une vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent, puis touchez en dessous pour voir le reste. Un nombre après un nom, comme (3), indique combien de nouveaux messages ce chat contient. Une notification Android concernant un message déjà affiché ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour donner du contexte et suivre les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme votre récap du matin ou un avis de correction, ne sont jamais lus ni affichés. Les e-mails liés à la facturation, à votre essai ou à une invitation sont lus normalement.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Lorsqu’une tâche est liée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met aussi la conversation en attente. Marquer comme fait la dernière tâche ouverte marque la conversation comme terminée. Rouvrir la tâche ou la sortir de l’attente fait réapparaître la conversation.

**Demander des modifications** vous permet d’indiquer ce qui doit changer : la façon de faire ou, une fois le brouillon prêt, les changements à y apporter. Si vous laissez votre texte inachevé, il vous attendra à votre retour. **Annuler** le supprime.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le deuxième brouillon ou garder le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur ordinateur, cette option apparaît avec les autres boutons lorsqu’il y a assez de place sur une ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche disparaît immédiatement de la liste, avec **Annuler** dans le message. Faites glisser le message pour le fermer ou faites-le glisser hors de l’écran avec la souris pour le fermer plus vite. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat adressé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son domaine Travail ou Perso. Cette information ne s’affiche pas dans la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour que la tâche soit faite autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple une mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, votre Machine vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la relire](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom**, sous **Détails**, pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle revient aussi automatiquement lorsqu’un nouvel élément arrive, comme un nouveau message de la personne, mais pas après votre propre réponse. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les informations de paiement figurant sur la facture. Ce n’est pas le cas des factures payées automatiquement, comme un prélèvement automatique ou une carte enregistrée. Lorsqu’un e-mail ultérieur indique que la facture a été payée, par exemple si l’expéditeur confirme la réception de votre paiement, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à un moment précis, comme une confirmation à envoyer avant une réunion, se ferme automatiquement après ce moment. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que c’est déjà fait, par exemple si la demande a été faite et acceptée, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente et affiche : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un nouveau message modifie le programme, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met elle-même à jour ses tâches. Une tâche toujours pertinente suit le nouveau programme. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et précise pourquoi. **Annuler** la fait réapparaître pendant un jour.

Lors de vos premières tâches, une courte astuce présente les actions clés : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Une astuce disparaît définitivement après que vous avez utilisé son bouton ou appuyé sur ×.

Le premier jour, un message de bienvenue apparaît en haut de la page Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, leur organisation si la tâche porte sur celle-ci, et non simplement parce qu’une personne y travaille, le projet, Travail ou Perso, et la date d’arrivée. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales dans le cas contraire. Si un logo est illisible à cette taille, par exemple du texte blanc sur un fond transparent ou un long nom, les initiales s’affichent aussi.

Une ligne discrète indique parfois les informations manquantes, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît lorsque le dernier échange est ancien ou sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine préfère indiquer ce qu’elle ne sait pas plutôt que de deviner.

Lorsqu’un canal non connecté est mentionné, **Connecter** à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine et affiche le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, avec le champ de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination. Vous voyez ainsi tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsque le brouillon est basé sur une contribution reçue ailleurs, par exemple une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « Basé sur le message de Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne au plus récent : les messages qui précèdent celui concerné par la tâche, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans le volet d’affichage, un chat ou un fil d’e-mails. **Afficher les messages précédents**, ou le défilement vers le haut, ajoute les messages plus anciens. Un e-mail affiche le reste de son fil, replié au-dessus et en dessous. **Retour à la tâche**, dans le menu **⋮** et signalé par une flèche de retour, ferme le message et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers sur la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent sous forme de liens, jamais comme du texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images chargent encore.

Voir [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail auquel il a été envoyé. Sur Android, l’application Gmail s’ouvre si elle est installée.

Les **Détails** d’un e-mail n’affichent que les informations absentes de son en-tête, comme les adresses Cc complètes, les destinataires Bcc ou une autre adresse de réponse. Si rien n’est à ajouter, cette section est vide.

Une réponse dans un fil Slack affiche aussi les messages qui précèdent le début du fil. **Ouvrir dans Slack**, ou dans l’application d’origine du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Touchez son titre pour ouvrir le chat. Une tâche terminée reste concise : le message d’origine se trouve sous **Détails**.

Une tâche indiquant « En attente de » renvoie vers votre dernier message à la personne et celui que vous attendez, par exemple « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel élément. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée dans le domaine qui lui correspond, en fonction des personnes et du sujet. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez le formulaire avant d’ajouter la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message les retire.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, Slack, Teams, WhatsApp, Telegram ou de tout autre message lu par The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique son origine, son auteur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers suffisent à eux seuls : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’afficher en grand.
