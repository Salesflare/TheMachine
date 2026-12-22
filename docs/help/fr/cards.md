---
title: Tâches
area: cards
summary: Une tâche par sujet qui nécessite votre attention, prête à être validée. Découvrez ce que signifie chaque partie d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b5cfc4d924279c
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support que votre équipe prend en charge ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, la dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou la résolution d’un problème, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant une journée maximum, et votre téléphone en est informé aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui arrive à échéance d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le réaliser), **Vous attend** (elle a d’abord besoin de votre décision ou de votre réponse ; si le travail ne peut pas avancer ou être utilisé sans quelque chose que vous seul avez, comme un prix, une information ou un choix, une ligne sous le titre précise quoi), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une indication qu’il s’agit simplement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées sur lesquelles rien de nouveau ne s’est passé depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Terminé il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comporte une courte note expliquant un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources liées au domaine de la tâche et ignore celles qui sont privées.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Si votre réponse nécessite une vérification, la tâche indique « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui promet seulement d’effectuer le travail, comme « Je l’enverrai d’ici mardi », ne ferme pas la tâche. La notification d’envoi en indique la raison. **Ouvrir** vous amène à la tâche. La recherche permet de la retrouver par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou à échéance d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à échéance d’ici demain apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches bientôt à échéance viennent celles qui comptent le plus. Celles qui perdent leur intérêt apparaissent en dernier. Votre Machine en juge à partir de ce qu’elle sait déjà : l’importance, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées, et le fait que l’attente aggrave la situation ou la rende moins pertinente. Aucun réglage ni coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs apparaît avant les autres tâches qui ne sont pas bientôt à échéance. La mention **Aide :** et l’objectif figurent dessous.

**Semble fait** signifie que votre Machine a trouvé un signe que le travail est terminé. Tant que la tâche est encore ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais indiquées en retard. Lorsqu’un message confirme qu’elle est terminée, elle se ferme automatiquement au bout d’une journée, avec **Annuler**. Sinon, elle attend que vous choisissiez **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite seulement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un simple emoji ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne la ferme pas.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le dit clairement : « Ce n’est pas Sam Lee. » Elle identifie la personne par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne à l’adresse que vous avez déjà, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, pour une vérification ou une réponse par exemple, indique l’étape après **En attente de :**. Elle reste dans **En attente des autres** jusqu’à ce qu’un nouveau message ou l’heure de son prochain suivi la fasse réapparaître. Pour attendre uniquement leur réponse, demandez qu’aucun rappel ne soit envoyé dans le chat de la tâche.

Une tâche qui attend une date apparaît dans **Revient plus tard** et indique quand elle réapparaîtra. Si votre Machine a promis une vérification, elle la fait à ce moment-là et vous communique ses résultats. Consultez [Mettre en attente](snooze.md).

C’est pareil après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si elle est passée. Elle indique toujours qui attend une réponse, et son bouton devient **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son récapitulatif précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de source de la tâche pour rédiger votre propre relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’au prochain suivi. Si c’était à vous de répondre, elle peut passer à **Fait** lorsque votre réponse règle la situation. Une réponse qui promet seulement d’effectuer le travail ne ferme pas la tâche.

Lorsqu’une tâche porte sur un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement avec le résultat et **Annuler**. Si rien n’arrive avant le moment où il faut relancer la personne, la tâche réapparaît avec **Rédiger une relance**. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de la fermer, votre Machine compare le résultat à ce qui a été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle la ferme uniquement si tout concorde, et indique ce qu’elle a vérifié. Si un élément diffère, si votre accord n’a pas été demandé ou si votre partie de l’échange est toujours en attente, la tâche réapparaît et l’indique.

Lorsque leur réponse figure déjà sur une autre tâche, par exemple une réponse à leur envoyer, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, mais n’y était pas lorsque la tâche est passée en attente, elle le vérifie de la même façon avant de fermer la tâche. Elle se contente de lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, elle consulte à nouveau la page le lendemain matin. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sur laquelle rien de nouveau ne s’est passé depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles tâches apparaissent en premier après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a pas eu de nouveau message ni d’action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, bientôt à échéance et en cours d’envoi restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente aggrave, de celles que vous avez promises et de celles qui font avancer un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque comme inutiles toutes les tâches de Plus anciennes après une confirmation, comme **Pas nécessaire** le fait individuellement, avec **Annuler**. Une nouveauté sur une tâche la ramène dans Pour vous.

Une tâche restée sans intervention pendant une semaine vous demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve, et elle ne vous le demande plus. Sans réponse pendant une autre semaine, elle passe dans Revient plus tard, et le nombre sur l’icône de l’app et le récap du matin cesse de la compter. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif, sans tâche ouverte, peut donner lieu à une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous en informe. Si une vérification a échoué ou est en retard, la ligne l’indique, avec **Vérifier maintenant** en dessous.

**Tout**, **Travail** et **Perso** en haut de la barre latérale permettent d’afficher toutes les tâches ou un seul type. Le téléphone et l’ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’ensemble. Une alerte concernant votre Machine elle-même, comme un composant qui ne cesse de redémarrer, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou après avoir touché son **×**, il reste visible sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent ensemble, comme le récap, les étapes de configuration, un jalon, une offre ou Tout juste fait, ils sont regroupés dans une ligne qui les nomme, en commençant par ce qui nécessite le plus votre attention. Touchez un nom pour l’ouvrir, ou **Tout** accompagné de leur nombre pour les afficher tous, y compris ceux dont le nom ne tient pas. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

Sans récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est encore en cours, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le supprimer. Consultez [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et les actions qu’elle peut effectuer la suivent. **Annuler** sur la note permet de la déplacer à nouveau.

Lorsqu’une tâche a besoin de votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous ne touchez pas ce bouton. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement dès qu’elle trouve le bon domaine. En attendant, elle n’est ni Travail ni Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez classée dans Perso est considérée comme Perso. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message d’un membre de votre famille envoyé à votre adresse professionnelle, est classée Perso dès le départ.

Le travail qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) concernant le travail, est classé Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle répond : la réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche Perso de ce type répond toujours depuis l’adresse professionnelle qui a reçu son e-mail, et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque plusieurs tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste. Chaque brouillon s’affiche en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` la lance, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` la marque comme terminée, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête. Chaque bouton indique son raccourci clavier. Le bouton indique le temps que cela prend à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** ouvre un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie le texte saisi, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots, et Entrée passe à la suivante pendant la réécriture. Quand le nouveau brouillon est prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous le champ, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de répondre. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le nombre de tâches envoyées ou fermées et de celles encore en préparation s’affiche.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant votre récap du matin. La section Vérifications sous Connexions indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’app, écrivez dans le chat ou touchez une tâche la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiatement.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour la voir, puis **Détails**, qui ouvre Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut : cette option indique ce que la dernière vérification a lu et ce qu’elle a trouvé, avec **Vérifier maintenant**.

Cet emplacement indique aussi quand une vérification est prévue, a échoué ou est en retard. Touchez-le à nouveau pour fermer les détails, même pendant une vérification. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est reportée à un moment plus approprié, comme votre récap du matin, la ligne précise jusqu’à quand : « 1 tâche reportée à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mail, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, et la nouvelle tâche ou la raison pour laquelle aucune tâche n’était nécessaire, comme « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a trouvé qu’une vague. Touchez un élément pour le lire, ainsi que le contexte de la conversation.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir le reste. Un chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche indique la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire d’un message de chat. Pour un groupe, le nom et le nombre de personnes sont indiqués en premier, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Dans un fil Slack associé à un canal, le canal apparaît sous **Où**. Pour un chat privé, le nom de la personne s’affiche.

Lorsqu’une tâche est liée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer la dernière tâche ouverte comme terminée marque la conversation comme terminée, et rouvrir la tâche la fait réapparaître. Un chat reste dans la Boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** indique ce qu’il faut modifier : la façon de procéder ou, lorsqu’un brouillon est prêt, ce qu’il faut changer dans celui-ci. Laissez le texte à moitié saisi : il sera toujours là à votre retour. **Annuler** l’efface.

Après avoir touché **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. Le champ se ferme et votre demande apparaît sous **J’applique vos modifications…** (**Je m’en occupe…** pour un message du chat de la tâche, qui peut aussi être une question). **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une courte explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le second brouillon ou gardez le premier. Consultez [Faire](do-it.md) pour découvrir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur un ordinateur, cette option apparaît avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur un téléphone, elle est visible sur une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser hors de l’écran avec la souris pour le fermer plus tôt. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant une journée après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes Travail ou Perso concernés. Cela n’apparaît pas sur la tâche. Ces données font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour la faire autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si une modification est impossible, comme le changement d’une échéance, elle vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : elle [revient régulièrement](recurring.md).
- **Prendre ça en charge** : déléguez le résultat complet, pas seulement cette étape. Cette option s’ouvre au-dessus de la tâche : indiquez le résultat attendu, le délai et vos limites. Votre Machine planifie, prépare des tâches et effectue le suivi jusqu’à ce que le résultat soit atteint ou que vous l’arrêtiez. Vous devez toujours approuver chaque envoi. Consultez [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle réapparaît aussi automatiquement lorsqu’un nouvel événement survient, comme un nouveau message de leur part, mais pas après votre propre réponse. La tâche indique alors quand elle est réapparue et se classe comme une nouvelle tâche. Son chat reprend là où il en était, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement figurant sur la facture. Les factures payées automatiquement, comme un prélèvement automatique ou une carte enregistrée, ne sont pas concernées. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur indique l’avoir reçu, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant une journée.

Une tâche qui n’est utile que jusqu’à une heure donnée, comme une confirmation avant une réunion, se ferme automatiquement une fois ce délai passé. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant une journée.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lues. Lorsqu’un message ultérieur confirme que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant une journée.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente et affiche « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez à nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met ses tâches à jour elle-même. Une tâche qui reste utile suit le nouveau plan. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et explique pourquoi. **Annuler** la fait réapparaître pendant une journée.

Lors de vos premières tâches, un court conseil présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé avant que vous touchiez **Envoyer**. Le conseil disparaît définitivement une fois que vous utilisez son bouton ou que vous touchez ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique depuis combien de temps la personne qui attend votre réponse attend. Cette réponse est rédigée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne dessous indique son état, son échéance, sa répétition, les personnes concernées, l’organisation s’il y en a une (et non simplement parce qu’une personne y travaille), le projet, Perso lorsque vous affichez toutes les tâches, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Le fait que vous l’ayez ajoutée vous-même, son domaine et son rythme de répétition complet figurent sous **Détails**. Tant que The Machine s’en occupe, par exemple lorsqu’elle affiche « En préparation… » ou « Rédaction de 3 suivis… », un petit point à côté des mots pulse doucement. Il reste immobile si votre appareil limite les animations.

Un récapitulatif ou un brouillon plus long affiche ses premières lignes et se termine par « … ». **Afficher plus** permet de lire la suite.

Un nom et une organisation sont accompagnés de leur photo ou de leur logo si le Graph en contient un, et de leurs initiales dans le cas contraire. Un logo difficile à lire en petit, par exemple blanc sur fond transparent ou sous forme de long mot-symbole, est aussi remplacé par l’initiale.

Parfois, une ligne discrète indique ce qui est inconnu, comme « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît lorsque le dernier échange est ancien ou sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’elle indique un canal qui n’est pas connecté, l’option Connecter à côté permet d’établir la connexion.

Un titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, comme « Terminé : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat auquel vous pouvez répondre directement, avec le champ de saisie, ou un e-mail affiché comme fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour vous permettre de voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsque le brouillon tient compte de ce que quelqu’un a dit ailleurs, comme une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « Selon Sam dans #ops ». Touchez-la pour lire le message. Elle disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui qui concerne la tâche, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent en vue détaillée, dans un chat comme dans un fil d’e-mail. **Afficher les messages précédents**, ou faire défiler vers le haut, permet d’ajouter les anciens messages. Dans un e-mail, le reste du fil est replié au-dessus et en dessous. **Retour à la tâche**, identifié par un chevron de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Touchez cette option pour les afficher. Les liens et adresses s’affichent comme des liens, jamais comme du texte brut `<mailto:…>`.

Vous pouvez lire un e-mail et le parcourir pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms des expéditeurs et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’app Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses Cc complètes, le champ Cci ou une autre adresse de réponse. Si rien n’est à ajouter, aucun détail ne s’affiche.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou dans l’app du message, se trouve dans le menu **⋮**.

**Détails** indique le nom, le projet et le domaine de la tâche (touchez-en un pour le modifier), sa répétition, sa date de réception, la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Les valeurs affichées dans leurs propres blocs de code disposent d’un bouton **Copier**. Si la tâche est repliée, touchez d’abord **Afficher plus**. Copier place uniquement la valeur dans le presse-papiers, y compris ses sauts de ligne.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. »

## Créer une tâche vous-même

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, elle est classée au bon endroit selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant de l’ajouter, votre texte et vos choix sont conservés pour la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les supprime.

- **Échéance** : saisissez un jour ou une heure, comme « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon un rythme défini. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son auteur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). × permet d’en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez même vous contenter de fichiers : elle remplit la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de petite image. Touchez-la pour l’afficher en taille réelle.
