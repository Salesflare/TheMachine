---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 15ccb907ff5085ec
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation que vous avez déjà traitée, un échange avec le support dont votre équipe s’occupe ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend une action de votre part, en commençant par ce qui est dû demain au plus tard. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le finaliser), **Vous attend** (elle nécessite d’abord votre décision ou une réponse ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un récap de réunion ou le récap quotidien, une ligne précisant que le contenu est uniquement à lire et qu’il n’y a rien à faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont repliées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape dépend de quelqu’un d’autre sont repliées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et ceux qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de clôture, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois comporter une courte note expliquant un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Appuyez sur la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources de la rubrique de la tâche et exclut les sources privées.

Après votre envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lundi. » Si votre réponse doit être vérifiée, la tâche affiche « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui promet seulement de faire le travail, comme « Je vous l’enverrai d’ici mardi », ne clôt pas la tâche. La confirmation d’envoi en indique la raison. **Ouvrir** vous mène à la tâche. La recherche permet de la retrouver par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues demain au plus tard, puis les questions de votre Fleet, les suivis d’un tableau et le reste. Dans chaque groupe, les plus récentes viennent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues demain au plus tard apparaissent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

Juste après les tâches bientôt dues viennent celles qui comptent le plus. Celles qui perdent leur utilité apparaissent en dernier. Votre Machine en juge d’après ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou la rende moins pertinente. Aucun réglage ni coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux apparaît avant les autres tâches qui ne sont pas bientôt dues, avec **Aide :** et l’objectif indiqué en dessous.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais indiquées comme en retard. Quand un message confirme que le travail est terminé, la tâche se clôt automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la passiez en **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se clôt avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se clôt automatiquement quand votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un émoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne la clôt pas.

Quand un message vient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend encore quelqu’un d’autre, comme une révision ou une réponse, indique l’étape **En attente de :**. Elle reste dans **En attente des autres** jusqu’à ce qu’un nouveau message ou l’heure de sa prochaine relance la fasse réapparaître. Pour attendre uniquement leur réponse, demandez dans le chat de la tâche de ne pas vous rappeler.

Une tâche qui attend une date apparaît sous **Revient plus tard** et indique quand elle réapparaîtra. Si votre Machine a promis de faire une vérification, elle s’en charge à ce moment-là et vous présente le résultat. Voir [Mettre en attente](snooze.md).

C’est également le cas après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est passée. Elle indique toujours qui doit encore répondre et propose le bouton **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Ouvrez la conversation à partir de la ligne de source de la tâche pour rédiger votre propre relance. Une fois celle-ci envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si vous deviez répondre, la tâche peut passer à **Fait** lorsque la réponse règle la question. Une réponse qui promet seulement de faire le travail ne la clôt pas.

Quand une tâche porte sur un résultat qu’une autre personne doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se clôt automatiquement en indiquant le résultat et **Annuler**. Si rien n’arrive au moment de les relancer, elle réapparaît avec **Rédiger une relance**. Pour modifier les critères de clôture, indiquez-le dans le chat.

Avant de la clôturer, votre Machine vérifie le résultat par rapport à ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne clôt la tâche que si tout correspond et indique ce qu’elle a vérifié. En cas de différence, si votre accord a été ignoré ou si votre partie d’un échange n’est pas terminée, la tâche réapparaît et explique pourquoi.

Quand leur réponse figure déjà sur une autre tâche, par exemple une réponse à leur envoyer, la tâche en attente se clôt à sa place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse correspond à une seule tâche.

Quand le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article qui doit vous citer, votre Machine consulte la page au moment de relancer la personne. Si le résultat y figure et qu’il n’y était pas encore lorsque la tâche a commencé à attendre, il est vérifié de la même façon avant la clôture. Votre Machine ne fait que consulter la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le matin suivant l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les nouvelles tâches apparaissent en premier après quelques jours d’absence. Une nouveauté correspond à un nouveau message ou à une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, bientôt dues et celles dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente aggrave, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur utilité. **Tout écarter** marque toutes les tâches inutiles de Plus anciennes comme **Pas nécessaire** après une confirmation, comme le fait **Pas nécessaire** pour chaque tâche individuellement, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche que personne n’a touchée pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôt, avec **Annuler**. **Garder** la conserve et elle ne vous le demande plus. Sans réponse la semaine suivante, elle est repliée dans Revient plus tard et son nombre cesse d’être comptabilisé sur l’icône de l’application et dans le récap du matin. Le fait de l’ouvrir, d’envoyer un message dans le chat, de la modifier, de la mettre en attente ou de recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet devenu inactif et sans tâche ouverte peut recevoir une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose devant une liste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique avec **Vérifier maintenant** en dessous.

**Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou un seul type. Votre téléphone et votre ordinateur affichent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Appuyez dessus pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou appuyez sur son **×**, il disparaît de tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires s’y retrouvent, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés dans une ligne portant leurs noms, en commençant par ce qui nécessite le plus votre attention. Appuyez sur un nom pour ouvrir l’élément correspondant, ou sur **Tout** et son nombre pour les afficher tous, y compris ceux dont le nom ne tient pas. Trois éléments ou moins s’affichent séparément. Une limite d’utilisation, **Vous attend** et les autres avis ne sont jamais regroupés.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste ouvert, pour Travail et Perso, ou uniquement pour la catégorie sélectionnée.

Une tâche associée à un projet affiche le nom de celui-ci sous son titre. Appuyez dessus pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et envoyer sont déplacés avec elle. **Annuler** sur la note permet de la remettre à sa place.

Quand une tâche a besoin de votre autre domaine pour avancer et que tous les messages concernés s’y trouvent, elle s’y déplace automatiquement et continue. Sinon, **Déplacer vers Travail** apparaît et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement dès qu’elle trouve sa place. En attendant, elle n’est classée ni dans Travail ni dans Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez classée comme Perso compte comme personnelle. Les e-mails adressés à une autre de vos entreprises alimentent les tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un membre de votre famille qui écrit à votre adresse professionnelle, est classée Perso dès le départ.

Le travail qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) liée au travail, est classé Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre option.

Une telle tâche Perso répond quand même depuis l’adresse professionnelle à laquelle son e-mail est arrivé et n’apparaît jamais dans un Fleet Travail ou le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon affiché en entier et les options **Envoyer**, **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire clôt la tâche et passe à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton indique son raccourci. Le bouton affiche la durée estimée à votre rythme, par exemple « 2 min ». Rien n’est envoyé avant votre approbation.

**Demander des modifications** affiche un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions. Appuyez sur Entrée pour passer à la suivante pendant la réécriture. Quand le nouveau brouillon est prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est proposée sous le champ, appuyez dessus pour la demander immédiatement.

Une tâche qui vous pose une question est aussi incluse dans le parcours : **Répondre** vous permet de répondre. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le nombre de tâches envoyées ou clôturées et de celles encore en préparation s’affiche.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités à la prochaine vérification, dans l’heure.

La nuit, entre 00:00 et 06:30, les vérifications sont suspendues. Les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30 afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « Suspendues pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absente depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiatement.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour l’afficher, puis sur **Détails** pour ouvrir Vérifications sous Connexions. Si des tâches sont ouvertes, appuyez sur **Vérifié à 10:03** en haut : le résultat de la dernière vérification s’affiche, avec **Vérifier maintenant**. Cette zone indique également quand une vérification est prévue, a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare conservent leur propre fréquence.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Quand une nouvelle tâche attend un meilleur moment, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche reportée à demain 08:30 ».

Appuyez sur la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la tâche créée ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie seulement, une collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a donné qu’une vague. Appuyez sur un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Appuyez en dessous pour voir le reste. Le nombre qui suit un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique l’étape suivante, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où sera envoyé un message de chat. Pour un groupe, son nom et sa taille s’affichent d’abord, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, celui-ci apparaît sous **Où**. Pour un chat privé, la personne s’affiche.

Quand une tâche est liée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme terminée la dernière tâche ouverte marque aussi la conversation comme terminée. Rouvrir la tâche fait réapparaître la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. La mise en attente d’une tâche ne met jamais sa conversation en attente.

**Demander des modifications** précise ce qu’il faut changer : la façon de procéder ou, une fois le brouillon prêt, les éléments à modifier dans celui-ci. Si vous laissez votre texte incomplet, vous le retrouverez à votre retour. **Annuler** le supprime.

Après avoir appuyé sur **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. Le champ se ferme et votre demande apparaît sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon est conservé avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le deuxième brouillon ou gardez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est réglée. Sur un ordinateur, cette option apparaît avec les autres boutons s’ils tiennent sur une ligne. Sur un téléphone, elle est visible pour une tâche prête qui ne contient pas de brouillon ou qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche disparaît aussitôt de la liste et le message affiche **Annuler**. Balayez le message ou faites-le glisser avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes du côté Travail ou Perso. Cela ne s’affiche pas sur la tâche. Cette information fait partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour la terminer d’une autre façon, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse le précise.

Sous **…** :

- **Transférer…** : confiez la tâche à une collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une révision](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Prendre ça en charge** : confiez l’ensemble du résultat, pas seulement cette étape. Indiquez à quoi ressemble une réussite et vos limites. Votre Machine planifie, prépare des tâches et effectue des suivis jusqu’à ce que le résultat soit atteint ou que vous l’arrêtiez. Vous approuvez toujours chaque envoi. Voir [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle réapparaît également d’elle-même lorsqu’un nouvel élément survient, comme un nouveau message de leur part, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est triée comme une nouvelle tâche. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les informations de paiement qu’elle fournit. Ce n’est pas le cas des factures payées automatiquement, comme un prélèvement ou une carte enregistrée. Si un e-mail ultérieur confirme son paiement, par exemple un message de l’expéditeur confirmant la réception, la tâche se clôt automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’a d’utilité que jusqu’à une heure donnée, comme une confirmation avant une réunion, se clôt automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « Plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine consulte vos chats récents avec les personnes concernées, y compris les discussions de groupe, et attend que Slack ait terminé de les lire. Si un message ultérieur montre que la tâche est déjà réglée, par exemple si la personne a été sollicitée et a répondu oui, elle se clôt automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Quand un message plus récent modifie le plan, par exemple si une fête est déplacée ou une réservation annulée, The Machine met ses tâches à jour. Une tâche toujours utile suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et explique pourquoi. **Annuler** la fait réapparaître pendant un jour.

Lors de vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message d’accueil apparaît en haut de Tâches et indique qui attend depuis le plus longtemps votre réponse. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique son état, son échéance, sa fréquence, les personnes concernées, l’organisation si le sujet la concerne (pas simplement parce qu’une personne y travaille), le projet, Perso lorsque vous affichez toutes les tâches et la date de réception. Appuyez sur un nom pour ouvrir sa page dans le Graph.

Le fait que vous ayez ajouté la tâche vous-même, son domaine et sa fréquence complète figurent sous **Détails**. Pendant que The Machine s’en occupe, par exemple avec la mention « En préparation… » ou « Rédaction de 3 suivis… », un petit point clignote doucement à côté du texte. Il reste immobile si votre appareil demande moins d’animations.

Un résumé ou un brouillon long affiche ses premières lignes et se termine par « … ». **Afficher plus** permet de lire la suite.

Le nom d’une personne et d’une organisation est accompagné de sa photo ou de son logo si le Graph en contient un, et de ses initiales dans le cas contraire. Un logo illisible en petit, comme un logo blanc sur fond transparent ou un nom très large, est également remplacé par l’initiale.

Une ligne discrète précise parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, rien depuis ». Elle s’affiche lorsque le dernier échange avec la personne est ancien ou sans réponse et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de deviner.

Quand un canal non connecté est indiqué, appuyez sur Connecter à côté pour ouvrir cette connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre et indique en dessous comment elle s’est terminée, par exemple « Fait : Sam l’a signée mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine et affiche le logo du service correspondant. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat auquel vous pouvez répondre directement, avec le champ de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il est destiné, pour repérer immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Quand le brouillon tient compte d’une suggestion faite ailleurs, par exemple par une collègue dans Slack, une ligne l’indique, comme « Selon Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche sous la forme d’une seule conversation, de la plus ancienne à la plus récente : les messages qui précèdent celui concerné par la tâche, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent en affichage intégré, dans un chat comme dans un fil d’e-mails. **Afficher les messages précédents**, ou un défilement vers le haut, ajoute les messages plus anciens. Le reste d’un fil d’e-mails est replié au-dessus et en dessous du message. **Retour à la tâche**, avec une flèche de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers sur la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre directement au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme tels, jamais sous la forme de texte brut `<mailto:…>`.

Vous pouvez lire un e-mail et le faire défiler pendant que ses images se chargent.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte alors la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses Cc complètes, les adresses Bcc ou une autre adresse de réponse. S’il n’y a rien à ajouter, cette section est absente.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack** ou ouvrir le message dans son application se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (appuyez sur l’un d’eux pour le modifier), sa fréquence, sa date de réception, la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Le titre ouvre le chat. Une tâche terminée reste compacte ; le message d’origine se trouve sous **Détails**.

Les valeurs affichées dans des encadrés de code ont un bouton **Copier**. Si la tâche est repliée, appuyez d’abord sur **Afficher plus**. Copier place uniquement la valeur dans le presse-papiers, avec ses retours à la ligne.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez le formulaire avant d’ajouter la tâche : votre texte et vos choix seront toujours là à votre retour, mais pas les fichiers. **Supprimer** dans le message les retire.

- **Échéance** : indiquez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel The Machine a accès. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit quand elle s’en occupe. Les fichiers suffisent : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de petite image. Appuyez dessus pour la voir en taille réelle.
