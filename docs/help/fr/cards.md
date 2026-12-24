---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être approuvée. Découvrez ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: b4247a9e63300256
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support gérée par votre équipe ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou le traitement d’un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum, et votre téléphone en est informé aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû d’ici demain. Chaque tâche affiche **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le finaliser), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre précise ce qui manque), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une mention indiquant qu’il s’agit simplement d’une lecture, sans rien à faire (**Fait** permet de l’effacer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont repliées ici (voir plus bas).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre sont repliées ici (voir plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comporte une courte note expliquant un choix de votre Machine, comme la raison pour laquelle elle a choisi un autre horaire. Appuyez sur cette note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Votre Machine utilise les sources liées au domaine de la tâche et exclut celles qui sont privées.

Après l’envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lundi. » Si votre réponse doit être vérifiée, la tâche affiche « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui promet simplement d’effectuer le travail, comme « Je l’enverrai d’ici mardi », ne ferme pas la tâche. La notification d’envoi en indique la raison. **Ouvrir** vous mène à la tâche. La recherche permet de la retrouver par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau, puis le reste. Dans chaque groupe, les plus récentes apparaissent d’abord. Une tâche garde sa place pendant que votre Machine la prépare et quand elle est terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues d’ici demain s’affichent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Juste après les tâches bientôt dues viennent celles qui comptent le plus, et celles qui perdent leur intérêt passent en dernier. Votre Machine en juge selon ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées, et le fait que l’attente aggrave la situation ou la rende moins pertinente. Rien à configurer et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe devant les autres tâches qui ne sont pas bientôt dues. La mention **Aide :** et l’objectif correspondant apparaissent dessous.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant qu’elle est ouverte, **Rouvrir** remet la tâche dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais signalées comme en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Pour une tâche mise en attente, ce délai commence à la fin de l’attente. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail était terminé avant la première notification d’une tâche, cette notification n’est pas envoyée. La tâche apparaît sous **Fait / écarté**, avec la mention **Semble fait**, et se ferme automatiquement un jour après l’heure prévue de la notification.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la fermer.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa véritable adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne associée à l’adresse que vous avez déjà, jamais auprès de la personne qui l’a écrit.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une relecture ou une réponse, indique l’étape sous **En attente de :**. Elle reste dans **En attente des autres** jusqu’à l’arrivée d’un nouveau message ou à l’heure du prochain suivi. Pour attendre uniquement sa réponse, demandez dans le chat de la tâche qu’aucun rappel ne soit envoyé.

Une tâche en attente d’une date se trouve sous **Revient plus tard** et indique quand elle réapparaîtra. Si votre Machine a promis de vérifier quelque chose, elle le fait à ce moment-là et vous rapporte le résultat. Consultez [Mettre en attente](snooze.md).

C’est également le cas après que vous avez posé une question en retour : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard aujourd’hui, ou le lendemain matin si elle est passée. Elle indique toujours qui attend une réponse et propose le bouton **Rédiger une relance**, qui prépare un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de source de la tâche pour rédiger votre propre relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’au prochain suivi. Si vous deviez répondre, la tâche peut passer dans **Fait** une fois votre réponse reçue. Une réponse qui promet simplement d’effectuer le travail ne la ferme pas.

Lorsqu’une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle attend dans **En attente des autres** qu’un message confirme le résultat, puis se ferme automatiquement en affichant le résultat et **Annuler**. Si rien n’arrive au moment de les relancer, elle réapparaît avec **Rédiger une relance**. Pour modifier ce qui compte comme terminé, indiquez-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si tout correspond, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre propre partie de l’échange n’est pas terminée, la tâche réapparaît et vous en indique la raison.

Lorsque leur réponse figure déjà sur une autre tâche, par exemple une réponse à votre message, la tâche en attente se ferme à sa place et renvoie vers l’autre tâche, avec **Annuler**, pour qu’une seule réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom doit figurer, votre Machine consulte cette page au moment de les relancer. Si le résultat s’y trouve et qu’il n’y était pas au début de l’attente, elle le vérifie de la même façon avant de fermer la tâche. Elle se contente de lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le lendemain matin. Sinon, la tâche réapparaît comme avant, avec « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté pendant une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes s’affichent en premier après quelques jours d’absence. Par nouveauté, on entend un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, bientôt dues ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente aggrave, de celles que vous avez promises et de celles qui aident à atteindre un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine vous demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne revient plus. Si vous ne répondez pas pendant une semaine supplémentaire, elle est repliée dans Revient plus tard et n’est plus comptabilisée sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet inactif qui ne comporte aucune tâche ouverte peut recevoir une tâche indiquant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Lorsque rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Lorsqu’elle effectue une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, une ligne l’indique avec **Vérifier maintenant** dessous.

**Tout**, **Travail** et **Perso**, en haut de la barre latérale, affichent toutes les tâches ou uniquement celles d’un type donné. Votre téléphone et votre ordinateur utilisent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à toutes les tâches. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre choix : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 tâches terminées, 3 ouvertes. Appuyez dessus pour relire le récap, ou sur **Copier** pour le coller où vous voulez. Une fois ouvert ou fermé avec **×**, il reste sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires s’affichent en haut, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés dans une ligne qui les nomme, en commençant par ce qui nécessite le plus votre attention. Appuyez sur un nom pour l’ouvrir, ou sur **Tout** et son nombre pour les afficher tous, y compris ceux dont le nom ne tient pas. Trois éléments ou moins restent affichés tels quels. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

En l’absence de récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les sources qu’elle peut consulter et les messages qu’elle peut envoyer changent aussi. **Annuler**, sur la note, permet de la déplacer à nouveau.

Lorsqu’une tâche doit passer dans votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et le travail reprend. Sinon, elle propose **Déplacer vers Travail**, et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine sait où elle doit aller. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez associée à Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise, et une tâche sur votre vie personnelle, comme un message d’un membre de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Un élément professionnel qui arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est associé à Travail dès le départ.

Une tâche que vous avez déplacée ou placée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où elle apparaît et avec qui elle est partagée, mais pas où les réponses sont envoyées : une réponse est toujours envoyée là où se trouve la conversation, même après un déplacement, sauf si vous choisissez autrement.

Une tâche Perso de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé, et n’apparaît jamais dans un Fleet Travail ou dans le Graph d’équipe.

Lorsque vous avez au moins deux tâches en attente, **Passer en revue**, dans l’en-tête de Pour vous, les parcourt une par une dans l’ordre de la liste, avec chaque brouillon en entier et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur ordinateur, `O` lance le parcours, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule l’action et Échap arrête le parcours. Chaque bouton indique son raccourci clavier. Le bouton indique la durée du parcours à votre rythme, par exemple « 2 min ». Rien n’est envoyé tant que vous ne l’avez pas approuvé.

**Demander des modifications** affiche une zone de texte à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions. Appuyez sur Entrée pour passer à la suite pendant la réécriture. Lorsque le nouveau brouillon est prêt, la tâche revient à la fin du parcours, avec la mention **Nouveau brouillon**.

Si une modification est proposée sous la zone de texte, appuyez dessus pour la demander immédiatement.

Une tâche qui vous pose une question figure aussi dans le parcours : **Répondre** permet de saisir votre réponse. Les tâches encore en préparation s’y ajoutent dès qu’elles sont prêtes. À la fin, le parcours indique le nombre d’éléments envoyés ou fermés, ainsi que ceux toujours en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les messages reçus dès que 40 messages sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus à la prochaine vérification, dans l’heure.

La nuit, les vérifications sont suspendues de 00:00 à 06:30 : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher les détails, puis sur **Détails** pour ouvrir la section Vérifications sous Connexions. Si des tâches sont ouvertes, appuyez sur **Vérifié à 10:03** en haut : vous verrez le contenu de la dernière vérification et son résultat, avec **Vérifier maintenant**.

Cette zone indique également quand une vérification est en cours, a échoué ou est en retard. Appuyez de nouveau dessus pour fermer les détails, même pendant une vérification. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare ont leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche attend un meilleur moment, comme votre récap du matin, la ligne précise jusqu’à quand : « 1 tâche reportée à demain 08:30 ».

Appuyez sur la ligne pour afficher chaque fil d’e-mail, chat et notification avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, puis la tâche créée ou la raison pour laquelle rien n’était nécessaire, par exemple « Vous étiez en copie, une collègue répond » ou « Réunion déjà prévue jeudi ». Si la vérification n’a donné qu’une raison vague, aucun motif n’est indiqué pour le fil. Appuyez sur un élément pour le lire et voir les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Appuyez dessous pour voir les autres. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour fournir du contexte et repérer les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire d’un message de chat. Pour un groupe, son nom et sa taille sont indiqués d’abord, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le nom du canal apparaît sous **Où**. Pour un chat privé, le nom de la personne s’affiche.

Lorsqu’une tâche est liée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque aussi la conversation comme terminée, et rouvrir la tâche fait réapparaître la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** permet de préciser ce qui doit changer : la façon de procéder ou, une fois le brouillon prêt, son contenu. Si vous ne terminez pas votre texte, il sera toujours là à votre retour ; **Annuler** le supprime.

Après avoir appuyé sur **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. La zone de texte se ferme et vos instructions apparaissent sous **J’applique vos modifications…** (**Je m’en occupe…** pour un message de son chat, qui peut aussi être une question). **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le second brouillon, ou gardez le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est terminée. Sur ordinateur, le bouton apparaît avec les autres lorsqu’ils tiennent sur une seule ligne. Sur téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question ; sinon, il se trouve en haut du menu **…**. La tâche quitte aussitôt la liste, avec **Annuler** dans le message. Faites glisser le message pour le faire disparaître ou faites-le glisser hors de l’écran avec la souris pour le fermer plus vite. Le changement est conservé.

Vous avez effectué la tâche ailleurs, comme répondre dans Gmail ou Slack ou assister à une réunion ? Pendant un jour après avoir appuyé sur **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat envoyés aux personnes concernées, ou une réunion à laquelle vous avez assisté avec elles, sur les comptes correspondant à la partie Travail ou Perso de la tâche. Cette activité ne s’affiche pas sur la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour indiquer une autre façon de terminer la tâche, dites-le dans son **Chat**. La réponse précise uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si une modification est impossible, comme changer une échéance, votre Machine vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à une collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la relire](ask-to-review.md).
- **Répéter…** : la tâche [revient selon un rythme défini](recurring.md).
- **Prendre ça en charge** : déléguez l’ensemble du résultat, pas seulement cette étape. Cette option s’ouvre au-dessus de la tâche : indiquez ce qu’est une réussite, le délai et vos limites. Votre Machine établit un plan, prépare des tâches et effectue des suivis jusqu’à ce que le résultat soit atteint ou que vous arrêtiez. Vous devez toujours approuver chaque envoi. Consultez [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez choisir une raison : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom**, sous **Détails**, pour le modifier. Vous pouvez aussi le demander dans le chat, par exemple : « Renomme-le en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle peut aussi revenir automatiquement lorsqu’un nouvel événement se produit, comme un nouveau message de la personne concernée, mais pas lorsque vous répondez vous-même. La tâche indique alors quand elle est revenue et est classée comme une nouvelle tâche. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les coordonnées de paiement qu’elle contient. Les factures réglées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur indique que la facture est payée, par exemple une confirmation de paiement de l’expéditeur, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’a d’intérêt que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « Plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos échanges récents avec les personnes concernées, y compris les chats de groupe, et consulte leurs messages Slack. Lorsqu’un message ultérieur indique qu’une tâche est déjà terminée, par exemple si la personne a été sollicitée et a accepté, elle se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Après avoir appuyé sur **Faire**, le brouillon s’affiche immédiatement, avec la mention « Vérification de Slack en cours » jusqu’à la fin de la vérification. Vous pouvez déjà l’envoyer. Si un changement dans Slack modifie le brouillon, celui-ci est mis à jour, sauf si vous l’avez modifié, ouvert pour l’envoyer ou envoyé. Si la tâche est déjà terminée, elle n’est pas fermée : elle affiche **Semble fait**, avec la raison, et vous décidez de la suite. Un brouillon préparé à l’avance attend d’abord la vérification de Slack.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le bloque et affiche : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met à jour ses tâches automatiquement. Une tâche toujours utile suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire » ; son chat indique « Mis à jour : » et en donne la raison. **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique son statut, son échéance, sa fréquence de répétition, les personnes concernées, l’organisation concernée (uniquement si la tâche la concerne, jamais simplement parce qu’une personne y travaille), le projet, Perso lorsque vous affichez toutes les tâches, et sa date d’arrivée. Appuyez sur un nom pour ouvrir sa page dans le Graph.

Le fait que vous ayez ajouté la tâche vous-même, son domaine et la fréquence complète de répétition figurent sous **Détails**. Tant que The Machine travaille sur la tâche, par exemple avec la mention « En préparation… » ou « Rédaction de 3 suivis… », un petit point clignote doucement à côté du texte. Il reste immobile si votre appareil est réglé pour limiter les animations.

Un résumé ou un brouillon trop long affiche ses premières lignes et se termine par « … ». **Afficher plus** permet de voir la suite.

Les noms et les organisations sont accompagnés de leur photo ou de leur logo si le Graph en contient un, et de leurs initiales dans le cas contraire. Un logo illisible à cette taille, par exemple blanc sur fond transparent ou sous forme de mot-symbole large, est également remplacé par l’initiale.

La personne associée à une tâche est celle qu’elle concerne : l’expéditeur du message d’origine, la personne invitée à la réunion ou celle dont le titre ou le texte parle. Un appel qui indique uniquement une heure n’associe jamais son invité à la tâche. Si votre Machine ne connaît pas la personne, elle affiche le nom du chat ou aucun nom.

Parfois, une discrète mention indique ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît lorsque le dernier échange avec la personne est ancien ou sans réponse, et signale les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Si la mention indique un canal qui n’est pas connecté, appuyez sur Connecter à côté pour établir la connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre et indique comment elle s’est terminée, par exemple « Fait : Sam l’a signé mardi ».

Une ligne discrète au-dessus du brouillon indique le message dont il provient, avec le logo du service. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement avec son champ de saisie, ou un e-mail affiché dans son fil, avec **Répondre** dessous. Le brouillon affiche le logo de sa destination, pour voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsque le brouillon tient compte de l’intervention d’une autre personne, comme une suggestion d’une collègue dans Slack, une ligne le précise, par exemple « Basé sur le message de Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien message au plus récent : les messages précédant celui dont parle la tâche, puis les réponses qui l’ont suivi. Dans WhatsApp, Telegram ou Signal, vos messages sont affichés à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans un chat ou un fil d’e-mail. **Afficher les messages précédents**, ou faire défiler vers le haut, permet d’afficher les messages plus anciens. Le reste du fil d’un e-mail est replié au-dessus et en dessous du message concerné. **Retour à la tâche**, dans le menu **⋮** et signalé par une flèche de retour, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’affiche au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses apparaissent sous forme de liens, jamais en texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant le chargement de ses images.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour savoir comment afficher les titres longs de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses de Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. S’il n’y a rien à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou ouvrir le message dans l’application correspondante, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (appuyez sur l’un d’eux pour le modifier), sa fréquence de répétition, sa date d’arrivée et la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message d’origine se trouve sous **Détails**.

Les valeurs affichées dans leur propre bloc de code ont un bouton **Copier**. Si la tâche est repliée, appuyez d’abord sur **Afficher plus**. Copier place uniquement la valeur dans le presse-papiers, avec ses retours à la ligne.

Une tâche « En attente de » renvoie au dernier message que vous leur avez envoyé, celui dont vous attendez la réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, sous **+** sur téléphone ou avec `N`) permet d’ajouter une tâche pour n’importe quel élément. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est placée au bon endroit en fonction de la personne et du sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez la fenêtre avant d’ajouter la tâche, le texte et les options choisies seront toujours là la prochaine fois, mais pas les fichiers. **Supprimer**, dans le message, permet de les retirer.

- **Échéance** : saisissez une date ou une heure, par exemple « demain », « vendredi prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône du calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon une fréquence définie. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp ou Telegram, ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour retirer un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers seuls suffisent : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de petite image. Appuyez dessus pour l’afficher en taille réelle.
