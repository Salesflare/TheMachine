---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez la signification des différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 36b1e29d5b3c28a5
---
Votre Machine lit tout ce qui est nouveau et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support pris en charge par votre équipe ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou la résolution d’un problème, a été effectuée pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui arrive à échéance demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (une décision ou une réponse est d’abord nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul connaissez, comme un prix, un fait ou un choix, une ligne sous le titre le précise), **En préparation…** (votre Machine s’en occupe) ou, pour le briefing d’une réunion ou le récap quotidien, qu’il s’agit uniquement d’un élément à lire, sans action à effectuer (**Fait** permet de l’effacer).
- **Plus anciennes** : tâches repliées sans nouveauté depuis une semaine (voir ci-dessous).
- **En attente des autres** : tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : tâches mises en attente, messages qui [seront envoyés plus tard](send-later.md) et tâches restées sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois afficher une courte note sur un choix fait par votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Votre Machine utilise les sources associées à la catégorie de la tâche et exclut celles qui sont privées.

Après votre envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Si votre réponse doit être vérifiée, la tâche indique « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui se contente de promettre que le travail sera fait, comme « Je l’enverrai d’ici mardi », ne clôt pas la tâche. La notification d’envoi explique pourquoi. **Ouvrir** affiche la tâche. La recherche permet de la retrouver par titre ou par destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou à échéance demain ou avant, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois qu’elle est terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à échéance demain ou avant apparaissent d’abord, puis les autres par ordre de récence. La barre latérale conserve le même ordre.

Après les tâches dont l’échéance approche viennent celles qui comptent le plus. Celles qui perdent leur utilité apparaissent en dernier. Votre Machine évalue leur importance à partir de ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance dans la semaine, votre proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût d’IA supplémentaire.

Si les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux apparaît avant les autres tâches dont l’échéance est plus lointaine, avec la mention **Contribue à :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche est encore ouverte, **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais en retard. Quand un message indique qu’elle est terminée, la tâche se ferme automatiquement au bout d’un jour et affiche **Annuler**. Sinon, elle attend que vous appuyiez sur **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement quand votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il n’y en a pas ne suffit pas à la fermer.

Quand un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de la personne qui l’a écrit.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une relecture ou une réponse, indique l’étape sous **En attente de :**. Elle reste dans **En attente des autres** jusqu’à l’arrivée d’un nouveau message ou à son prochain rappel. Pour attendre uniquement sa réponse, demandez à ne recevoir aucun rappel dans le chat de la tâche.

Une tâche qui attend une date apparaît dans **Revient plus tard** et indique quand elle reviendra. Si votre Machine a promis de vérifier quelque chose, elle s’en charge à ce moment-là et vous communique le résultat. Voir [Mettre en attente](snooze.md).

C’est également le cas après que vous avez répondu à une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique qui attend encore une réponse et propose le bouton **Rédiger une relance**, qui prépare un court brouillon à vérifier et à envoyer. Le récapitulatif précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de la source de la tâche pour rédiger votre propre relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si vous deviez répondre, la tâche peut passer dans **Fait** une fois votre réponse reçue. Une réponse qui se contente de promettre que le travail sera fait ne la clôt pas.

Quand une tâche concerne un résultat qui doit être fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement en affichant le résultat et **Annuler**. Si rien n’arrive avant le moment où il faut relancer la personne, la tâche revient avec **Rédiger une relance**. Pour changer ce qui compte comme terminé, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine vérifie le résultat par rapport à ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la clôture que si les éléments correspondent, et indique ce qu’elle a vérifié. En cas de différence, si la personne n’a pas attendu votre accord ou si votre propre partie de l’échange est toujours en attente, la tâche revient et l’explique.

Si la réponse figure déjà dans une autre tâche, par exemple une réponse à la personne concernée, la tâche en attente se ferme à sa place et renvoie vers l’autre tâche avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Quand le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat apparaît et qu’il n’y figurait pas au début de l’attente, il est vérifié de la même manière avant que la tâche ne se ferme. Votre Machine ne fait que lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté pendant une semaine passe de Pour vous à **Plus anciennes**, afin que les nouvelles tâches apparaissent en premier après quelques jours d’absence. Une nouveauté, c’est un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, celles dont l’échéance approche et celles dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent avec l’attente, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur utilité. **Tout écarter** marque toutes les tâches de Plus anciennes comme pas nécessaires après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Une nouveauté fait revenir la tâche dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une seule fois la question **Toujours utile ?**. **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Si vous ne répondez pas pendant une semaine supplémentaire, la tâche est repliée dans Revient plus tard et n’est plus comptée dans le nombre affiché sur l’icône de l’app ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut donner lieu à une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine fait une pause et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’une catégorie. Votre téléphone et votre ordinateur utilisent le même choix. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine, comme le redémarrage répété d’un composant, n’est ni professionnelle ni personnelle et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre catégorie : dans **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Quand plus de trois éléments supplémentaires sont affichés à cet endroit, comme le récap, les étapes de configuration, une étape importante, une offre ou les tâches Tout juste fait, ils sont regroupés dans une ligne qui indique leur nom, en commençant par ce qui nécessite le plus votre attention. Touchez un nom pour l’ouvrir ou **Tout** avec leur nombre pour les afficher tous, y compris ceux dont le nom n’est pas visible. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

Si aucun récap récent n’est disponible, la ligne indique **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est encore en cours, pour Travail et Perso ou uniquement pour la catégorie sélectionnée.

Une tâche associée à un projet affiche son nom sous le titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** permet de déplacer une tâche dans votre autre catégorie. Les sources qu’elle peut consulter et les messages qu’elle peut envoyer changent également. **Annuler** sur la note permet de la remettre dans sa catégorie précédente.

Quand une tâche doit passer dans votre autre catégorie pour continuer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous n’avez pas appuyé dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement une fois que votre Machine a trouvé où elle doit aller. D’ici là, elle n’appartient ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages dans votre autre catégorie, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso compte comme une boîte personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un e-mail familial envoyé à votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez placée. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, mais jamais où elle répond : une réponse est toujours envoyée là où se trouve la conversation, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond quand même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé. Elle n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

Quand au moins deux tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire clôturent la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `N` la marque comme pas nécessaire, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton affiche son raccourci clavier. Le bouton indique le temps que le parcours prendra à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre approbation.

**Demander des modifications** affiche un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie le texte saisi et Échap revient à la tâche. La tâche affiche alors **Réécriture…** avec vos mots. Appuyez sur Entrée pour continuer pendant la réécriture. Quand le nouveau brouillon est prêt, il revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est proposée sous le champ, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait également partie du parcours : **Répondre** vous permet de répondre. Les tâches encore en préparation sont ajoutées dès qu’elles sont prêtes. À la fin, le parcours indique le nombre de tâches envoyées ou clôturées, ainsi que celles qui sont encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus à la prochaine vérification, dans l’heure.

La nuit, entre 00:00 et 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Dans Vérifications, sous Connexions, le message indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’app, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher avec **Détails**, qui ouvre Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut de la page : vous verrez ce que la dernière vérification a lu et son résultat, avec **Vérifier maintenant**.

Cette zone indique aussi quand une vérification est prévue, a échoué ou est en retard. Touchez-la à nouveau pour fermer les détails, même pendant une vérification. Vous pouvez aussi poser la question dans le chat.

LinkedIn, X et Salesflare gardent leur propre rythme.

## Dernière vérification

Après une vérification ayant lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Quand une nouvelle tâche attend un moment plus propice, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle aucune tâche n’était nécessaire, par exemple « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison quand la vérification n’en a donné qu’une vague. Touchez un élément pour le lire avec le contexte des messages échangés.

Les 10 premiers éléments sont affichés. Touchez sous ceux-ci pour voir le reste. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une seule fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne comptent pas comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails de facturation, concernant votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique l’étape suivante, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire d’un message de chat. Pour un groupe, elle le précise d’abord avec son nom et le nombre de membres, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal apparaît sous **Où**. Pour une conversation privée, c’est le nom de la personne qui s’affiche.

Quand une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme terminée la dernière tâche encore ouverte marque la conversation comme terminée. Rouvrir la tâche fait réapparaître la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** indique ce qu’il faut changer : la façon de s’y prendre ou, une fois le brouillon prêt, les modifications à y apporter. Si vous laissez votre demande inachevée, elle vous attendra à votre retour. **Annuler** l’efface.

Après **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et dans l’état où vous l’avez laissé. Le champ se ferme et votre demande apparaît sous **J’applique vos modifications…** (**Je m’en occupe…** pour un message du chat associé, qui peut aussi être une question). **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une courte explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-le pour lire le deuxième brouillon ou gardez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est réglée. Sur un ordinateur, le bouton apparaît avec les autres quand ils tiennent sur une seule ligne. Sur un téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut de **…**. La tâche quitte aussitôt la liste et un message propose **Annuler**. Faites glisser le message pour le faire disparaître ou faites-le glisser hors de l’écran avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après avoir appuyé sur **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de sa catégorie Travail ou Perso. Ces éléments ne s’affichent pas dans la tâche. Ils font partie de votre [export des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour la terminer autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si une modification n’a pas été possible, comme celle de la date d’échéance, votre Machine vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une relecture](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Prendre ça en charge** : confiez l’ensemble du résultat, pas seulement cette étape. Une fenêtre s’ouvre au-dessus de la tâche : indiquez à quoi ressemble la réussite, le délai et vos limites. Votre Machine établit un plan, prépare des tâches et effectue un suivi jusqu’à ce que le résultat soit atteint ou que vous arrêtiez. Vous gardez la main sur chaque envoi. Voir [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez choisir une raison : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle revient aussi automatiquement en cas de nouveauté, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. Elle indique alors quand elle est revenue et est classée comme une nouvelle tâche. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez régler vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les modalités de paiement indiquées sur la facture. Les factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Quand un e-mail ultérieur indique que le paiement a été effectué, par exemple si l’expéditeur confirme l’avoir reçu, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’était utile que jusqu’à une heure précise, comme une confirmation avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant d’indiquer qu’un message ou un transfert destiné à quelqu’un est prêt, votre Machine vérifie vos échanges récents avec les personnes concernées, y compris les discussions de groupe, et demande à Slack de les lire. Si un message ultérieur indique qu’une tâche est déjà terminée, par exemple si la personne a été sollicitée et a accepté, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Après avoir appuyé sur **Faire**, le brouillon s’affiche immédiatement avec la mention « Vérification de Slack en cours » jusqu’à la fin de la vérification. Vous pouvez déjà l’envoyer. Si un élément dans Slack le modifie, le brouillon est mis à jour, sauf si vous l’avez modifié, ouvert pour l’envoyer ou déjà envoyé. Si la tâche est déjà terminée, elle n’est pas clôturée : elle porte la mention **Semble fait**, accompagnée d’une explication, et c’est à vous de décider. Un brouillon préparé à l’avance attend d’abord la vérification de Slack.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** suspend l’envoi et affiche « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Quand un message plus récent modifie le plan, par exemple si une fête est déplacée ou une réservation annulée, The Machine met ses tâches à jour automatiquement. Une tâche toujours utile suit le nouveau plan. Si rien ne reste à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » avec une explication. **Annuler** permet de la rétablir pendant un jour.

La première fois que vous consultez vos tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Le brouillon de cette réponse est préparé en premier pour qu’il soit prêt à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique son état, son échéance, sa fréquence de répétition, les personnes concernées, l’organisation si la tâche est liée à une organisation et non simplement au lieu de travail d’une personne, le projet, la catégorie Perso quand vous affichez toutes les tâches, et sa date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

La mention indiquant que vous avez ajouté la tâche vous-même, sa catégorie et sa fréquence complète de répétition figurent sous **Détails**. Quand The Machine s’en occupe encore, par exemple avec le message « En préparation… » ou « Rédaction de 3 suivis… », un petit point pulse doucement à côté. Il reste immobile si votre appareil demande à réduire les animations.

Un long récapitulatif ou brouillon n’affiche que ses premières lignes, suivies de « … ». **Afficher plus** ouvre la suite.

Un nom et une organisation affichent leur photo ou leur logo quand le Graph en contient un, et leurs initiales sinon. Si le logo est difficile à lire en petit format, par exemple du blanc sur un fond transparent ou un mot-symbole très large, les initiales s’affichent aussi.

La personne associée à une tâche est celle dont il est question : l’auteur du message à l’origine de la tâche, l’invité de la réunion concernée ou quelqu’un mentionné dans le titre ou le texte. Un appel qui indique uniquement une heure n’associe jamais son invité à la tâche. Si votre Machine ne connaît pas la personne, elle affiche le nom du chat ou aucun nom.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact par e-mail il y a 12 jours, aucun échange depuis ». Elle apparaît si le dernier échange avec la personne date ou reste sans réponse et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Quand un canal non connecté est mentionné, touchez **Connecter** à côté de son nom pour établir la connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée garde son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine avec le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement dans la zone de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il est destiné pour que vous sachiez immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une suggestion faite ailleurs, par exemple par un collègue dans Slack, une ligne le précise, comme « D’après Sam dans #ops ». Touchez-la pour lire le message. Elle disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages précédant celui auquel la tâche se rapporte, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans la vue, dans un chat et dans un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, affiche les messages plus anciens. Le reste du fil d’e-mails est replié au-dessus et en dessous du message concerné. **Retour à la tâche**, indiqué par une flèche de retour dans le menu **⋮**, ferme la conversation et réaffiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre directement sur le même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’app Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement ce que son en-tête ne montre pas, comme les adresses complètes en Cc, en Cci ou une autre adresse de réponse. Si rien n’est à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack** ou l’app du message se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et la catégorie de la tâche (touchez l’un d’eux pour le modifier), sa fréquence de répétition, sa date de réception, la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise : le message à son origine se trouve sous **Détails**.

Les valeurs affichées dans leur propre bloc de code ont un bouton **Copier**. Si la tâche est repliée, touchez d’abord **Afficher plus**. Le bouton Copier place uniquement la valeur dans le presse-papiers, avec ses retours à la ligne.

Une tâche avec la mention « En attente de » renvoie vers votre dernier message à la personne concernée, celui dont vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée selon la personne et le sujet concernés. Votre Machine retrouve aussi l’e-mail auquel elle donne suite, même s’il date.

Si vous fermez la fenêtre avant d’ajouter la tâche, votre texte et vos choix seront là à votre prochaine visite, mais pas les fichiers. **Supprimer** dans le message les efface.

- **Échéance** : saisissez une date ou une heure, par exemple « demain », « vendredi prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône de calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel votre Machine a accès. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son auteur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit quand elle s’en occupe. Vous pouvez n’ajouter que des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de vignette : touchez-la pour l’afficher en taille réelle.
