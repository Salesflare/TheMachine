---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ff58b83e24d08ef0
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support pris en charge par votre équipe ou une proposition que personne n’a demandée ne figurent généralement pas dans votre liste.

## Où trouver vos tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, une dernière étape que vous avez validée, comme un formulaire ou un ticket, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par les tâches à faire d’ici demain. Chacune porte la mention **Préparée** (un brouillon ou un résultat est prêt, et les boutons **Faire** ou **Envoyer** permettent de passer à l’action), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une mention indiquant qu’il n’y a rien à faire, seulement à lire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées sur lesquelles rien de nouveau ne s’est passé depuis une semaine (voir plus bas).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [seront envoyés plus tard](send-later.md) et ceux qui n’ont pas reçu de réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comprend une courte note sur un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Votre Machine utilise les sources liées au domaine de la tâche et exclut celles qui sont privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Si votre réponse nécessite une vérification, la tâche indique « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui promet simplement de faire le travail, comme « Je l’enverrai d’ici mardi », ne clôt pas la tâche. La confirmation d’envoi en indique la raison. **Ouvrir** vous mène à la tâche. La recherche permet de la retrouver par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou à faire d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau, puis le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou à faire d’ici demain apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches à échéance proche viennent celles qui comptent le plus. Celles qui perdent leur utilité apparaissent en dernier. Votre Machine en juge d’après ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et les conséquences d’une attente. Vous n’avez rien à configurer et cela n’entraîne aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe avant les autres tâches qui ne sont pas à échéance proche. Elle porte la mention **Aide :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche reste ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais indiquées en retard. Lorsqu’un message montre que le travail est terminé, la tâche se clôt automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se clôt avec **Annuler** et la notification est annulée.

Une tâche qui nécessite seulement une réponse se clôt automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la clôturer.

Lorsqu’un message vient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, pour une vérification ou une réponse par exemple, indique l’étape sous **En attente de :**. Elle reste repliée dans **En attente des autres**, au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître.

C’est également le cas après que vous avez posé une question en retour : la tâche réapparaît le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique la personne dont la réponse est toujours attendue et propose le bouton **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Le résumé précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de source de la tâche pour rédiger vous-même une relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si la réponse vous incombait, la tâche peut passer à **Fait** lorsque celle-ci règle le problème. Une réponse qui promet simplement de faire le travail ne clôt pas la tâche.

Quand une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôt alors automatiquement, avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Rédiger une relance**. Pour modifier les critères de fin, indiquez-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui a été convenu dans la conversation, comme le prix, le texte ou le lien envoyé. Elle ne la clôt que si les éléments correspondent, et indique ce qu’elle a vérifié. En cas de différence, si votre accord a été omis ou si votre part d’un échange n’est pas terminée, la tâche réapparaît et en précise la raison.

Si la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse qui lui est destinée, la tâche en attente se clôt à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une seule réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page web publique mentionnée dans les messages, comme un article où votre nom figurera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît, et qu’il n’y figurait pas au début de l’attente, il est vérifié de la même manière avant la clôture. Votre Machine se contente de lire la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une autre fois le lendemain matin. Sinon, la tâche réapparaît comme auparavant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sur laquelle rien de nouveau ne s’est passé depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles tâches soient prioritaires après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu aucun nouveau message ni aucune action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, à échéance proche ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent si l’on attend, de celles pour lesquelles vous avez fait une promesse et de celles qui font avancer un objectif, sauf si elles perdent leur utilité. **Tout écarter** marque comme inutiles toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôt, avec **Annuler**. **Garder** la conserve et la question ne réapparaît jamais. Sans réponse pendant une autre semaine, la tâche est repliée dans Revient plus tard et n’est plus comptabilisée sur l’icône de l’application ni dans le récap du matin. La rouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut recevoir une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine fait une pause et laisse la liste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, la ligne l’indique, avec **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Le même filtre est utilisé sur votre téléphone et votre ordinateur. Lorsque Travail ou Perso est activé, **Tout afficher** permet de revenir à toutes les tâches. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso. Elle apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il contient, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire le récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Quand plus de trois éléments supplémentaires s’affichent en haut de la liste, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés dans une ligne portant leurs noms, en commençant par ceux qui nécessitent le plus votre attention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** avec son nombre pour tous les afficher, y compris ceux dont le nom n’apparaît pas. Trois éléments ou moins restent affichés séparément. Les limites d’utilisation, les éléments **Vous attend** et les autres notifications ne sont jamais regroupés.

En l’absence de récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Consultez [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers l’autre domaine. Les éléments que votre Machine peut lire et envoyer sont déplacés avec elle. **Annuler**, dans le message, permet de la remettre à sa place.

Lorsqu’une tâche doit passer dans l’autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous ne touchez pas le bouton. Une tâche que vous avez créée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine trouve le domaine auquel elle appartient. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de l’autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée comme Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message familial reçu sur votre adresse professionnelle, est personnelle dès le départ.

Une tâche professionnelle qui arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est considérée comme professionnelle dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez un autre moyen.

Une telle tâche personnelle répond tout de même depuis l’adresse professionnelle à laquelle son e-mail est arrivé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue**, en haut de Pour vous, les affiche l’une après l’autre dans l’ordre de la liste, avec chaque brouillon en entier et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire clôturent la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` lance le processus, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le processus. Chaque bouton indique son raccourci clavier. Le bouton précise la durée du processus à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** affiche un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec votre demande. Appuyez sur Entrée pour passer à la suivante pendant la réécriture. Quand le nouveau brouillon est prêt, la tâche revient à la fin du processus avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous le champ, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question est aussi incluse dans le processus : **Répondre** vous permet de donner votre réponse. Les tâches encore en préparation sont ajoutées dès qu’elles sont prêtes. À la fin, le récapitulatif indique ce qui a été envoyé ou clôturé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités à la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant votre récap du matin. Sous Connexions, la section Vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent comme d’habitude jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher, puis **Détails** pour ouvrir Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifiée à 10:03** en haut de la liste : vous verrez ce que la dernière vérification a lu et ce qui en est ressorti, avec **Vérifier maintenant**. Cette section indique aussi quand une vérification est prévue, a échoué ou a pris du retard. Vous pouvez également le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Cette information concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche attend un meilleur moment, comme votre récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : son expéditeur, son objet ou ses premiers mots, ainsi que la nouvelle tâche associée ou la raison pour laquelle rien n’a été fait, comme « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique pas de raison si la vérification n’en a trouvé qu’une vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments sont affichés. Touchez en dessous pour voir le reste. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà dans la liste n’apparaît qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni affichés. Les messages de facturation, concernant votre essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche l’étape suivante, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre une tâche en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire d’un message de chat. Pour un groupe, elle indique d’abord son nom et le nombre de personnes, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal apparaît sous **Où**. Pour un chat privé, le nom de la personne est affiché.

Quand une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche encore ouverte marque la conversation comme faite. Rouvrir la tâche rétablit la conversation. Un chat reste dans la Boîte de réception jusqu’à ce que vous le marquiez lui-même comme fait. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** permet de préciser ce qui doit changer : la façon de faire ou, une fois le brouillon prêt, son contenu. Si vous laissez votre texte inachevé, il vous attendra à votre retour. **Annuler** le supprime.

Après avoir touché **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. Le champ se ferme et votre demande apparaît sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le deuxième brouillon ou gardez le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur un ordinateur, le bouton apparaît avec les autres si tous tiennent sur une ligne. Sur un téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut de **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Faites disparaître le message d’un balayage ou faites-le glisser hors de l’écran avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après avoir touché **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez assisté avec elles, sur les comptes associés à son côté Travail ou Perso. Ces éléments n’apparaissent pas dans la tâche. Ils figurent dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour faire autrement, dites-le dans le **Chat** de la tâche. La réponse indique uniquement ce qui a changé, comme une mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse le précise.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en… ». Le titre que vous choisissez est conservé.

**Rouvrir** remet une tâche clôturée dans votre liste. Elle réapparaît aussi automatiquement en cas de nouveauté, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et apparaît parmi les nouvelles. La conversation reprend là où elle s’était arrêtée, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les modalités de paiement mentionnées sur la facture. Les factures réglées automatiquement, par prélèvement ou avec une carte enregistrée par exemple, ne créent pas de tâche. Un e-mail ultérieur confirmant le paiement, comme un message de l’expéditeur indiquant qu’il a reçu votre règlement, clôt automatiquement la tâche. **Annuler** la rétablit pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à recevoir avant une réunion, se clôt automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la rétablit pendant un jour.

Avant d’indiquer qu’un message ou un transfert est prêt pour quelqu’un, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple parce qu’une personne a été sollicitée et a répondu oui, la tâche se clôt automatiquement. **Annuler** la rétablit pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** met l’envoi en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un nouveau message change la situation, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit la nouvelle situation. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et explique pourquoi. **Annuler** la rétablit pendant un jour.

Pour vos premières tâches, une courte astuce présente les principales actions : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou touchez ×.

Lors de votre premier jour, un message de bienvenue apparaît en haut de Tâches et indique depuis quand quelqu’un attend votre réponse. Cette réponse est rédigée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique la personne concernée, l’organisation si la tâche en concerne une, mais jamais simplement parce que quelqu’un y travaille, le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Le nom d’une personne et celui d’une organisation sont accompagnés d’une photo ou d’un logo si le Graph en contient un, sinon de leurs initiales. Si un logo est difficile à lire en petit, par exemple s’il est blanc sur fond transparent ou s’il s’agit d’un long nom stylisé, seule l’initiale apparaît.

Parfois, une ligne discrète indique ce qui n’est pas connu, comme « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle s’affiche lorsque votre dernier échange avec la personne est ancien ou sans réponse, et signale les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est indiqué, touchez **Connecter** à côté pour ouvrir la page de connexion.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée garde son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam a signé mardi ».

Une ligne en grisé au-dessus du brouillon indique le message dont il provient, avec le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat s’ouvre dans une vue où vous pouvez répondre directement, avec le champ de saisie ; un e-mail s’ouvre dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination, pour vous permettre de voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Quand le brouillon s’appuie sur les suggestions d’une personne dans un autre canal, comme un collègue sur Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui qui concerne la tâche, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent directement dans les chats et les fils d’e-mails. **Afficher les messages précédents**, ou faites défiler vers le haut, pour afficher des messages plus anciens. Le reste du fil d’e-mails est replié au-dessus et en dessous du message concerné. **Retour à la tâche**, indiqué par une flèche de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent sous forme de liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour savoir comment afficher les titres de conversation longs, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations qui ne figurent pas dans son en-tête, comme les adresses complètes en Cc, en Cci ou une adresse de réponse différente. Si aucun renseignement ne doit être ajouté, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche, que vous pouvez toucher pour les modifier, ainsi que votre dernière note et le résultat d’un agent de programmation. Le titre de la tâche ouvre le chat. Une tâche terminée reste compacte ; le message dont elle provient se trouve sous **Détails**.

Les valeurs affichées dans leur propre bloc de code ont un bouton **Copier**. Si la tâche est repliée, touchez d’abord **Afficher plus**. Copier place uniquement la valeur dans le presse-papiers, avec ses sauts de ligne.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne concernée, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche soi-même

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) crée une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée dans le domaine qui lui correspond, selon la personne et le sujet concernés. Elle retrouve également l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant de créer la tâche, votre texte et vos choix seront encore là la prochaine fois. Les fichiers, eux, ne sont pas conservés. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, par exemple un e-mail, un message Slack, Teams, WhatsApp, Telegram ou tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour retirer un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Il suffit parfois des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de vignette. Touchez-la pour l’agrandir.
