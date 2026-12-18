---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Découvrez ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 76efb83261182c11
---
Votre Machine lit tout ce qui est nouveau et crée une tâche uniquement quand quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support pris en charge par votre équipe ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou le signalement d’un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, d’abord ce qui doit être fait d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (votre décision ou votre réponse est nécessaire ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seul pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne précise qu’il s’agit simplement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont regroupées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre sont regroupées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et les tâches restées sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois comporter une courte note expliquant un choix de votre Machine, par exemple pourquoi elle a choisi une autre heure. Appuyez sur la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes habituelles n’ont pas de note. Elle utilise les sources de la catégorie de la tâche et ignore celles qui sont privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Si votre réponse doit être vérifiée, la tâche affiche « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui se contente de promettre de faire le travail, comme « Je l’enverrai d’ici mardi », ne ferme pas la tâche. La notification d’envoi en explique la raison. **Ouvrir** vous amène à la tâche. La recherche permet de la retrouver par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord ce qui est en retard ou à faire d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau et le reste. Dans chaque groupe, les tâches les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou à faire d’ici demain apparaissent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches à échéance proche viennent celles qui comptent le plus. Celles qui perdent de leur intérêt apparaissent en dernier. Votre Machine évalue leur importance en fonction de ce qu’elle sait déjà : l’importance du sujet, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui contribue à l’un d’eux apparaît avant les autres tâches qui ne sont pas à échéance proche. Elle porte la mention **Contribue à :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche est encore ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement après un jour et affiche **Annuler**. Sinon, elle attend que vous appuyiez sur **Marquer comme fait**.

Si un message indique que le travail a été fait avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un simple émoji ne suffit pas. Une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas non plus.

Quand un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une relecture ou une réponse, indique l’étape concernée sous **En attente de :**. Elle reste dans **En attente des autres** jusqu’à l’arrivée d’un nouveau message ou à l’heure de son prochain suivi. Pour attendre uniquement sa réponse, ne demandez aucun rappel dans le chat de la tâche.

Une tâche qui attend une date apparaît dans **Revient plus tard** et indique quand elle reviendra. Si votre Machine a promis une vérification, elle l’effectue à ce moment-là et vous indique ce qu’elle a trouvé. Voir [Mettre en attente](snooze.md).

Il en va de même après que vous avez posé une question en retour : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique qui attend toujours une réponse et affiche le bouton **Rédiger une relance**, qui crée un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de la source de la tâche pour rédiger votre propre relance. Une fois celle-ci envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si c’est vous qui deviez répondre, la tâche peut passer à **Fait** lorsque la réponse règle la situation. Une réponse qui se contente de promettre de faire le travail ne la ferme pas.

Quand une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** indique **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement en indiquant ce résultat et **Annuler**. Si rien n’arrive au moment où il faut relancer la personne, la tâche revient avec le bouton **Rédiger une relance**. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, par exemple le prix, le texte ou le lien que vous avez envoyé. Elle ne ferme la tâche que si les éléments correspondent et précise ce qu’elle a vérifié. S’il y a une différence, si l’accord de votre part a été ignoré ou si votre partie de l’échange est toujours en attente, la tâche revient et l’indique.

Si la réponse se trouve déjà dans une autre tâche, par exemple une réponse qui vous est destinée, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec **Annuler**. Une réponse ne crée ainsi qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page web publique mentionnée dans les messages, par exemple un article où votre nom figurera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et n’y figurait pas au début de l’attente, elle le vérifie de la même manière avant de fermer la tâche. Elle se contente de lire la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le lendemain matin. Sinon, la tâche revient comme avant, avec « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**. Les tâches récentes apparaissent ainsi en premier après quelques jours d’absence. Il n’y a de nouveauté ni lorsqu’aucun nouveau message n’est arrivé, ni lorsque vous n’avez rien fait sur la tâche, par exemple envoyer un message dans le chat, la modifier ou la mettre en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, à échéance proche ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente risque d’aggraver, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent de leur intérêt. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois. Vous pouvez **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme. Vous pouvez **Annuler**. **Garder** la conserve et la question ne revient plus. Si vous ne répondez pas pendant une semaine supplémentaire, elle est déplacée dans Revient plus tard, et son nombre n’est plus compté sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut recevoir une tâche indiquant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, sa ligne l’indique et affiche **Vérifier maintenant**.

**Tout**, **Travail** et **Perso** en haut de la barre latérale permettent d’afficher toutes les tâches ou uniquement celles d’une catégorie. Votre téléphone et votre ordinateur utilisent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso : elle apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre catégorie : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et le nombre d’éléments qu’il comprend, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Appuyez dessus pour relire le récap. Le bouton **Copier** permet de le coller où vous voulez. Une fois ouvert ou fermé en appuyant sur **×**, il reste accessible sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent en haut, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés sur une ligne avec leur nom, en commençant par ce qui nécessite le plus votre attention. Appuyez sur un nom pour ouvrir l’élément correspondant, ou sur **Tout** avec son nombre pour tous les afficher, y compris ceux dont le nom ne tient pas sur la ligne. Jusqu’à trois éléments restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

Sans récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est encore en cours, pour Travail et Perso, ou uniquement pour la catégorie sélectionnée.

Une tâche associée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. Dans **Détails**, **Projet** permet de modifier l’association ou de la supprimer. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

Dans **Détails**, **Domaine** permet de déplacer une tâche dans l’autre catégorie. Les éléments qu’elle peut lire et envoyer sont déplacés avec elle. **Annuler** sur la notification permet de la remettre à sa place.

Lorsqu’une tâche a besoin de l’autre catégorie pour avancer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge avant que vous appuyiez dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement une fois que sa catégorie a été déterminée. En attendant, elle n’est ni Travail ni Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de l’autre catégorie, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez étiquetée Perso est considérée comme personnelle. Les messages concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Une activité professionnelle qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) concernant le travail, est professionnelle dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle répond : la réponse est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez une autre méthode.

Une telle tâche personnelle répond quand même depuis l’adresse professionnelle à laquelle son e-mail est arrivé et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque plusieurs tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante. Vous pouvez annuler. Sur un ordinateur, `O` la démarre, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme non nécessaire, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le processus. Chaque bouton indique son raccourci clavier. Le bouton affiche le temps estimé à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** ouvre une zone de texte à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Appuyez sur Entrée pour passer à la suivante pendant la réécriture. Lorsque le nouveau brouillon est prêt, il revient à la fin du parcours sous le nom **Nouveau brouillon**.

Si une modification est suggérée sous la zone de texte, appuyez dessus pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de saisir votre réponse. Les tâches en cours de préparation s’ajoutent dès qu’elles sont prêtes. À la fin, un récapitulatif indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux éléments dès qu’il y a 40 messages en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant votre récap du matin. Dans Connexions, la ligne des vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent comme d’habitude jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour l’afficher, puis sur **Détails** pour ouvrir les vérifications dans Connexions. Si des tâches sont ouvertes, appuyez sur **Vérifié à 10:03** en haut de la liste : vous verrez ce qui a été lu lors de la dernière vérification et son résultat, ainsi que le bouton **Vérifier maintenant**. Cette ligne indique aussi quand une vérification a lieu, a échoué ou est en retard. Vous pouvez aussi poser la question dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste ne changent pas. Lorsqu’une nouvelle tâche attend le bon moment, comme votre récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Appuyez sur cette ligne pour voir chaque fil d’e-mail, chat et notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’a rien nécessité, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Aucun motif n’apparaît pour un fil si la vérification n’en a trouvé qu’un de vague. Appuyez sur un élément pour le lire et voir les messages échangés autour.

Les 10 premiers éléments s’affichent. Appuyez en dessous pour voir les autres. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une seule fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où sera envoyé un message de chat. S’il s’agit d’un groupe, son nom et sa taille sont indiqués en premier, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal apparaît sous **Où**. Pour un chat privé, la personne est indiquée.

Lorsqu’une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque la conversation comme terminée. Rouvrir la tâche réactive la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** indique ce qu’il faut modifier : la façon de faire ou, une fois le brouillon prêt, son contenu. Si vous laissez le texte inachevé, vous le retrouverez à votre retour. **Annuler** le supprime.

Après **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. La zone de texte se ferme et votre demande apparaît sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le second brouillon ou conserver le premier. Voir [Faire](do-it.md) pour découvrir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est traitée. Sur un ordinateur, le bouton se trouve avec les autres si la place le permet. Sur un téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question. Dans les autres cas, il se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et une notification propose **Annuler**. Faites glisser la notification pour la fermer, ou faites-la glisser hors de l’écran avec la souris. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion avec elles à laquelle vous avez participé, sur les comptes de son côté Travail ou Perso. Cela n’apparaît pas dans la tâche et fait partie de votre [export des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** supprime cette association.

Pour que la tâche soit faite autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si la modification est impossible, par exemple pour une échéance, votre Machine vous le dit.

Dans le menu **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une relecture](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** dans **Détails** pour renommer la tâche. Vous pouvez aussi le demander dans son chat, par exemple : « Renomme-la … ». Votre titre reste inchangé.

**Rouvrir** réactive une tâche fermée. Elle revient aussi automatiquement lorsqu’un nouvel élément survient, comme un nouveau message de la personne concernée, mais pas lorsque vous lui répondez. La tâche indique alors la date de son retour et est triée comme une nouvelle tâche. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les modalités de paiement figurant sur la facture. Les factures réglées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Si un e-mail reçu plus tard indique qu’elle a été payée, par exemple si l’expéditeur confirme la réception du paiement, la tâche se ferme automatiquement. **Annuler** permet de la réactiver pendant un jour.

Une tâche qui n’a de raison d’être que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la réactiver pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos échanges récents avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** permet de la réactiver pendant un jour.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente et affiche : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Quand un message plus récent change les plans, par exemple si une fête est déplacée ou une réservation annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit les nouveaux plans. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et la raison. **Annuler** permet de la réactiver pendant un jour.

Lors de vos premières tâches, une brève astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**. Elle rappelle aussi que rien n’est envoyé avant d’appuyer sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message d’accueil apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier pour être prête à votre arrivée.

Chaque tâche commence par un titre. La ligne en dessous indique son statut, son échéance, sa fréquence, la personne concernée, l’organisation si elle est pertinente (et non simplement parce que la personne y travaille), le projet, la mention Perso lorsque vous affichez toutes les tâches et la date de réception. Appuyez sur un nom pour ouvrir la page correspondante dans le Graph.

Le fait que vous ayez ajouté la tâche vous-même, sa catégorie et sa fréquence complète figurent sous **Détails**. Tant que The Machine travaille sur une tâche, par exemple avec la mention « En préparation… » ou « Rédaction de 3 relances… », un petit point clignote doucement à côté. Il reste immobile si votre appareil réduit les animations.

Les résumés ou brouillons longs affichent leurs premières lignes, suivies de « … ». **Afficher plus** permet de lire la suite.

Le nom d’une personne et celui d’une organisation sont accompagnés de leur photo ou de leur logo lorsque le Graph en contient un, ou de leurs initiales dans les autres cas. Si un logo est illisible en petit, par exemple du texte blanc sur fond transparent ou un logotype trop large, les initiales s’affichent aussi.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, aucun échange depuis ». Elle apparaît si votre dernier échange avec la personne date de longtemps ou est resté sans réponse. Elle indique aussi les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine vous dit ce qu’elle ignore au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, le bouton Connecter à côté ouvre la connexion correspondante.

Un titre indique ce qu’il faut faire et ne change que si la tâche elle-même change. Une tâche terminée conserve son titre et indique en dessous comment elle s’est terminée, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient et affiche le logo du service. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat s’ouvre avec le champ de réponse, et un e-mail s’ouvre dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il sera envoyé, pour que vous sachiez immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon fait suite à la suggestion de quelqu’un dans un autre service, par exemple celle d’un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Une conversation sur Slack, WhatsApp, Telegram, Intercom… s’affiche dans l’ordre chronologique, du plus ancien au plus récent : les messages précédant celui lié à la tâche, puis les réponses qui le suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent en plein écran, dans un chat ou dans un fil d’e-mail. **Afficher les messages précédents**, ou le défilement vers le haut, affiche les messages plus anciens. Dans un e-mail, le reste du fil est regroupé au-dessus et en dessous. **Retour à la tâche**, repéré par une flèche de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont regroupés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme tels, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant le chargement des images.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les titres de conversation longs, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail indiquent uniquement les informations absentes de son en-tête, comme les adresses complètes en Cc, les destinataires en Cci ou une adresse de réponse différente. Si rien n’est à ajouter, aucun détail ne s’affiche.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou ouvrir le message dans l’application correspondante, se trouve dans le menu **⋮**.

**Détails** indique le nom, le projet et la catégorie de la tâche (appuyez sur l’un d’eux pour le modifier), sa fréquence, sa date de réception, la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Le titre ouvre le chat. Une tâche terminée reste concise : le message dont elle provient se trouve sous **Détails**.

Les valeurs affichées dans leur propre encadré de code ont un bouton **Copier**. Si la tâche est réduite, appuyez d’abord sur **Afficher plus**. La copie place uniquement la valeur dans le presse-papiers, avec ses sauts de ligne.

Une tâche « En attente de » renvoie à votre dernier message à la personne, celui dont vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée dans la catégorie qui lui correspond, selon la personne concernée et le sujet. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez la fenêtre avant d’ajouter la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message les retire.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône du calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou d’un autre message accessible à The Machine. Effectuez une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers suffisent à créer une tâche : elle la complète à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit. Appuyez dessus pour la voir en taille réelle.
