---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 07e7d10b3661a35d
---
Votre Machine lit tous les nouveaux messages et ne crée une tâche que si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant une journée au maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû pour demain au plus tard. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si la suite du travail ou son utilisation dépend d’un élément que vous seul pouvez fournir, comme un prix, une information ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le briefing d’une réunion ou le récap quotidien, une ligne précisant que vous n’avez qu’à le lire, sans rien faire (**Fait** permet de le retirer).
- **Plus anciennes** : tâches repliées sans nouveauté depuis une semaine (voir plus bas).
- **En attente des autres** : tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir plus bas).
- **Revient plus tard** : tâches mises en attente, messages qui [seront envoyés plus tard](send-later.md) et tâches sans réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : vos promesses et celles des autres. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** permet d’y accéder. La recherche retrouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues pour demain au plus tard, puis les questions de votre Fleet, les suivis d’un tableau, puis le reste. Dans chaque groupe, l’ordre est du plus récent au plus ancien. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues pour demain au plus tard viennent d’abord, puis les autres, de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

Juste après les tâches qui arrivent bientôt à échéance viennent celles qui comptent le plus. Celles qui perdent leur intérêt apparaissent en dernier. Votre Machine évalue leur importance d’après ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer, et aucun coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs apparaît avant les autres tâches sans échéance proche, avec **Contribue à :** suivi de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant qu’elle est ouverte, **Rouvrir** la remet dans votre liste, et votre Machine en tient compte. Ces tâches ne sont jamais marquées en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement après une journée, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail était déjà terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme également automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne ferme pas la tâche.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne correspondant à l’adresse que vous avez déjà, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, pour une révision ou une réponse par exemple, indique l’étape **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la réactive. C’est également le cas après que vous avez posé une question en retour : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique alors qui doit encore répondre.

Lorsqu’une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement et affiche le résultat ainsi que **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche revient avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui avait été convenu dans la conversation, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent, et indique ce qu’elle a vérifié. Si un élément diffère, si l’autre personne a omis de demander votre accord ou si votre propre partie d’un échange n’est pas terminée, la tâche revient et indique pourquoi.

Lorsque la réponse de l’autre personne figure déjà sur une autre tâche, par exemple une réponse que vous lui avez envoyée, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne génère qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y figurait pas au début de l’attente, il est vérifié de la même façon avant la fermeture de la tâche. Votre Machine se contente de lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte de nouveau la page le lendemain matin. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes apparaissent en premier après quelques jours d’absence. Une nouveauté signifie un nouveau message dans la tâche ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente aggrave, de celles pour lesquelles vous avez fait une promesse et de celles qui contribuent à un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une autre semaine, elle passe dans Revient plus tard, et elle n’est plus comptabilisée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait revenir.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche indiquant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et laisse la liste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, une ligne l’indique, avec **Vérifier maintenant** en dessous.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’ensemble des tâches. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et s’affiche uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre option : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et le nombre d’éléments concernés, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste sur tous vos appareils jusqu’au prochain récap.

Si aucun récap récent n’est disponible, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou seulement pour l’option sélectionnée.

Une tâche liée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de retirer la tâche du projet. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les sources qu’elle peut consulter et depuis lesquelles elle peut envoyer des messages sont déplacées avec elle. **Annuler** dans le message permet de la remettre à sa place.

Lorsqu’une tâche a besoin de votre autre domaine pour avancer et que tous les messages à l’origine de la tâche s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge avant que vous la touchiez. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine trouve où elle doit aller. En attendant, elle n’appartient ni à Travail ni à Perso, et reste privée.

Une tâche peut toujours consulter les messages dont elle provient. Lorsqu’elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez étiquetée Perso compte comme Perso. Les e-mails liés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un membre de votre famille qui écrit à votre adresse professionnelle, est Perso dès le départ.

Une tâche professionnelle reçue sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est professionnelle dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où elle apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche Perso de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé, et n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

Lorsque plusieurs tâches vous attendent, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste. Chaque tâche affiche son brouillon complet, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** affiche un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie le texte saisi, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Entrée passe à la suivante pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous le champ, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait également partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, un récapitulatif indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les messages reçus dès qu’il y en a 40 ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont tout de même lus et conservés, puis traités ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, Vérifications affiche « En pause pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiatement.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher son état et **Détails**, qui ouvre les vérifications sous Connexions. Si des tâches sont ouvertes, l’option apparaît en haut de la page sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification ou lorsqu’une vérification a échoué ou pris du retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare ont leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche attend le bon moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise de côté jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’en nécessitait pas, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison lorsque la vérification n’a donné qu’une réponse vague. Touchez un résultat pour le lire avec les messages qui l’entourent.

Les 10 premiers résultats s’affichent. Touchez sous ces résultats pour voir la suite. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou une notification de correction, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme les autres.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Lorsqu’une tâche est liée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met aussi la conversation en attente. Marquer la dernière tâche ouverte comme terminée marque la conversation comme terminée. Rouvrir la tâche ou la sortir de la liste d’attente fait revenir la conversation.

**Demander des modifications** indique ce qu’il faut changer : la façon de faire ou, une fois le brouillon prêt, son contenu. Si vous commencez à écrire sans terminer, votre texte vous attendra à votre retour. **Annuler** l’efface.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le deuxième brouillon ou gardez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est traitée. Sur ordinateur, cette option apparaît avec les autres boutons lorsqu’ils tiennent sur une ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche disparaît immédiatement de la liste, avec **Annuler** dans le message. Faites glisser le message pour le fermer, ou faites-le glisser avec la souris, pour le fermer plus rapidement. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant une journée après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou votre message de chat adressé aux personnes concernées, ou une réunion avec elles à laquelle vous avez participé, sur les comptes de Travail ou Perso concernés. Ces éléments ne s’affichent pas dans la tâche. Ils font partie de votre [exportation des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour faire les choses autrement, dites-le dans le **Chat** de la tâche. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, votre Machine vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une révision](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez éventuellement choisir une raison : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tient compte.

Touchez le titre ou **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la… ». Votre titre est conservé.

**Rouvrir** réactive une tâche fermée. Elle revient aussi automatiquement lorsqu’un nouvel élément survient, comme un nouveau message de l’autre personne, mais pas après votre propre réponse. La tâche indique alors la date de son retour et s’affiche comme une nouvelle tâche. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les informations de paiement indiquées sur la facture. Les factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur confirme avoir reçu votre paiement, la tâche se ferme automatiquement. **Annuler** la réactive pendant une journée.

Une tâche qui n’a d’intérêt que jusqu’à une heure donnée, comme une confirmation avant une réunion, se ferme automatiquement une fois ce délai passé. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la réactive pendant une journée.

Avant qu’un message ou un transfert pour quelqu’un soit indiqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lus. Lorsqu’un message ultérieur indique que la tâche a déjà été faite, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la réactive pendant une journée.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est bloqué : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message, avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Lorsqu’un message plus récent modifie le programme, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met elle-même à jour ses tâches. Une tâche qui reste pertinente tient compte du nouveau programme. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et en donne la raison. **Annuler** la réactive pendant une journée.

Lors de vos premières tâches, un bref conseil présente les actions importantes : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Un conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier, afin d’être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation si la tâche porte sur une organisation (et pas seulement parce qu’une personne y travaille), le projet, Travail ou Perso, ainsi que la date de création. Touchez un nom pour ouvrir sa page dans le Graph.

Les personnes et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales sinon. Un logo qui ne serait pas lisible en petit, par exemple blanc sur fond transparent ou sous forme de long mot-symbole, est également remplacé par l’initiale.

Une ligne discrète indique parfois ce qui n’est pas connu, par exemple « Dernier contact il y a 12 jours par e-mail ; aucun échange depuis ». Elle s’affiche lorsque le dernier échange avec la personne est ancien ou sans réponse, et mentionne les canaux non connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de deviner.

Lorsqu’un canal non connecté est mentionné, l’option Connecter à côté permet d’ouvrir la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

Une ligne discrète au-dessus du brouillon indique le message dont il provient et affiche le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat s’ouvre en tant que conversation avec la zone de saisie pour répondre, et un e-mail s’ouvre comme un fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination, pour voir tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsqu’un brouillon tient compte d’une suggestion faite ailleurs, par exemple par un collègue dans Slack, une ligne le précise, comme « Basé sur le message de Sam dans #ops ». Touchez-la pour lire ce message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne au plus récent : les messages précédant celui dont parle la tâche, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans une vue, dans un chat et dans un fil d’e-mails. **Afficher les messages précédents** ou faire défiler vers le haut permet d’ajouter les anciens messages. Dans un e-mail, le reste du fil est replié au-dessus et en dessous du message. **Retour à la tâche**, indiqué par un chevron de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre sur le même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme tels, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les titres de conversation longs, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail auquel il a été envoyé. Sur Android, l’e-mail s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail n’affichent que les informations absentes de son en-tête, comme les adresses complètes en copie, en copie cachée ou une autre adresse de réponse. Si aucun détail n’est à ajouter, cette section est absente.

Une réponse dans un fil Slack affiche également les messages précédant le début du fil. **Ouvrir dans Slack**, ou l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche vous-même

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée selon les personnes et le sujet concernés. Votre Machine retrouve aussi l’e-mail auquel elle fait suite, même s’il date de longtemps.

Fermez la tâche avant de l’ajouter pour retrouver votre texte et vos choix la prochaine fois. Les fichiers, eux, ne sont pas conservés. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il provienne d’un e-mail, de Slack, de Teams, de WhatsApp, de Telegram ou de tout autre service connu de The Machine. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’icône d’appareil photo permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche, et The Machine les lit pour s’en occuper. Les fichiers seuls suffisent : elle remplit la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit : touchez-la pour la voir en taille réelle.
