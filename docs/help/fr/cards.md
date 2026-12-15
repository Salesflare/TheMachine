---
title: Tâches
area: cards
summary: Une tâche par sujet qui nécessite votre attention, prête à être validée. Découvrez ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c9763afd4876ec72
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support que votre équipe prend en charge ou une offre que personne n’a demandée n’apparaissent généralement pas dans votre liste.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : tout en haut, une dernière étape que vous avez validée, comme l’envoi d’un formulaire ou la résolution d’un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche porte la mention **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le valider), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un compte rendu de réunion ou le récap quotidien, une ligne précisant qu’il n’y a rien à faire, seulement à lire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles restées sans réponse à la question **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois comporter une courte note sur un choix de votre Machine, par exemple pourquoi elle a choisi une autre heure. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Votre Machine utilise les sources associées à la rubrique de la tâche et exclut les sources privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui promet simplement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche laissée ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues demain ou avant, puis les questions de votre Fleet, les suivis d’un tableau et enfin le reste. Dans chaque groupe, les plus récentes s’affichent en premier. Une tâche garde sa place pendant que votre Machine la prépare et lorsqu’elle est terminée : seul son état change. Dans les autres groupes ouverts, les tâches en retard ou dues demain ou avant s’affichent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches à échéance proche viennent celles qui comptent le plus. Celles qui perdent leur utilité passent à la fin. Votre Machine évalue cela à partir de ce qu’elle sait déjà : l’importance, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût supplémentaire d’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs passe avant les autres tâches qui ne sont pas à échéance proche. La mention **Aide :** et l’objectif s’affichent en dessous.

**Semble fait** signifie que votre Machine a trouvé un indice que le travail est terminé. Tant qu’elle est ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne s’affichent jamais en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la fermer.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît avec sa propre adresse, jamais avec le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont l’adresse est déjà enregistrée, jamais auprès de la personne qui l’a écrit.

Une tâche qui attend toujours quelqu’un d’autre, comme une vérification ou une réponse, indique l’étape en question sous **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître.

Il en va de même après que vous avez posé une question : la tâche réapparaît le matin précédant son échéance, à l’échéance si elle tombe plus tard aujourd’hui, ou le lendemain matin si elle est passée. Elle indique qui doit encore répondre et son bouton est **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Lorsqu’une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Rédiger une relance**. Pour modifier ce qui compte comme terminé, indiquez-le dans le chat.

Avant de fermer la tâche, votre Machine vérifie le résultat par rapport à ce qui a été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si tout correspond, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie d’un échange est toujours en attente, la tâche réapparaît et en précise la raison.

Si la réponse se trouve déjà dans une autre tâche, par exemple une réponse à la personne, la tâche en attente se ferme et renvoie vers cette autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît et qu’il n’y figurait pas lorsque la tâche est passée en attente, elle le vérifie de la même manière avant de fermer la tâche. Elle se contente de lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le lendemain matin de l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page concernée dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles tâches apparaissent en premier après quelques jours d’absence. Rien de nouveau signifie aucun nouveau message ni aucune action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, à échéance proche ou dont l’envoi est en cours restent dans Pour vous. Il en va de même pour les tâches importantes, celles que l’attente aggrave, celles que vous avez promises et celles qui contribuent à un objectif, sauf si elles perdent leur utilité. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne réapparaît plus. Si vous ne répondez pas pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et elle n’est plus comptabilisée sur l’icône de l’application ni dans le récap du matin. Le fait de l’ouvrir, d’envoyer un message dans le chat, de la modifier, de la mettre en attente ou de recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet qui n’a pas bougé et ne comporte aucune tâche ouverte peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique, avec **Vérifier maintenant** en dessous.

**Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement un type de tâches. Votre téléphone et votre ordinateur affichent le même choix. Lorsque Travail ou Perso est activé, **Tout afficher** permet de revenir en arrière. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et s’affiche uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire le récap, puis **Copier** pour le coller où vous voulez. Une fois que vous l’avez ouvert ou que vous avez touché son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Si aucun récap récent n’est disponible, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou uniquement pour la vue sélectionnée.

Une tâche associée à un projet affiche son nom sous le titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de modifier le projet ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les sources qu’elle peut consulter et les messages qu’elle peut envoyer changent avec elle. **Annuler** sur la notification la remet à sa place.

Lorsqu’une tâche a besoin de votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et poursuit son traitement. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous ne l’avez pas touché. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement dès qu’elle trouve le bon domaine. D’ici là, elle n’est classée ni Travail ni Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez marquée Perso compte comme Perso. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise, et une tâche concernant votre vie personnelle, comme un message de votre famille à votre adresse professionnelle, est classée Perso dès le départ.

Une activité professionnelle qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est classée Travail dès le départ.

Une tâche que vous avez déplacée ou créée vous-même reste toujours là où vous l’avez placée. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée là où se trouve la conversation, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche Perso de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail est arrivé et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque plusieurs tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec le brouillon complet et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur un ordinateur, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. Le bouton indique la durée estimée à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** remplace les boutons par une zone de saisie. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. La tâche affiche alors **Réécriture…** avec vos mots. Appuyez sur Entrée pour passer à la suivante pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est proposée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet d’envoyer votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, un décompte indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30 pour que vos tâches soient prêtes avant votre récap du matin. Dans Connexions, Vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez partie depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher **Détails**, qui ouvre Vérifications dans Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut de la liste : vous verrez le contenu lu lors de la dernière vérification et le résultat, avec **Vérifier maintenant**. Cette zone indique aussi quand une vérification est en cours, a échoué ou est en retard. Vous pouvez aussi poser la question dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification ayant lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche attend un meilleur moment, comme votre récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise de côté jusqu’à demain 08:30 ».

Touchez la ligne pour voir chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, et la nouvelle tâche ou la raison pour laquelle le message n’en nécessitait pas, par exemple « Vous étiez en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Aucun motif ne s’affiche pour un fil lorsque la vérification n’a donné qu’une raison vague. Touchez un message pour le lire avec les échanges qui l’entourent.

Les 10 premiers résultats s’affichent. Touchez sous ceux-ci pour voir la suite. Un chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà dans la liste ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et leurs promesses, mais ne comptent pas comme de nouveaux e-mails. Les e-mails de The Machine qui vous sont adressés, comme votre récap du matin ou une notification de résolution, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche sa prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire d’un message de chat. Pour un groupe, elle le précise d’abord, avec son nom et le nombre de personnes, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal apparaît sous **Où**. Un chat privé affiche la personne.

Lorsqu’une tâche est associée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met aussi la conversation en attente. Marquer la dernière tâche ouverte comme terminée marque la conversation comme terminée. Rouvrir la tâche ou mettre fin à sa mise en attente fait réapparaître la conversation.

**Demander des modifications** vous indique ce qui peut être modifié : la façon de faire ou, lorsqu’un brouillon est prêt, son contenu. Si vous laissez votre texte à moitié écrit, il vous attendra à votre retour. **Annuler** le supprime.

Après avoir touché **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. Votre demande apparaît sous **J’applique vos modifications…**, à l’endroit où vous l’avez saisie. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon est conservé avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le second brouillon ou garder le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est terminée. Sur un ordinateur, le bouton apparaît avec les autres lorsqu’ils tiennent sur une ligne. Sur un téléphone, il reste visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut de **…**. La tâche quitte immédiatement la liste et un message propose **Annuler**. Faites glisser le message pour le fermer ou faites-le glisser hors de l’écran avec la souris. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple répondu dans Gmail ou Slack, ou participé à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou votre message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de la partie Travail ou Perso. Cette information n’apparaît pas sur la tâche. Elle fait partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour terminer la tâche d’une autre manière, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, comme une mise en attente et sa durée. Si quelque chose n’a pas pu être modifié, comme une échéance, votre Machine vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez aussi indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat, par exemple « Renomme-la … ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle réapparaît aussi automatiquement quand un nouvel événement survient, par exemple un nouveau message de la personne concernée, mais pas après votre propre réponse. Elle indique alors quand elle est revenue et se classe comme nouvelle. Son chat reprend là où vous en étiez, même après plusieurs semaines.

Une facture que vous devez régler vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les informations de paiement indiquées sur la facture. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure donnée, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois ce délai passé. Elle passe dans **Fait / écarté** avec la mention « Plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que la tâche est déjà terminée, par exemple parce qu’une demande a été faite et acceptée, elle se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente et indique : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Lorsqu’un message plus récent change le programme, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met à jour ses tâches. Une tâche toujours utile suit le nouveau programme. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et explique pourquoi. **Annuler** la fait réapparaître pendant un jour.

Pour vos premières tâches, un conseil vous présente les actions principales : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé avant que vous touchiez **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou touchez ×.

Le premier jour, le haut de la page Tâches vous souhaite la bienvenue et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation lorsqu’il y en a une (jamais simplement parce qu’une personne y travaille), le projet, Travail ou Perso et la date d’arrivée. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales sinon. Si un logo est difficile à lire à cette taille, par exemple un logo blanc sur fond transparent ou un long nom de marque, l’initiale s’affiche aussi.

Une ligne discrète indique parfois les informations manquantes, comme « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît lorsque votre dernier échange est ancien ou sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, touchez **Connecter** à côté pour ouvrir la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée garde son titre, avec son résultat en dessous, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat auquel vous pouvez répondre directement dans sa zone de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination, pour que vous voyiez immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsque le brouillon reprend une suggestion faite ailleurs par quelqu’un, comme un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Le brouillon disparaît lorsqu’une mise à jour le remplace.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages précédant celui auquel la tâche se rapporte, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans la vue, dans un chat et dans un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, affiche les messages plus anciens. Le reste du fil d’un e-mail est replié au-dessus et en dessous. **Retour à la tâche**, signalé par un chevron de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés sous **•••**, comme dans Gmail. Touchez cette option pour les afficher. Les liens et les adresses sont présentés sous forme de liens, jamais en texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail ne montrent que les informations absentes de son en-tête, comme les adresses Cc complètes, le champ Bcc ou une adresse de réponse différente. Si aucun détail n’est à ajouter, cette section est vide.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou l’application associée au message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Touchez le titre pour ouvrir le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente » renvoie à votre dernier message envoyé à la personne et à celui que vous attendez : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez la tâche avant d’en ajouter une autre pour retrouver votre texte et vos choix la prochaine fois ; les fichiers ne sont pas conservés. **Supprimer** dans le message les retire.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez joindre jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). × retire un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez joindre des fichiers sans autre information : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit ; touchez-la pour la voir en taille réelle.
