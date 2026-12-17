---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Découvrez ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1de90b8d9b8d0023
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement si quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, une demande d’assistance gérée par votre équipe ou une proposition non sollicitée ne figurent généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut de la liste, une dernière étape que vous avez validée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour au maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui doit être fait d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, qu’il s’agit simplement d’un élément à lire, sans action à effectuer (**Fait** permet de le retirer).
- **Plus anciennes** : les tâches repliées sans nouveauté depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois comporter une courte note expliquant un choix fait par votre Machine, par exemple pourquoi elle a choisi un autre horaire. Appuyez sur la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes habituelles n’ont pas de note. Elle s’appuie sur les sources propres à la catégorie de la tâche et exclut les sources privées.

Après l’envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Si votre réponse doit être vérifiée, la tâche affiche « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui se contente de promettre que le travail sera fait, comme « Je l’enverrai d’ici mardi », ne clôt pas la tâche. La notification d’envoi en indique la raison. **Ouvrir** mène à la tâche. Vous pouvez la retrouver par son titre ou par son destinataire, même dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou à échéance demain, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent d’abord. Une tâche garde sa place pendant sa préparation et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à échéance demain apparaissent en premier, puis les autres, de la plus récente à la plus ancienne. La barre latérale garde le même ordre.

Après les tâches à échéance proche viennent celles qui comptent le plus ; celles qui perdent leur raison d’être apparaissent en dernier. Votre Machine évalue leur importance à partir des informations dont elle dispose déjà : l’enjeu, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et le risque que l’attente aggrave la situation ou rende la tâche moins pertinente. Aucun réglage à faire et aucun coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui contribue à l’un d’eux apparaît avant les autres tâches sans échéance proche. La mention **Aide :** et l’objectif s’affichent dessous.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche est encore ouverte, **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais signalées comme en retard. Lorsqu’un message indique que le travail est terminé, la tâche se clôt automatiquement après un jour et propose **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail a été fait avant la première notification prévue, la tâche se clôt avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se clôt automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il n’y en a pas ne suffit pas à la clôturer.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est désignée par sa véritable adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une révision ou une réponse, indique l’étape sous **En attente de :**. Elle reste dans **En attente des autres** jusqu’à l’arrivée d’un nouveau message ou de la prochaine vérification prévue. Pour attendre uniquement leur réponse, demandez à ne pas recevoir de rappel dans le chat de la tâche.

Une tâche en attente d’une date apparaît dans **Revient plus tard** et indique quand elle reviendra. Si votre Machine a promis de vérifier quelque chose, elle le fait à ce moment-là et vous présente le résultat. Consultez [Mettre en attente](snooze.md).

C’est aussi le cas après que vous avez renvoyé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique qui attend toujours une réponse et propose **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne indiquant la source de la tâche pour rédiger votre propre relance. Après son envoi, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si c’est vous qui deviez répondre, la tâche peut passer à **Fait** une fois votre réponse reçue. Une réponse qui se contente de promettre que le travail sera fait ne clôt pas la tâche.

Lorsqu’une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôt alors automatiquement et affiche le résultat et **Annuler**. Si rien n’arrive avant le moment prévu pour relancer la personne, la tâche revient avec **Rédiger une relance**. Pour modifier la condition de clôture, indiquez-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, par exemple le prix, le texte ou le lien envoyé. Elle ne la clôt que si les éléments concordent et précise ce qu’elle a vérifié. Si quelque chose diffère, si la personne n’a pas obtenu votre accord ou si votre part de l’échange n’est pas terminée, la tâche revient et l’indique.

Si la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à son message, la tâche en attente se clôt à sa place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une seule réponse correspond à une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment prévu pour relancer la personne. Si le résultat y figure et qu’il n’y était pas lorsque la tâche est passée en attente, la page est vérifiée de la même façon avant la clôture. Votre Machine ne fait que consulter la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le matin suivant l’échéance. Sinon, la tâche revient comme précédemment, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté pendant une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes soient prioritaires après quelques jours d’absence. Il n’y a pas de nouveauté si aucun nouveau message n’a été reçu et si vous n’avez rien fait sur la tâche, par exemple envoyé un message dans le chat, modifié ou mis en attente la tâche. La consulter ne compte pas.

Les tâches urgentes, à échéance proche ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, qui empirent avec l’attente, liées à une promesse que vous avez faite ou qui contribuent à un objectif, sauf si elles perdent leur raison d’être. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine pose une fois la question **Toujours utile ?**. **Pas nécessaire** la clôt, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et elle n’est plus comptabilisée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche indiquant une prochaine étape précise, avec un maximum de trois tâches par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réactive et vous en informe. Si une vérification a échoué ou a pris du retard, la ligne l’indique et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou une seule catégorie. Votre téléphone et votre ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso : elle apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre catégorie : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le titre de votre dernier récap du matin ou du soir et le nombre d’éléments comptabilisés, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Appuyez dessus pour relire le récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou que vous appuyez sur son **×**, il reste disponible sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent en même temps, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés dans une ligne qui affiche leurs noms, en commençant par ce qui nécessite le plus votre attention. Appuyez sur un nom pour ouvrir l’élément correspondant, ou sur **Tout** avec le nombre d’éléments pour les afficher tous, y compris ceux dont le nom ne tient pas dans la ligne. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

En l’absence de récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour la catégorie sélectionnée.

Une tâche associée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. L’option **Projet** sous **Détails** permet de le modifier ou de le supprimer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

L’option **Domaine** sous **Détails** permet de déplacer une tâche vers votre autre domaine. Les éléments auxquels elle peut accéder et depuis lesquels elle peut envoyer des messages sont déplacés avec elle. **Annuler** dans la notification la remet à sa place initiale.

Lorsqu’une tâche a besoin de l’autre domaine pour avancer et que tous les messages concernés s’y trouvent, elle y est déplacée et poursuit son cours automatiquement. Sinon, elle propose **Déplacer vers Travail** et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez créée sans choisir Travail ou Perso est déplacée automatiquement une fois que son domaine est déterminé. D’ici là, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez définie comme Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message de votre famille reçu sur votre adresse professionnelle, est considérée comme personnelle dès le départ.

Une activité professionnelle qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) liée au travail, est considérée comme professionnelle dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez placée. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : la réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond toujours depuis l’adresse professionnelle qui a reçu l’e-mail et n’apparaît jamais dans un Fleet Travail ou le Graph d’équipe.

Lorsque plusieurs tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les affiche une à une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur téléphone, les options Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire clôturent la tâche et passent à la suivante, avec Annuler. Sur ordinateur, `O` démarre le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme non nécessaire, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule la dernière action et Échap arrête le parcours. Chaque bouton indique son raccourci clavier. Le bouton indique aussi la durée estimée à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** remplace les boutons par une zone de saisie. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. La tâche affiche alors **Réécriture…** avec vos instructions. Entrée permet de passer à la suivante pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification vous est suggérée sous la zone de saisie, appuyez dessus pour la demander immédiatement.

Une tâche qui vous pose une question est aussi incluse dans le parcours : **Répondre** permet de donner votre réponse. Les tâches en cours de préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récapitulatif indique le nombre de tâches envoyées ou clôturées et celles qui sont encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les messages reçus dès qu’il y en a 40 ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus lors de la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30 afin que vos tâches soient prêtes avant le récap du matin. Dans Connexions, Vérifications indique : « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher **Détails**, qui ouvre Vérifications sous Connexions. Si des tâches sont ouvertes, appuyez sur **Vérifié à 10:03** en haut de la liste : vous verrez ce que la dernière vérification a lu et ce qu’elle a donné, ainsi que l’option **Vérifier maintenant**. Cette ligne indique aussi quand une vérification est prévue, a échoué ou a pris du retard. Vous pouvez également le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification ayant lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est mise de côté jusqu’à un moment plus approprié, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Appuyez sur cette ligne pour voir chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots du message, ainsi que la tâche créée ou la raison pour laquelle aucune tâche n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Aucun motif ne s’affiche si la vérification n’en a fourni qu’un de vague. Appuyez sur un élément pour le lire, avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Appuyez sous la liste pour voir la suite. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié n’apparaît qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou une notification de réparation, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où sera envoyé un message de chat. Pour un groupe, elle affiche d’abord le nom et le nombre de membres, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal apparaît sous **Où**. Pour une conversation privée, le nom de la personne s’affiche.

Lorsqu’une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque aussi la conversation comme terminée. Rouvrir la tâche la réactive. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** indique ce qu’il faut modifier : la façon de procéder ou, une fois le brouillon prêt, ce qu’il faut y changer. Si vous laissez votre texte inachevé, vous le retrouverez à votre retour. **Annuler** le supprime.

Après avoir appuyé sur **Enregistrer les modifications**, la tâche reste à sa place et conserve son brouillon actuel, estompé et ouvert comme vous l’avez laissé. La zone de saisie se ferme et vos instructions apparaissent sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le deuxième brouillon ou garder le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur ordinateur, l’option apparaît avec les autres boutons quand ils tiennent sur une ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et une notification propose **Annuler**. Faites glisser la notification pour la fermer ou, sur ordinateur, faites-la glisser hors de l’écran. La modification est conservée.

Vous avez fait le travail ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat adressé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes correspondant au domaine Travail ou Perso de la tâche. L’action n’apparaît pas sur la tâche. Elle figure dans votre [export de données](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour faire la tâche autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, votre Machine vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** réactive une tâche clôturée. Elle revient aussi automatiquement en cas de nouveauté, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est classée comme nouvelle. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les coordonnées de paiement fournies. Ce n’est pas le cas des factures payées automatiquement, par prélèvement ou avec une carte enregistrée, par exemple. Un e-mail ultérieur confirmant le paiement, comme un message de l’expéditeur indiquant que le paiement a été reçu, clôt automatiquement la tâche. **Annuler** la réactive pendant un jour.

Une tâche qui n’est utile que jusqu’à un moment précis, comme une confirmation à recevoir avant une réunion, se clôt automatiquement une fois ce moment passé. Elle est déplacée dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la réactive pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que c’est déjà fait, par exemple si la demande a été envoyée et acceptée, la tâche se clôt automatiquement. **Annuler** la réactive pendant un jour.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu et affiche : « Non envoyé : nouveau message dans le fil ». La tâche affiche le message avec les options **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Si un message plus récent modifie le plan, par exemple si une fête est déplacée ou si une réservation est annulée, The Machine met à jour ses tâches automatiquement. Une tâche toujours utile suit le nouveau plan. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et explique pourquoi. **Annuler** la réactive pendant un jour.

Lors de vos premières tâches, un bref conseil présente les principales actions : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé avant d’appuyer sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message vous souhaite la bienvenue en haut de Tâches et indique depuis quand une personne attend votre réponse. Le brouillon de cette réponse est préparé en premier pour être prêt à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation lorsqu’il y en a une (et non simplement parce qu’une personne y travaille), le projet, Travail ou Perso et la date de création. Appuyez sur un nom pour ouvrir la page de la personne dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales sinon. Un logo difficile à lire à cette taille, par exemple blanc sur fond transparent ou sous forme de long mot-symbole, est remplacé par l’initiale.

Une ligne discrète peut parfois indiquer ce qui n’est pas connu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît si votre dernier échange avec la personne remonte à longtemps ou est resté sans réponse, et mentionne les canaux non connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est indiqué, appuyez sur **Connecter** à côté de son nom pour établir la connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée garde son titre et indique dessous comment elle s’est conclue, par exemple « Fait : Sam l’a signé mardi ».

Une ligne discrète au-dessus du brouillon indique le message d’origine et affiche le logo du service. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat s’ouvre comme une conversation à laquelle vous pouvez répondre dans la zone de saisie ; un e-mail s’ouvre dans son fil, avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour vous montrer immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsqu’un brouillon tient compte d’une contribution envoyée ailleurs, comme la suggestion d’un collègue dans Slack, une ligne le précise, par exemple « Selon Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat, sur Slack, WhatsApp, Telegram, Intercom… s’affiche sous forme d’une seule conversation, du plus ancien au plus récent : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans la conversation ou le fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, permet d’ajouter les messages plus anciens. Les autres messages du fil d’e-mails sont repliés au-dessus et en dessous. **Retour à la tâche**, indiqué par une flèche de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses sont cliquables, ils ne s’affichent jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et parcourir un e-mail pendant le chargement de ses images.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour savoir comment afficher les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations qui ne figurent pas dans son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. Si rien n’est à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack** ou le menu propre au message se trouve dans le menu **⋮**.

**Détails** affiche le nom de la tâche, son projet et son domaine (appuyez sur l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste compacte ; le message d’origine se trouve sous **Détails**.

Les valeurs affichées dans leur propre bloc de code ont un bouton **Copier**. Si la tâche est repliée, appuyez d’abord sur **Afficher plus**. La copie place uniquement la valeur dans le presse-papiers, avec ses sauts de ligne.

Une tâche « En attente de » renvoie à votre dernier message à la personne concernée, celui auquel vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée dans le domaine qui correspond aux personnes et au sujet concernés. Elle retrouve également l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant de créer la tâche, votre texte et vos choix seront conservés à votre prochaine visite, mais pas les fichiers. **Supprimer** dans le message les retire.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des dates rapides et l’option **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel votre Machine a accès. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo adjacent permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). × permet d’en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez vous contenter de fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit ; appuyez dessus pour la voir en taille réelle.
