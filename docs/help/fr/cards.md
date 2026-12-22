---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 64217a1b6e2ad938
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement si quelque chose nécessite votre attention. Une seule tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support gérée par votre équipe ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez validée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum, et votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord votre décision ou votre réponse ; si le travail ne peut pas continuer ou être utilisé sans un élément que vous seul avez, comme un prix, une information ou un choix, une ligne sous le titre précise lequel), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant qu’il s’agit simplement d’un élément à lire, sans action à faire (**Fait** permet de le supprimer de la liste).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape revient à quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de clôture, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois inclure une courte note sur un choix fait par votre Machine, par exemple pourquoi elle a choisi un autre horaire. Appuyez sur la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources liées au domaine de la tâche et exclut celles qui sont confidentielles.

Après votre envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Si votre réponse doit être vérifiée, la tâche indique « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », ne clôt pas la tâche. La confirmation d’envoi en indique la raison. **Ouvrir** affiche la tâche. La recherche permet de la trouver par son titre ou par le destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou à échéance d’ici demain, puis les questions de votre Fleet, ensuite les suivis d’un tableau, puis le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et quand elle est terminée : seul son état change. Dans les autres groupes ouverts, les tâches en retard ou à échéance d’ici demain apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Juste après les tâches à échéance prochaine viennent celles qui comptent le plus. Celles qui perdent leur utilité apparaissent à la fin. Votre Machine évalue ces critères à partir de ce qu’elle sait déjà : l’importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et les conséquences d’une attente. Aucun réglage à effectuer et aucun coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs apparaît avant les autres tâches qui ne sont pas à échéance proche, avec **Contribue à :** et le nom de l’objectif dessous.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche est encore ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais considérées comme en retard. Quand un message montre que le travail est terminé, la tâche se clôt automatiquement au bout d’un jour et propose **Annuler**. Sinon, elle attend que vous appuyiez sur **Marquer comme fait**.

Si un message montre que le travail a été fait avant la première notification prévue, la tâche se clôt avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se clôt automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il n’y en a pas ne la clôt pas.

Si un message vient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example pour sam@acmecorp.example, la tâche le précise clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend encore quelqu’un d’autre, par exemple un avis ou une réponse, indique **En attente de :** et précise l’étape attendue. Elle reste dans **En attente des autres** jusqu’à l’arrivée d’un nouveau message ou à la prochaine vérification. Pour attendre uniquement sa réponse, demandez à ne pas recevoir de rappel dans le chat de la tâche.

Une tâche qui attend une date apparaît dans **Revient plus tard** et indique quand elle reviendra. Si votre Machine a promis de vérifier quelque chose, elle le fait à ce moment-là et vous communique le résultat. Consultez [Mettre en attente](snooze.md).

C’est pareil après que vous avez posé une question : la tâche revient le matin avant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique toujours qui attend une réponse et propose **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Ouvrez la conversation à partir de la ligne indiquant la source de la tâche pour rédiger votre propre relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si c’est vous qui deviez répondre, la tâche peut passer dans **Fait** une fois votre réponse reçue. Une réponse qui promet seulement de faire le travail ne la clôt pas.

Quand une tâche porte sur un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** indique **Terminé quand**. Envoyer votre part ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôt ensuite automatiquement avec le résultat et **Annuler**. Si rien n’arrive avant le moment où il faut relancer la personne, la tâche revient avec **Rédiger une relance**. Pour changer ce qui est considéré comme terminé, précisez-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil, comme le prix, le texte ou le lien envoyé. Elle ne la clôt que si les éléments correspondent et indique ce qu’elle a vérifié. Si un élément diffère, si la personne a ignoré votre accord ou si votre part de l’échange n’est pas terminée, la tâche revient et l’explique.

Si la réponse de la personne figure déjà sur une autre tâche, par exemple une réponse à son message, la tâche en attente se clôt à sa place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom figurera, votre Machine consulte cette page au moment où il faut relancer la personne. Si le résultat y apparaît, alors qu’il n’y figurait pas quand la tâche est passée en attente, votre Machine le vérifie de la même façon avant de clôturer la tâche. Elle se contente de lire la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une fois de plus le lendemain matin. Sinon, la tâche revient comme précédemment, avec « Vérifié » ou « Impossible d’ouvrir » et la page dans le chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles tâches apparaissent en premier après quelques jours d’absence. Une tâche n’a rien de nouveau si elle n’a reçu aucun nouveau message et si vous n’avez rien fait dessus, comme envoyer un message dans le chat, la modifier ou la mettre en attente. Le simple fait de l’ouvrir ne compte pas.

Les tâches urgentes, à échéance proche ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente risque d’aggraver, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur utilité. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Un nouvel élément sur une tâche la remet dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôt avec **Annuler**. **Garder** la conserve et la question ne s’affiche plus. Sans réponse pendant une semaine supplémentaire, elle passe dans Revient plus tard et n’est plus comptée dans le nombre affiché sur l’icône de l’app ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la remet dans la liste.

Une fois par semaine, un projet resté sans activité et sans tâche ouverte peut générer une tâche proposant une prochaine étape précise, au maximum trois fois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et laisse votre liste vide. Pendant une vérification, elle se réveille et vous en informe. Si une vérification échoue ou prend du retard, une ligne le précise et propose **Vérifier maintenant**.

**Tout**, **Travail** et **Perso** en haut de la barre latérale permettent d’afficher toutes les tâches ou un seul type. Votre téléphone et votre ordinateur affichent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir en arrière. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et s’affiche uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre option : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il a comptabilisé, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Appuyez dessus pour relire ce récap et utiliser **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou appuyez sur son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Quand plus de trois éléments supplémentaires apparaissent ensemble en haut, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés dans une ligne qui indique leurs noms, en commençant par ce qui nécessite le plus votre attention. Appuyez sur un nom pour ouvrir l’élément correspondant, ou sur **Tout** avec le nombre d’éléments pour les afficher tous, y compris ceux dont le nom ne tient pas dans la ligne. Trois éléments ou moins restent affichés tels quels. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

En l’absence de récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, dans Travail et Perso, ou uniquement dans le domaine sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche dans votre autre domaine. Les sources qu’elle peut lire et les éléments qu’elle peut envoyer sont déplacés avec elle. **Annuler** dans la note permet de la remettre à sa place.

Quand une tâche doit passer dans votre autre domaine pour continuer et que tous les messages à l’origine de la tâche s’y trouvent, elle y est déplacée automatiquement et reprend son cours. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement une fois que son domaine est déterminé. En attendant, elle n’est classée ni dans Travail ni dans Perso et reste privée.

Une tâche peut toujours lire les messages dont elle est issue. Si elle a besoin d’autres messages dans votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise, tandis qu’une tâche liée à votre vie personnelle, comme un message de votre famille reçu sur votre adresse professionnelle, est classée dans Perso dès le départ.

Le travail qui vous parvient sur un compte personnel, comme un message d’un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) liée au travail, est classé dans Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail et Perso déterminent où la tâche apparaît et avec qui elle est partagée, jamais où la réponse est envoyée : elle est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre option.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle qui a reçu l’e-mail et n’apparaît jamais dans une Fleet ni dans le Graph d’équipe.

Quand plusieurs tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les fait défiler une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire clôt la tâche et passe à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme non nécessaire, `→` passe la tâche, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton indique son raccourci. Le bouton indique le temps nécessaire à votre rythme, par exemple « 2 min ». Rien n’est envoyé avant votre approbation.

**Demander des modifications** ouvre un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions. Appuyez sur Entrée pour passer à la suite pendant la réécriture. Quand le nouveau brouillon est prêt, il revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous le champ, appuyez dessus pour la demander directement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** vous permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le parcours indique le nombre d’éléments envoyés ou clôturés, ainsi que ceux qui sont encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne est en attente depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, écrivez ou faites défiler l’app, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit toutes les sources immédiatement. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour l’afficher, puis sur **Détails** pour ouvrir Vérifications sous Connexions. Si des tâches sont ouvertes, appuyez sur **Vérifié à 10:03** en haut de la page : vous verrez ce qui a été lu lors de la dernière vérification et le résultat, avec **Vérifier maintenant**.

Cet emplacement indique aussi quand une vérification est prévue, a échoué ou est en retard. Appuyez de nouveau dessus pour fermer les détails, même pendant une vérification. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qui a été trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà présentes dans votre liste restent inchangées. Si une nouvelle tâche attend le bon moment, par exemple le récap du matin, la ligne indique jusqu’à quand elle attend : « 1 tâche reportée à demain 08:30 ».

Appuyez sur la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : son auteur, son objet ou les premiers mots, ainsi que la nouvelle tâche associée ou la raison pour laquelle aucune tâche n’était nécessaire, comme « Seulement en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a donné qu’une vague. Appuyez sur un élément pour le lire avec les messages échangés autour.

Les 10 premiers éléments s’affichent. Appuyez sous ces éléments pour afficher le reste. Un chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour fournir du contexte et repérer des promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où sera envoyé un message dans un chat. Pour un groupe, elle le précise d’abord avec son nom et le nombre de personnes, comme « Groupe WhatsApp · Équipe · 5 personnes ». Dans un fil Slack, le canal apparaît sous **Où**. Dans un chat privé, c’est le nom de la personne qui s’affiche.

Quand une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque aussi la conversation comme terminée, et rouvrir la tâche fait réapparaître la conversation. Un chat reste dans la Boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** permet d’indiquer quoi modifier : la façon de faire ou, une fois le brouillon prêt, les changements à y apporter. Si vous laissez le texte inachevé, vous le retrouverez à votre retour. **Annuler** l’efface.

Après avoir appuyé sur **Enregistrer les modifications**, la tâche reste à sa place et conserve le brouillon actuel sous vos yeux, estompé et ouvert comme vous l’avez laissé. Le champ se ferme et vos instructions apparaissent sous **J’applique vos modifications…** (**Je m’en occupe…** pour un message du chat associé, qui peut aussi être une question). **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon est conservé avec une brève explication.

Un brouillon prêt peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le second brouillon ou garder le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** signifie que le sujet est réglé. Sur un ordinateur, l’option apparaît avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et le message propose **Annuler**. Balayez le message ou faites-le glisser avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez fait le travail ailleurs, par exemple répondu dans Gmail ou Slack ou participé à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre propre e-mail ou message dans un chat adressé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes Travail ou Perso associés à la tâche. Cela ne s’affiche pas dans la tâche. Ces informations sont incluses dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour la terminer autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, comme la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse le précise.

Sous **…** :

- **Transférer…** : confier la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demander à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Prendre ça en charge** : déléguer l’ensemble du résultat attendu, pas seulement cette étape. Décrivez le résultat souhaité et vos limites. Votre Machine planifie, prépare des tâches et assure le suivi jusqu’à ce que le résultat soit atteint ou que vous arrêtiez le processus. Vous approuvez toujours chaque envoi. Consultez [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez choisir une raison : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle revient aussi automatiquement en cas de nouvel événement, comme un nouveau message de la personne, mais pas pour votre propre réponse. Elle indique alors la date de son retour et apparaît comme une nouvelle tâche dans le tri. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les coordonnées de paiement figurant sur la facture. Les factures réglées automatiquement, par exemple par prélèvement automatique ou par carte enregistrée, ne deviennent pas des tâches. Quand un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur confirmant la réception de votre paiement, la tâche se clôt automatiquement. **Annuler** la restaure pendant un jour.

Une tâche qui n’a d’importance que jusqu’à une heure précise, comme une confirmation avant une réunion, se clôt automatiquement une fois ce délai passé. Elle est déplacée dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la restaure pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que le sujet est déjà réglé, par exemple si la personne a été sollicitée et a répondu oui, la tâche se clôt automatiquement. **Annuler** la restaure pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est mis en attente et indique : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Quand un message plus récent change les plans, par exemple si une fête est déplacée ou une réservation annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et en donne la raison. **Annuler** la restaure pendant un jour.

Lors de vos premières tâches, un bref conseil présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Le conseil disparaît définitivement lorsque vous utilisez le bouton correspondant ou appuyez sur ×.

Le premier jour, un message vous souhaite la bienvenue en haut de la page Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier afin d’être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique son état, son échéance, sa répétition, les personnes concernées, l’organisation si elle est pertinente, le projet, la mention Perso si vous affichez toutes les tâches et sa date d’arrivée. Appuyez sur un nom pour ouvrir sa page dans le Graph.

Le fait que vous ayez ajouté la tâche vous-même, son domaine et sa fréquence complète de répétition sont indiqués sous **Détails**. Tant que The Machine travaille dessus, par exemple avec « En préparation… » ou « Rédaction de 3 suivis… », un petit point clignote doucement à côté du texte. Il reste immobile si votre appareil réduit les animations.

Un résumé ou un brouillon long affiche ses premières lignes et se termine par « … ». **Afficher plus** affiche le reste.

Les personnes et les organisations sont représentées par leur photo ou leur logo si le Graph en contient un, ou par leurs initiales. Si un logo est difficile à lire en petit, par exemple un logo blanc sur fond transparent ou un mot-symbole large, l’initiale s’affiche aussi.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, rien depuis ». Elle s’affiche si le dernier échange avec cette personne est ancien ou sans réponse, et indique les canaux non connectés, comme WhatsApp. Votre Machine dit ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, **Connecter** à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre et indique dessous comment elle s’est terminée, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat auquel vous pouvez répondre directement dans le champ prévu, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il est destiné, pour voir tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon fait suite à une suggestion envoyée ailleurs, comme celle d’un collègue dans Slack, une ligne le précise, par exemple « D’après Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages précédant celui concerné par la tâche, puis les réponses qui suivent. Dans WhatsApp, Telegram et Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans le chat ou le fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, permet d’afficher les messages plus anciens. Le reste d’un fil d’e-mails est replié au-dessus et au-dessous du message. **Retour à la tâche**, dans le menu **⋮** et identifié par une flèche de retour, ferme la conversation et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Lisez et faites défiler les e-mails pendant le chargement des images.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les titres de conversation longs, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’app Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en copie, en copie cachée ou une autre adresse de réponse. S’il n’y a rien à ajouter, cette section est absente.

Une réponse dans un fil Slack affiche également les messages précédant le début du fil. **Ouvrir dans Slack**, ou ouvrir le message dans son app, se trouve dans le menu **⋮**.

**Détails** affiche le nom de la tâche, son projet et son domaine (appuyez sur l’un d’eux pour le modifier), sa fréquence de répétition, sa date d’arrivée et la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Le titre ouvre le chat. Une tâche terminée reste concise. Le message dont elle provient se trouve sous **Détails**.

Les valeurs affichées dans leurs propres blocs de code ont un bouton **Copier**. Si la tâche est repliée, appuyez d’abord sur **Afficher plus**. La copie place uniquement la valeur dans le presse-papiers, avec ses sauts de ligne.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, elle est classée dans le domaine approprié selon les personnes concernées et le sujet. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez la tâche avant de l’ajouter, le texte et vos choix seront conservés la prochaine fois. Les fichiers ne le seront pas. **Supprimer** dans le message permet de les retirer.

- **Échéance** : saisissez un jour ou une heure, comme « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son auteur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit pour travailler dessus. Les fichiers seuls suffisent : elle remplit la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit. Appuyez dessus pour la voir en taille réelle.
