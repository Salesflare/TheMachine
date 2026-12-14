---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Comprendre les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 175705e6ca77ddb6
---
Votre Machine lit tout ce qui est nouveau et ne crée une tâche que si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un ticket, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui arrive à échéance demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (une décision ou une réponse est nécessaire avant de continuer ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant qu’il s’agit seulement d’une lecture, sans action à effectuer (**Fait** permet de l’effacer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont repliées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape dépend de quelqu’un d’autre sont repliées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de fin, comme « Terminé il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée comporte parfois une courte note sur un choix fait par votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources de l’espace auquel appartient la tâche et exclut les sources privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui se contente de promettre le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche par son titre ou son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou à échéance demain ou avant apparaissent d’abord, puis les questions de votre Fleet, les suivis d’un tableau, puis le reste. Dans chaque groupe, les plus récentes apparaissent d’abord. Une tâche conserve sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou à échéance demain ou avant apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches qui arrivent bientôt à échéance viennent celles qui comptent le plus. Celles qui perdent leur intérêt apparaissent en dernier. Votre Machine en juge d’après ce qu’elle sait déjà : l’importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le fait que l’attente rende la situation plus difficile ou moins pertinente. Rien à configurer, et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux apparaît avant les autres tâches qui ne sont pas à échéance imminente. Elle porte la mention **Aide :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche reste ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme également automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne ferme pas la tâche.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne apparaît avec sa propre adresse, jamais avec le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, comme une révision ou une réponse, indique **En attente de :** suivi de l’étape concernée. Elle apparaît, repliée, dans **En attente des autres**, au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin une fois l’échéance passée. Elle indique alors la personne dont elle attend toujours une réponse.

Lorsqu’une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui est considéré comme terminé, indiquez-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui a été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent et indique ce qu’elle a vérifié. En cas de différence, si la personne a ignoré votre accord ou si votre partie de l’échange est toujours en cours, la tâche réapparaît en l’indiquant.

Si la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à son intention, la tâche en attente se ferme à sa place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y figurait pas au début de l’attente, votre Machine le vérifie de la même manière avant de fermer la tâche. Elle se contente de lire la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant l’échéance. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes apparaissent en premier après quelques jours d’absence. Il n’y a aucune nouveauté si aucun nouveau message n’a été reçu et si vous n’avez rien fait sur la tâche, comme envoyer un message dans le chat, la modifier ou la mettre en attente. La consulter ne compte pas.

Les tâches urgentes, proches de leur échéance ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent avec l’attente, de celles que vous avez promises et de celles qui aident à atteindre un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Dès qu’il y a une nouveauté, une tâche revient dans Pour vous.

Une tâche que personne n’a touchée depuis une semaine vous demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Si vous ne répondez pas pendant une semaine supplémentaire, elle est repliée dans Revient plus tard et n’est plus comptée dans le nombre affiché sur l’icône de l’app ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche avec une prochaine étape précise, jusqu’à trois fois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et affiche une liste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, la ligne l’indique, avec **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou un seul type. Votre téléphone et votre ordinateur gardent le même choix. Lorsque Travail ou Perso est activé, **Tout afficher** permet de revenir à l’affichage complet. Une alerte concernant votre Machine elle-même, comme un élément qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet également de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et les éléments qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Touchez-la pour relire ce récap. **Copier** permet de le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste disponible sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre espace. Les sources qu’elle peut lire et les messages qu’elle peut envoyer changent avec elle. **Annuler** dans la note la remet à sa place.

Lorsqu’une tâche a besoin de votre autre espace pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, **Déplacer vers Travail** s’affiche et rien ne bouge tant que vous ne le touchez pas. Une tâche créée sans choisir Travail ou Perso est déplacée automatiquement dès que son espace est identifié. En attendant, elle n’appartient ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre espace, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez désignée comme Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises alimentent les tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou affectée à un espace reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais l’endroit où elle répond : la réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été reçu. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon complet et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

Fait marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique la durée estimée à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** affiche un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos indications. Entrée passe à la suivante pendant la réécriture. Lorsque le nouveau brouillon est prêt, il réapparaît à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous le champ, touchez-la pour la demander immédiatement.

Les tâches qui vous posent une question font aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récap indique le nombre d’éléments envoyés ou terminés et le nombre de ceux qui sont encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux éléments dès que 40 messages sont en attente ou qu’un message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus dans la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30 pour que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la section Vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’app, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour la voir, puis **Détails** pour ouvrir Vérifications dans Connexions. Si des tâches sont ouvertes, l’option se trouve en haut sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou si l’une d’elles a échoué ou pris du retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare gardent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Si une nouvelle tâche attend un meilleur moment, comme le récap du matin, la ligne précise jusqu’à quand : « 1 tâche reportée à demain 08:30 ».

Touchez la ligne pour voir chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la tâche créée ou la raison pour laquelle rien n’était nécessaire, comme « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a fourni qu’une vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Touchez sous ces éléments pour voir le reste. Le nombre qui suit un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont destinés sont comptabilisés. Vos réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails envoyés par The Machine, comme votre récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Lorsqu’une tâche est liée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met également la conversation en attente. Marquer la dernière tâche ouverte comme terminée marque la conversation comme terminée. Rouvrir la tâche ou annuler sa mise en attente fait réapparaître la conversation.

**Demander des modifications** permet de préciser ce qu’il faut changer : la façon de faire ou, une fois le brouillon prêt, les éléments à modifier dans celui-ci. Si vous commencez à écrire sans finir, votre texte est conservé à votre retour. **Annuler** l’efface.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le deuxième brouillon ou gardez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est traitée. Sur ordinateur, cette option apparaît avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et un message affiche **Annuler**. Balayez le message ou faites-le glisser avec la souris pour le fermer plus tôt. Le changement est conservé.

Vous avez fait le travail ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son espace Travail ou Perso. Cela ne s’affiche pas dans la tâche. Ces informations font partie de votre [exportation des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour que la tâche soit faite autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse vous le signale.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une révision](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle réapparaît aussi automatiquement lorsqu’un nouvel élément survient, par exemple un nouveau message de la personne, mais pas si vous lui répondez. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche qui indique le montant, la date d’échéance et les modalités de paiement fournies sur la facture. Les factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Si un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur indique avoir reçu votre paiement, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les conversations de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un nouveau message modifie le projet, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met ses tâches à jour automatiquement. Une tâche toujours pertinente tient compte du nouveau projet. Si elle ne nécessite plus aucune action, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat affiche « Mise à jour : » suivi de la raison et **Annuler** la fait réapparaître pendant un jour.

Lors de vos premières tâches, un conseil rapide présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Un conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique depuis combien de temps une personne attend votre réponse. Le brouillon de cette réponse est préparé en premier, pour qu’il soit prêt à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en possède un, et leurs initiales dans le cas contraire. Un logo illisible en petit format, par exemple blanc sur fond transparent ou avec un nom très long, est remplacé par l’initiale.

Une ligne discrète indique parfois ce qui n’est pas connu, par exemple « Dernier contact par e-mail il y a 12 jours ; rien depuis ». Elle s’affiche si le dernier échange avec cette personne date ou est resté sans réponse, et indique les canaux non connectés, comme WhatsApp. Votre Machine signale ce qu’elle ne sait pas au lieu de deviner.

Lorsqu’un canal non connecté est mentionné, l’option Connecter à côté ouvre cette connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre et indique en dessous comment elle s’est terminée, par exemple « Terminé : Sam l’a signé mardi ».

Une ligne discrète au-dessus du brouillon indique le message d’origine avec le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat s’ouvre dans la conversation avec son champ de réponse, et un e-mail s’ouvre dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte de la suggestion d’une personne dans un autre espace, par exemple un collègue dans Slack, une ligne l’indique, comme « D’après Sam dans #ops ». Touchez-la pour lire le message. Elle disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages qui précèdent celui auquel la tâche se rapporte, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent directement dans la vue, dans un chat ou dans un fil d’e-mails. **Afficher les messages précédents** ou faire défiler vers le haut permet de voir les messages antérieurs. Le reste d’un fil d’e-mails est replié au-dessus et en dessous du message. **Retour à la tâche**, indiqué par un chevron de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans la réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme tels, jamais sous forme de texte brut `<mailto:…>`.

Lisez et faites défiler un e-mail pendant le chargement de ses images.

Voir [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’app Gmail si elle est installée.

Les **Détails** d’un e-mail n’affichent que ce qui n’apparaît pas dans son en-tête, comme les adresses Cc complètes, les destinataires Cci ou une adresse de réponse différente. S’il n’y a rien à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche également les messages qui précèdent le début du fil. **Ouvrir dans Slack**, ou ouvrir l’app du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez un élément pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise : le message d’origine se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne et celui que vous attendez : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est affectée à l’espace qui lui correspond, selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date.

Fermez la fenêtre avant de créer la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers, eux, ne sont pas conservés. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue également. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, par exemple un e-mail, un message Slack, Teams, WhatsApp, Telegram ou tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). × permet d’en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez joindre uniquement des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
